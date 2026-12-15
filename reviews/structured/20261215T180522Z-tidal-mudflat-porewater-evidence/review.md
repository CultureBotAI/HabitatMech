# Simulated riverbank sediment tides and measured sulfide at the Skidaway Island mud flat

- Review: 20261215T180522Z-tidal-mudflat-porewater-evidence
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T18:04:13.596801Z
- Finished UTC: 2026-12-15T18:05:22.934540Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The original physical edge extends a Pearl River riverbank simulation to tidal mudflats in general. On the Skidaway Island mud flat, fixed-depth observations document a decrease and rebound in porewater sulfide during one tidal cycle. Oxygen remained below the detection limit in the sampled porewater.

## Scope And Provenance

Review the physical connection between the tidal mudflat and redox conditions in sediment. Assess the study material, measurement, detection limits and observational design.

Selection: The native graph has no support rating on its first edge and its source is an imposed water-level experiment. The field comparator samples the defined landform directly.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000241 | data/habitats/aquatic/tidal_mudflat.yaml | generated | tidal mudflat |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Original record | passed | True | ENVO:00000241 | Closed-schema validation passed. |
| Proposed graph | passed | True | ENVO:00000241 | The edited graph passed native validation. |
| Projected record | passed | True | ENVO:00000241 | The projected record passed strict validation. |
| Complete native projection | passed | True | ENVO:00000241 | Of 3,218 generated concepts only the tidal mudflat changed. All path assignments and all other record fields matched the baseline. |

## Scientific And Domain Assessments

### Mud flat field site and record scope

identity: supported. Targets: ENVO:00000241.

Skidaway MF was a level sediment surface exposed each tidal cycle. Its porewater measurement fits the specific ENVO owner. No evidence ties the field samples to any individual source assertion.

### Laboratory analogue and temporal field series

graph: supported. Targets: ENVO:00000241.

The original comparison belongs to collected sediment under imposed conditions. A separate field edge can record the single-depth, repeated Skidaway concentrations with an observational predicate. Both measurements retain their original material and study settings.

## Findings

### F1: The physical redox edge treats an imposed riverbank-sediment regime as general field behavior

major / open / confirmed; issue key: envo-00000241-tidal-porewater-field-and-simulated-redox-scope.

The original citation reports a simulation and has no structured evidence rating. An independent field series from a verified tidal mudflat establishes a site-specific sulfide trajectory and a porewater oxygen detection limit.

## Recommended Actions And Acceptance Checks

### ACT1

Qualify the existing physical edge as a laboratory analogue and add the separately measured tidal-mudflat porewater time series.

- Check the location, 10.5 cm depth, approximate sulfide axis values, oxygen detection limit and observation design.
- Confirm that all four pre-existing edge IDs, the other three edge bodies, original protein examples, source counts, parent fields and immutable scientific history are preserved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/tidal_mudflat.yaml; Native ENVO definition, parent terms and source attestations | supports | A level tract subject to shallow water or alternating cover and exposure by tides. The three native source units are 246 BacDive strains, 218 GOLD organisms and two PREGO taxa. |
| E2 | curation/causal_graphs/tidal_mudflat.yaml; First edge and environmental-factor node in the existing four-edge graph | supports | The edge says tidal mudflat sediments alternate oxygen permeation with sulfate reduction and sulfide replenishment as a general outcome. The evidence item has neither source type nor support rating. |
| E3 | https://doi.org/10.1016/j.watres.2024.122283; Yang et al. (2024), sediment sampling, experimental conditions and abstract | supports | The authors imposed flooding and exposure on amended sediment from a mangrove-dominated bank in the Pearl River estuary. They observed changes in sulfide and Fe(II) during exposure. The setting supports a laboratory analogue. The attribution of sulfide replenishment during flooding is interpretive. |
| E4 | https://doi.org/10.1186/1467-4866-8-6; Taillefert et al. (2007), Sampling Site, Figure 1, Methods and Figure 6a | supports | The selected mud flat was an unvegetated flat tidally flooded and exposed on Skidaway Island, Georgia. An in situ electrode array recorded chemistry repeatedly at fixed positions. The authors distinguished local well levels from the reference tide and a separate creek bank site. |
| E5 | https://doi.org/10.1186/1467-4866-8-6; Figure 6f and caption, June 2003, 10.5 cm, left-hand concentration axis; Methods, detection limits | supports | Reading the plotted series, total dissolved sulfide was approximately 1,250–1,300 µM early in the deployment, about 250–300 µM later, and about 1,400 µM near the end. The monitored porewaters had dissolved oxygen below the approximately 4 µM method detection limit. This was one temporal sequence. |
| E6 | reviews/structured/20261014T044032Z-tidal_mudflat/review.yaml; F1, envo-00000241-synonym-scope | supports | The earlier review documents the incorrectly exact wetland alias and distinguishes two independently exact aliases. The scope question remains open. |

