# Measured soil water and temperature in the Reykir geothermal field

- Review: 20261215T152010Z-geothermal-field-surface-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T15:17:04.426316Z
- Finished UTC: 2026-12-15T15:20:10.714391Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In 2014, warmer plots in the recently warmed grassland of the Reykir geothermal field had lower seasonal mean volumetric water content in the upper 5 cm. This is an association along a natural gradient.

## Scope And Provenance

The temperature and soil-water measurements from one field site and one year.

Selection: The 2014 recently warmed grassland at Reykir in the ForHot study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001851 | data/habitats/other/geothermally_active_field.yaml | generated | geothermally active field |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | ENVO:01001851 | The committed habitat passed native validation. |
| Proposed overlay | passed | True | ENVO:01001851 | The field graph passed native overlay validation. |
| Strict projected record | passed | True | ENVO:01001851 | The projected record had zero strict errors. |
| Native projection | passed | True | ENVO:01001851 | Only the field record changed among 3,218 records. All native paths were stable. |

## Scientific And Domain Assessments

### Geothermal field and sampled plots

identity: supported. Targets: ENVO:01001851.

Geothermal processes occur within the studied field. The record remains separate from the GOLD soil habitat and retains the breadth and count of its source mapping.

### Observed temperature gradient and water content

graph: supported. Targets: ENVO:01001851.

The temperature predictor was measured independently of the soil-water outcome. The plot supplied the seasonal regression unit. The eight measurement campaigns are repeated surveys.

### Study scope

provenance: supported. Targets: ENVO:01001851.

The sampled positions were chosen along a natural gradient. The association describes the 2014 GN plots and supplies no estimate of evapotranspiration or carbon-stock loss.

## Findings

### F1: The measured field temperature and soil-water association is missing

minor / open / confirmed; issue key: envo-01001851-geothermal-field-surface-soil-water.

The graphless owner covers the geothermal field at Reykir. Its 2014 grassland plots supply direct measurements of temperature and seasonal surface water content.

## Recommended Actions And Acceptance Checks

### ACT1

Add the 2014 GN field temperature and surface soil-water association.

- Read the 2014 GN regression column and the methods specifying the temperature predictor.
- Confirm the forced canary equals the projection plus its event, with the separate GOLD owner and PREGO mapping intact.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/geothermally_active_field.yaml; ENVO definition and the one PREGO taxon assertion | supports | The ENVO habitat covers fields with geothermal processes. PREGO supplied a single taxon assertion through a broad mapping from its obsolete term. The field record has no graph. |
| E2 | data/raw/ontology_terms.tsv; Vendored ENVO:01001851 definition | supports | The field class requires geothermal processes to occur within the field. It imposes no requirement that geothermal water be present in surface soil. |
| E3 | https://doi.org/10.16886/IAS.2016.05; Sigurdsson et al. (2016), experimental setup, pp. 56–58 and Figure 1 | supports | Geothermal activity shifted into previously unheated ground at Reykir near Hveragerði in 2008. The recently warmed grassland, GN, was one of three study systems. Mapped hot spots formed the basis for transect placement. |
| E4 | https://doi.org/10.16886/IAS.2016.05; Methods, field measurements and statistical analysis, pp. 58–60 | supports | Five grassland transects had six permanent plots each in 2014. Soil temperature was logged hourly at 10 cm beside the plots. A handheld Theta Probe measured water content at 0–5 cm. The predictor for regression was mean annual soil temperature measured for each plot. |
| E5 | https://doi.org/10.16886/IAS.2016.05; Table 4, p. 64, GN column for 2014; adjacent Results | supports | The regression used seasonal means of surface volumetric water content for 30 plots across eight campaigns. Its slope was −0.74 volumetric percentage points per °C, R² was 0.44, and P was less than 0.001. |
| E6 | curation/decisions.tsv; Item-level GROUND row habitatmech:PREGO.0aa17935ef | context_only | The original decision keeps the broader replacement ENVO field distinct from the separately minted GOLD geothermal field soil concept. The Icelandic study does not identify a PREGO member or a GOLD organism. |

## Limits And Additional Notes

- The five transects are nested in a single grassland. The study did not randomize an imposed heat treatment.
- This 2014 association uses plot means. The publication gives the number of campaigns without exact 2014 dates in Table 4. The study does not measure a drying rate, plant water stress or carbon stocks for this endpoint.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T152010Z-geothermal-field-surface-water
kind: record
repository: CultureBotAI/HabitatMech
title: Measured soil water and temperature in the Reykir geothermal field
started_at: '2026-12-15T15:17:04.426316Z'
finished_at: '2026-12-15T15:20:10.714391Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original paper, map, methods and Table
    4, then checked the native ENVO and PREGO context. A second curator independently
    verified the selected regression.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In 2014, warmer plots in the recently warmed grassland of the Reykir geothermal
  field had lower seasonal mean volumetric water content in the upper 5 cm. This is
  an association along a natural gradient.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/other/geothermally_active_field.yaml
    sha256: 2dec67c72440d4f3a9df7787634910e8643b74d4dfb53f6ec8d282fa11ea5f59
    role: target
  - path: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
    sha256: 28ac2f22ccf85140b9f872a82f38a70ac54da86c8732127e247a4d2d5e827e88
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:01001851
  label: geothermally active field
  path: data/habitats/other/geothermally_active_field.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermally_active_field.yaml
    role: Authoritative causal graph overlay
