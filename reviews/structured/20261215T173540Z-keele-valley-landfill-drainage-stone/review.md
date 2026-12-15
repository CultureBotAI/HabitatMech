# Drainage-stone pore filling and laboratory conductivity at Keele Valley Landfill

- Review: 20261215T173540Z-keele-valley-landfill-drainage-stone
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T17:33:15.746701Z
- Finished UTC: 2026-12-15T17:35:40.046781Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the Keele Valley landfill, visual estimates of between-stone pore filling ranged from 50–100% in the saturated lower drainage layer to 30–60% in its unsaturated upper portion after four years of exposure. A nearby disturbed gravel specimen with clog material gave an estimated hydraulic conductivity of 0.0001 m/s in the laboratory, compared with 0.03–0.3 m/s for separately tested similar unexposed stone.

## Scope And Provenance

One physical field study at a confirmed waste-filled former gravel pit and the laboratory assay of material recovered from its drainage system.

Selection: The site history independently establishes the geometry required by the native ENVO definition. The selected observations concern one built feature of that specific landfill.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000533 | data/habitats/engineered/landfill.yaml | generated | landfill |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | ENVO:00000533 | The native landfill record passed closed-schema validation. |
| Proposed overlay | passed | True | ENVO:00000533 | The proposed landfill graph passed native validation. |
| Projected record | passed | True | ENVO:00000533 | The projected record had zero strict errors. |
| Native projection | passed | True | ENVO:00000533 | The sole changed native concept among 3,218 was the landfill. Every path was preserved. |

## Scientific And Domain Assessments

### Former gravel pit, municipal waste and material boundaries

identity: supported. Targets: ENVO:00000533.

The original depression and subsequent placement of municipal solid waste identify the landfill. The field example concerns the basal drainage blanket and implies no assignment of the native taxa or occurrence membership. The independent wastewater-associated mint and separate material records retain their scope.

### Field pore filling and laboratory hydraulic conductivity

graph: supported. Targets: ENVO:00000533.

The visual estimates concern occupied intergranular voids in two zones within one exposed layer. The hydraulic comparison concerns one disturbed field specimen and separately tested unexposed stone. These settings and kinds of evidence receive distinct edge labels.

## Findings

### F1: The landfill record lacks field evidence on pore filling and drainage-stone conductivity

minor / open / confirmed; issue key: envo-00000533-landfill-drainage-stone-pore-filling-and-conductivity.

Inspection and sampling within a documented former gravel pit provide a field observation and a matched-material laboratory comparison on the basal drainage layer.

## Recommended Actions And Acceptance Checks

### ACT1

Add the localized inspection and conductivity measurements as separate branches of one site graph.

- Check the four-year exposure and original visual ranges. Verify the units and disturbance limitation on the laboratory estimate.
- Inspect the forced native canary and verify the two existing parents, separate source counts, mapping, aliases, taxa and events.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/landfill.yaml; ENVO landfill, definition, fields and source attestations | supports | The native definition requires a depression containing discarded material. This exact record carries separate GOLD counts of 30 organisms and PREGO counts of five taxa, and currently has no graph. |
| E2 | data/raw/ontology_terms.tsv; ENVO:00000533, definition and label | supports | The selected unit is the waste-containing depression. Neighboring records distinguish cover soil, landfill soil, leachate and an ambiguous municipal landfill label under a wastewater path. |
| E3 | reviews/structured/20261011T135539Z-landfill/review.yaml; F1 ontology synonym scope | supports | The prior synonym-scope finding remains open. It addresses imported ontology labels and is independent of field observations of the site. |
| E4 | https://www.york.ca/media/128711/download?attachment=; York Region, Contamination Overview Study for Teston Road (2025), section 4.1 and Table 3, p. 14, and the historical aerial-photo review | supports | The land was a gravel pit before 1956. The report distinguishes the Vaughan Landfill and the Keele Valley Landfill subsequently established in the pit area. Modern surface relief after filling does not define the original depression. |
| E5 | https://doi.org/10.1139/t99-036; Fleming, Rowe and Cullimore (1999), Field study location, field exhumations and Figures 7–10 | supports | The site received municipal solid waste. The original field study identified the coarse gravel drainage blanket next to the temporary toe header. The comparison selected here describes material after four years of exposure to leachate. |
| E6 | https://doi.org/10.1139/t99-036; Text accompanying Figures 9 and 10, lower saturated and upper unsaturated portions | supports | The authors visually estimated that clog material occupied 50–100% of the between-stone pore space below and 30–60% in the upper part. The ranges overlap. The comparison is depth- and condition-specific and does not isolate the effect of saturation. |
| E7 | https://doi.org/10.1139/t99-036; Passage between Figure 9 field description and Figure 11 permeameter | supports | A disturbed specimen recovered near the field exposure gave a laboratory estimate of 0.0001 m/s. Separately measured comparable stone without leachate exposure or clog material gave 0.03–0.3 m/s. The authors warn that disruption of the recovered matrix could overestimate conductivity in place. |