## Limits And Additional Notes

- Measurements at fixed depths during one deployment are repeated observations. They do not distinguish advection, oxidation and production rates or establish an oxygen concentration of zero.
- The pre-existing downstream biological edges and their evidence ratings were outside the physical audit. The Skidaway evidence applies exclusively to the directly measured chemistry.
- The prior wetland synonym-scope finding remains open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T180522Z-tidal-mudflat-porewater-evidence
kind: record
repository: CultureBotAI/HabitatMech
title: Simulated riverbank sediment tides and measured sulfide at the Skidaway Island
  mud flat
started_at: '2026-12-15T18:04:13.596801Z'
finished_at: '2026-12-15T18:05:22.934540Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator consulted the original field study, the published
    description of sediment collection for the laboratory comparator, and the native
    overlay. A second reader independently inspected Figure 6, the site distinction
    and the oxygen detection limit.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The original physical edge extends a Pearl River riverbank simulation to
  tidal mudflats in general. On the Skidaway Island mud flat, fixed-depth observations
  document a decrease and rebound in porewater sulfide during one tidal cycle. Oxygen
  remained below the detection limit in the sampled porewater.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/tidal_mudflat.yaml
    sha256: 823e66ef6471b930b964aca7e5884de4b0816db10eaa999fd64497a489f08f4e
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/tidal_mudflat.yaml
    sha256: 4f05684144334d7fa975c016f8103d81beb03ce53d3ac0bfb873c8415eab2219
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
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
  - path: references_cache/PMID_39173361.md
    sha256: 57e8c6ebc8c892acad3ea2b8a205c3ed58859742f9406b2ff29e6c974b6d90b9
    role: context
  - path: reviews/structured/20261014T044032Z-tidal_mudflat/review.yaml
    sha256: 2043b168445da5a349c64761006e2a28b814c92ca7faee96f15bda17e9b65a15
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00000241
  label: tidal mudflat
  path: data/habitats/aquatic/tidal_mudflat.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tidal_mudflat.yaml
    role: Authoritative tidal mudflat graph overlay
scope:
  description: Review the physical connection between the tidal mudflat and redox
    conditions in sediment. Assess the study material, measurement, detection limits
    and observational design.
  selection: The native graph has no support rating on its first edge and its source
    is an imposed water-level experiment. The field comparator samples the defined
    landform directly.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000241
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/tidal_mudflat.yaml
  locator: Native ENVO definition, parent terms and source attestations
  accessed_at: '2026-12-15T18:05:22.934540Z'
  support: supports
  summary: A level tract subject to shallow water or alternating cover and exposure
    by tides. The three native source units are 246 BacDive strains, 218 GOLD organisms
    and two PREGO taxa.
  snapshot_sha256: 4f05684144334d7fa975c016f8103d81beb03ce53d3ac0bfb873c8415eab2219
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/tidal_mudflat.yaml
  locator: First edge and environmental-factor node in the existing four-edge graph
  accessed_at: '2026-12-15T18:05:22.934540Z'
  support: supports
  summary: The edge says tidal mudflat sediments alternate oxygen permeation with
    sulfate reduction and sulfide replenishment as a general outcome. The evidence
    item has neither source type nor support rating.
  snapshot_sha256: 823e66ef6471b930b964aca7e5884de4b0816db10eaa999fd64497a489f08f4e
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.watres.2024.122283
  locator: Yang et al. (2024), sediment sampling, experimental conditions and abstract
  accessed_at: '2026-12-15T18:05:22.934540Z'
  support: supports
  summary: The authors imposed flooding and exposure on amended sediment from a mangrove-dominated
    bank in the Pearl River estuary. They observed changes in sulfide and Fe(II) during
    exposure. The setting supports a laboratory analogue. The attribution of sulfide
    replenishment during flooding is interpretive.
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1186/1467-4866-8-6
  locator: Taillefert et al. (2007), Sampling Site, Figure 1, Methods and Figure 6a
  accessed_at: '2026-12-15T18:05:22.934540Z'
  support: supports
  summary: The selected mud flat was an unvegetated flat tidally flooded and exposed
    on Skidaway Island, Georgia. An in situ electrode array recorded chemistry repeatedly
    at fixed positions. The authors distinguished local well levels from the reference
    tide and a separate creek bank site.
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1186/1467-4866-8-6
  locator: Figure 6f and caption, June 2003, 10.5 cm, left-hand concentration axis;
    Methods, detection limits
  accessed_at: '2026-12-15T18:05:22.934540Z'
  support: supports
  summary: Reading the plotted series, total dissolved sulfide was approximately 1,250–1,300
    µM early in the deployment, about 250–300 µM later, and about 1,400 µM near the
    end. The monitored porewaters had dissolved oxygen below the approximately 4 µM
    method detection limit. This was one temporal sequence.