scope:
  description: The temperature and soil-water measurements from one field site and
    one year.
  selection: The 2014 recently warmed grassland at Reykir in the ForHot study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001851
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/geothermally_active_field.yaml
  locator: ENVO definition and the one PREGO taxon assertion
  accessed_at: '2026-12-15T15:20:10.714391Z'
  support: supports
  summary: The ENVO habitat covers fields with geothermal processes. PREGO supplied
    a single taxon assertion through a broad mapping from its obsolete term. The field
    record has no graph.
  snapshot_sha256: 2dec67c72440d4f3a9df7787634910e8643b74d4dfb53f6ec8d282fa11ea5f59
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: Vendored ENVO:01001851 definition
  accessed_at: '2026-12-15T15:20:10.714391Z'
  support: supports
  summary: The field class requires geothermal processes to occur within the field.
    It imposes no requirement that geothermal water be present in surface soil.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.16886/IAS.2016.05
  locator: Sigurdsson et al. (2016), experimental setup, pp. 56–58 and Figure 1
  accessed_at: '2026-12-15T15:20:10.714391Z'
  support: supports
  summary: Geothermal activity shifted into previously unheated ground at Reykir near
    Hveragerði in 2008. The recently warmed grassland, GN, was one of three study
    systems. Mapped hot spots formed the basis for transect placement.
  snapshot_sha256: 694c197e8e92055d0f6943ca89596786aa9e7d9cd3c2f25c4a15208fdc10f688
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.16886/IAS.2016.05
  locator: Methods, field measurements and statistical analysis, pp. 58–60
  accessed_at: '2026-12-15T15:20:10.714391Z'
  support: supports
  summary: Five grassland transects had six permanent plots each in 2014. Soil temperature
    was logged hourly at 10 cm beside the plots. A handheld Theta Probe measured water
    content at 0–5 cm. The predictor for regression was mean annual soil temperature
    measured for each plot.
  snapshot_sha256: 694c197e8e92055d0f6943ca89596786aa9e7d9cd3c2f25c4a15208fdc10f688
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.16886/IAS.2016.05
  locator: Table 4, p. 64, GN column for 2014; adjacent Results
  accessed_at: '2026-12-15T15:20:10.714391Z'
  support: supports
  summary: The regression used seasonal means of surface volumetric water content
    for 30 plots across eight campaigns. Its slope was −0.74 volumetric percentage
    points per °C, R² was 0.44, and P was less than 0.001.
  snapshot_sha256: 694c197e8e92055d0f6943ca89596786aa9e7d9cd3c2f25c4a15208fdc10f688
- evidence_id: E6
  kind: record_content
  reference: curation/decisions.tsv
  locator: Item-level GROUND row habitatmech:PREGO.0aa17935ef
  accessed_at: '2026-12-15T15:20:10.714391Z'
  support: context_only
  summary: The original decision keeps the broader replacement ENVO field distinct
    from the separately minted GOLD geothermal field soil concept. The Icelandic study
    does not identify a PREGO member or a GOLD organism.
  snapshot_sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/other/geothermally_active_field.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001851
  summary: The committed habitat passed native validation.
- check_id: C2
  name: Proposed overlay
  command: just validate-causal .temp/forhot/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001851
  summary: The field graph passed native overlay validation.
- check_id: C3
  name: Strict projected record
  command: just validate-strict .temp/forhot/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001851
  summary: The projected record had zero strict errors.
- check_id: C4
  name: Native projection
  command: python .temp/forhot/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001851
  summary: Only the field record changed among 3,218 records. All native paths were
    stable.
assessments:
- assessment_id: A1
  area: identity
  topic: Geothermal field and sampled plots
  outcome: supported
  target_ids:
  - ENVO:01001851
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Geothermal processes occur within the studied field. The record remains
    separate from the GOLD soil habitat and retains the breadth and count of its source
    mapping.
- assessment_id: A2
  area: graph
  topic: Observed temperature gradient and water content
  outcome: supported
  target_ids:
  - ENVO:01001851
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The temperature predictor was measured independently of the soil-water
    outcome. The plot supplied the seasonal regression unit. The eight measurement
    campaigns are repeated surveys.
- assessment_id: A3
  area: provenance
  topic: Study scope
  outcome: supported
  target_ids:
  - ENVO:01001851
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The sampled positions were chosen along a natural gradient. The association
    describes the 2014 GN plots and supplies no estimate of evapotranspiration or
    carbon-stock loss.
findings:
- finding_id: F1
  issue_key: envo-01001851-geothermal-field-surface-soil-water
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The measured field temperature and soil-water association is missing
  description: The graphless owner covers the geothermal field at Reykir. Its 2014
    grassland plots supply direct measurements of temperature and seasonal surface
    water content.
  target_ids:
  - ENVO:01001851
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermally_active_field.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Add the 2014 GN field temperature and surface soil-water association.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01001851
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermally_active_field.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Read the 2014 GN regression column and the methods specifying the temperature
    predictor.
  - Confirm the forced canary equals the projection plus its event, with the separate
    GOLD owner and PREGO mapping intact.
limitations:
- The five transects are nested in a single grassland. The study did not randomize
  an imposed heat treatment.
- This 2014 association uses plot means. The publication gives the number of campaigns
  without exact 2014 dates in Table 4. The study does not measure a drying rate, plant
  water stress or carbon stocks for this endpoint.
```