## Limits And Additional Notes

- The sampled feature was a particular basal drainage blanket. Its hydraulic properties do not represent the entire landfill or the overlying waste.
- The overlapping ranges are visual estimates. The laboratory comparison used similar unexposed stone; the authors did not report a paired before-and-after measurement on the recovered specimen.
- The field and laboratory measurements do not isolate any biological or mineral mechanism, or provide a field hydraulic conductivity estimate. The historical operator pressure and temperature series summarized in Table 1 was not used to infer causes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T173540Z-keele-valley-landfill-drainage-stone
kind: record
repository: CultureBotAI/HabitatMech
title: Drainage-stone pore filling and laboratory conductivity at Keele Valley Landfill
started_at: '2026-12-15T17:33:15.746701Z'
finished_at: '2026-12-15T17:35:40.046781Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the municipal site history and the primary
    article around Figures 7–11. A second reader independently verified the four-year
    field estimates, laboratory conductivity comparison and disturbance caveat.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the Keele Valley landfill, visual estimates of between-stone pore filling
  ranged from 50–100% in the saturated lower drainage layer to 30–60% in its unsaturated
  upper portion after four years of exposure. A nearby disturbed gravel specimen with
  clog material gave an estimated hydraulic conductivity of 0.0001 m/s in the laboratory,
  compared with 0.03–0.3 m/s for separately tested similar unexposed stone.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/engineered/landfill.yaml
    sha256: 7ad7c9b1f01326d9b704043131757eb3465646d695de1ea4e9c3a9481790ac96
    role: target
  - path: data/habitats/engineered/landfill_leachate.yaml
    sha256: 33d49bee1c2e7b561c66419d218000881eba0977287ac59789085c166c8db497
    role: context
  - path: data/habitats/engineered/municipal_landfill.yaml
    sha256: d09b552a447d578c19002615cf1f8dcfc58abf9e9422f53566ecae252c3095ad
    role: context
  - path: data/habitats/terrestrial/cover_soil.yaml
    sha256: 347895597efc147f562d030ed44772d72e9df5f458f139f26fab4daa5b486392
    role: context
  - path: data/habitats/terrestrial/landfill__170b6252.yaml
    sha256: 5244d52d00d65487e435f4857db31ad799c3dc98215f8caf7204100703c1ef41
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
  - path: reviews/structured/20261011T135539Z-landfill/review.yaml
    sha256: 58f00ddea24bda43002e2d02baee9d7bdef3d7dacb46fdf7ce0aa01aa3d0720f
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00000533
  label: landfill
  path: data/habitats/engineered/landfill.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/landfill.yaml
    role: Authoritative causal graph overlay
scope:
  description: One physical field study at a confirmed waste-filled former gravel
    pit and the laboratory assay of material recovered from its drainage system.
  selection: The site history independently establishes the geometry required by the
    native ENVO definition. The selected observations concern one built feature of
    that specific landfill.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000533
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/landfill.yaml
  locator: ENVO landfill, definition, fields and source attestations
  accessed_at: '2026-12-15T17:35:40.046781Z'
  support: supports
  summary: The native definition requires a depression containing discarded material.
    This exact record carries separate GOLD counts of 30 organisms and PREGO counts
    of five taxa, and currently has no graph.
  snapshot_sha256: 7ad7c9b1f01326d9b704043131757eb3465646d695de1ea4e9c3a9481790ac96
- evidence_id: E2
  kind: database
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00000533, definition and label
  accessed_at: '2026-12-15T17:35:40.046781Z'
  support: supports
  summary: The selected unit is the waste-containing depression. Neighboring records
    distinguish cover soil, landfill soil, leachate and an ambiguous municipal landfill
    label under a wastewater path.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261011T135539Z-landfill/review.yaml
  locator: F1 ontology synonym scope
  accessed_at: '2026-12-15T17:35:40.046781Z'
  support: supports
  summary: The prior synonym-scope finding remains open. It addresses imported ontology
    labels and is independent of field observations of the site.
  snapshot_sha256: 58f00ddea24bda43002e2d02baee9d7bdef3d7dacb46fdf7ce0aa01aa3d0720f