- evidence_id: E6
  kind: record_content
  reference: reviews/structured/20261014T044032Z-tidal_mudflat/review.yaml
  locator: F1, envo-00000241-synonym-scope
  accessed_at: '2026-12-15T18:05:22.934540Z'
  support: supports
  summary: The earlier review documents the incorrectly exact wetland alias and distinguishes
    two independently exact aliases. The scope question remains open.
  snapshot_sha256: 2043b168445da5a349c64761006e2a28b814c92ca7faee96f15bda17e9b65a15
checks:
- check_id: C1
  name: Original record
  command: just validate data/habitats/aquatic/tidal_mudflat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000241
  summary: Closed-schema validation passed.
- check_id: C2
  name: Proposed graph
  command: just validate-causal .temp/tidal/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000241
  summary: The edited graph passed native validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/tidal/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000241
  summary: The projected record passed strict validation.
- check_id: C4
  name: Complete native projection
  command: python .temp/tidal/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000241
  summary: Of 3,218 generated concepts only the tidal mudflat changed. All path assignments
    and all other record fields matched the baseline.
assessments:
- assessment_id: A1
  area: identity
  topic: Mud flat field site and record scope
  outcome: supported
  target_ids:
  - ENVO:00000241
  evidence_ids:
  - E1
  - E4
  - E6
  summary: Skidaway MF was a level sediment surface exposed each tidal cycle. Its
    porewater measurement fits the specific ENVO owner. No evidence ties the field
    samples to any individual source assertion.
- assessment_id: A2
  area: graph
  topic: Laboratory analogue and temporal field series
  outcome: supported
  target_ids:
  - ENVO:00000241
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  summary: The original comparison belongs to collected sediment under imposed conditions.
    A separate field edge can record the single-depth, repeated Skidaway concentrations
    with an observational predicate. Both measurements retain their original material
    and study settings.
findings:
- finding_id: F1
  issue_key: envo-00000241-tidal-porewater-field-and-simulated-redox-scope
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The physical redox edge treats an imposed riverbank-sediment regime as general
    field behavior
  description: The original citation reports a simulation and has no structured evidence
    rating. An independent field series from a verified tidal mudflat establishes
    a site-specific sulfide trajectory and a porewater oxygen detection limit.
  target_ids:
  - ENVO:00000241
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tidal_mudflat.yaml
    role: Authoritative tidal mudflat graph overlay
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Qualify the existing physical edge as a laboratory analogue and add
    the separately measured tidal-mudflat porewater time series.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000241
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tidal_mudflat.yaml
    role: Authoritative tidal mudflat graph overlay
  acceptance_checks:
  - Check the location, 10.5 cm depth, approximate sulfide axis values, oxygen detection
    limit and observation design.
  - Confirm that all four pre-existing edge IDs, the other three edge bodies, original
    protein examples, source counts, parent fields and immutable scientific history
    are preserved.
limitations:
- Measurements at fixed depths during one deployment are repeated observations. They
  do not distinguish advection, oxidation and production rates or establish an oxygen
  concentration of zero.
- The pre-existing downstream biological edges and their evidence ratings were outside
  the physical audit. The Skidaway evidence applies exclusively to the directly measured
  chemistry.
- The prior wetland synonym-scope finding remains open.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261014T044032Z-tidal_mudflat
  relationship: The earlier independent wetland synonym-scope question remains open.
```