- evidence_id: E4
  kind: primary_source
  reference: https://www.york.ca/media/128711/download?attachment=
  locator: York Region, Contamination Overview Study for Teston Road (2025), section
    4.1 and Table 3, p. 14, and the historical aerial-photo review
  accessed_at: '2026-12-15T17:35:40.046781Z'
  support: supports
  summary: The land was a gravel pit before 1956. The report distinguishes the Vaughan
    Landfill and the Keele Valley Landfill subsequently established in the pit area.
    Modern surface relief after filling does not define the original depression.
  snapshot_sha256: c57004b819d714cf8d5f858b77c7268b618c79f944b667a79b25948c3fbaebf2
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1139/t99-036
  locator: Fleming, Rowe and Cullimore (1999), Field study location, field exhumations
    and Figures 7–10
  accessed_at: '2026-12-15T17:35:40.046781Z'
  support: supports
  summary: The site received municipal solid waste. The original field study identified
    the coarse gravel drainage blanket next to the temporary toe header. The comparison
    selected here describes material after four years of exposure to leachate.
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1139/t99-036
  locator: Text accompanying Figures 9 and 10, lower saturated and upper unsaturated
    portions
  accessed_at: '2026-12-15T17:35:40.046781Z'
  support: supports
  summary: The authors visually estimated that clog material occupied 50–100% of the
    between-stone pore space below and 30–60% in the upper part. The ranges overlap.
    The comparison is depth- and condition-specific and does not isolate the effect
    of saturation.
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1139/t99-036
  locator: Passage between Figure 9 field description and Figure 11 permeameter
  accessed_at: '2026-12-15T17:35:40.046781Z'
  support: supports
  summary: A disturbed specimen recovered near the field exposure gave a laboratory
    estimate of 0.0001 m/s. Separately measured comparable stone without leachate
    exposure or clog material gave 0.03–0.3 m/s. The authors warn that disruption
    of the recovered matrix could overestimate conductivity in place.
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/engineered/landfill.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000533
  summary: The native landfill record passed closed-schema validation.
- check_id: C2
  name: Proposed overlay
  command: just validate-causal .temp/keele/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000533
  summary: The proposed landfill graph passed native validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/keele/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000533
  summary: The projected record had zero strict errors.
- check_id: C4
  name: Native projection
  command: python .temp/keele/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000533
  summary: The sole changed native concept among 3,218 was the landfill. Every path
    was preserved.
assessments:
- assessment_id: A1
  area: identity
  topic: Former gravel pit, municipal waste and material boundaries
  outcome: supported
  target_ids:
  - ENVO:00000533
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The original depression and subsequent placement of municipal solid waste
    identify the landfill. The field example concerns the basal drainage blanket and
    implies no assignment of the native taxa or occurrence membership. The independent
    wastewater-associated mint and separate material records retain their scope.
- assessment_id: A2
  area: graph
  topic: Field pore filling and laboratory hydraulic conductivity
  outcome: supported
  target_ids:
  - ENVO:00000533
  evidence_ids:
  - E5
  - E6
  - E7
  summary: The visual estimates concern occupied intergranular voids in two zones
    within one exposed layer. The hydraulic comparison concerns one disturbed field
    specimen and separately tested unexposed stone. These settings and kinds of evidence
    receive distinct edge labels.
findings:
- finding_id: F1
  issue_key: envo-00000533-landfill-drainage-stone-pore-filling-and-conductivity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The landfill record lacks field evidence on pore filling and drainage-stone
    conductivity
  description: Inspection and sampling within a documented former gravel pit provide
    a field observation and a matched-material laboratory comparison on the basal
    drainage layer.
  target_ids:
  - ENVO:00000533
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/landfill.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E7
actions:
- action_id: ACT1
  description: Add the localized inspection and conductivity measurements as separate
    branches of one site graph.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000533
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/landfill.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Check the four-year exposure and original visual ranges. Verify the units and
    disturbance limitation on the laboratory estimate.
  - Inspect the forced native canary and verify the two existing parents, separate
    source counts, mapping, aliases, taxa and events.
limitations:
- The sampled feature was a particular basal drainage blanket. Its hydraulic properties
  do not represent the entire landfill or the overlying waste.
- The overlapping ranges are visual estimates. The laboratory comparison used similar
  unexposed stone; the authors did not report a paired before-and-after measurement
  on the recovered specimen.
- The field and laboratory measurements do not isolate any biological or mineral mechanism,
  or provide a field hydraulic conductivity estimate. The historical operator pressure
  and temperature series summarized in Table 1 was not used to infer causes.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T135539Z-landfill
  relationship: Keeps the independent ontology synonym-scope question open.
```
