# Relative land subsidence in the Imperial Valley sector of the Salton Trough

- Review: 20261215T152329Z-salton-trough-relative-subsidence
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T15:19:47Z
- Finished UTC: 2026-12-15T15:23:29.977766Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Cropland along the southern Salton Sea shore subsided about 3.5 cm per year relative to Y58 during 1972–77. The author interpreted the pattern as tectonic and identified surface loading as a possible contributor.

## Scope And Provenance

The local observation on cropland along the southern shore, based on the combined 1972–77 land-leveling surveys.

Selection: Geodetic field observations on an explicitly identified continental structural trough.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000499 | data/habitats/terrestrial/trough.yaml | generated | trough |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline closed validation | passed | True | ENVO:00000499 | The graphless trough record passed. |
| Baseline strict validation | passed | True | ENVO:00000499 | The native trough record passed strict validation. |
| Candidate overlay | passed | True | ENVO:00000499 | The proposed two-edge field graph passed native overlay validation. |
| Prospective generation and strict validation | passed | True | ENVO:00000499 | The complete native projection changed only the trough graph among 3,218 records. The projected record passed strict validation. |

## Scientific And Domain Assessments

### Continental sector of the Salton Trough

identity: supported. Targets: ENVO:00000499.

The original report identifies the surveyed land as part of a sediment-filled structural trough. The land-surface measurements apply to its Imperial Valley floor.

### Reference and quantitative scope

evidence: supported. Targets: ENVO:00000499.

The combined map and conclusions support the local annualized land-surface displacement against Y58. Dotted 1927 topographic contours use a different reference and unit.

### Observed elevation change and inferred origin

graph: supported. Targets: ENVO:00000499.

Field observations directly support the elevation decrease. The source partly supports its tectonic interpretation and allows a contribution from loading.

## Findings

### F1: A geodetic survey provides a direct field observation on the trough floor

minor / open / confirmed; issue key: salton-trough-relative-land-subsidence.

The graphless record admits a site-specific example at the southern shore of the Salton Sea. Lofgren measured land displacement relative to a benchmark and gave an interpretation of its crustal origin.

## Recommended Actions And Acceptance Checks

### A1

Record the measured relative subsidence in the Imperial Valley sector of the Salton Trough and qualify the inferred tectonic contribution.

- Verify the land-surface datum, period, units and shore location against Figure 3 and Conclusions 2–4.
- Force a native canary and preserve the existing parent and PREGO source assertions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/trough.yaml; Complete baseline record, including ontology definition, parent and PREGO source assertion | supports | The record describes a laterally extended structural depression and includes oceanic and continental examples within its scope. The PREGO attestation supplies 1,098 taxon assertions without a site-level crosswalk to this leveling network. |
| E2 | data/raw/ontology_terms.tsv; ENVO:00000499 | supports | The frozen ENVO label is trough. The term is defined as an elongated structural depression; its definition permits a basin or rift. |
| E3 | https://pubs.usgs.gov/of/1978/0910/report.pdf; Introduction, printed p. 1, and survey reference, pp. 2–3 | supports | Lofgren identifies Imperial Valley as part of a deep structural trough filled with sediment. Three first- and second-order leveling surveys used Y58 southwest of El Centro as an assumed-stable reference outside the trough. |
| E4 | https://pubs.usgs.gov/of/1978/0910/report.pdf; Figure 3, PDF page 10; Conclusion 2, printed p. 3 | supports | The map shows change in land-surface elevation for 1972–77. The accompanying conclusion gives approximately 3.5 cm per year of relative subsidence of cropland along the southern Salton Sea shore. |
| E5 | https://pubs.usgs.gov/of/1978/0910/report.pdf; Measured Changes, pp. 2–3; Conclusions 3–4, printed p. 3 | supports | Lofgren related the shape of the measured displacement contours to continuing tectonism. The report leaves a possible contribution from water and sediment loading unresolved. |

## Limits And Additional Notes

- The result is relative to an assumed-stable benchmark outside the trough. Its spatial scope is the southern-shore cropland within the surveyed Imperial Valley sector.
- The leveling observations do not apportion movement among underlying processes. Water and sediment loading were proposed as influences. The study gives no experimental test of that interpretation or soil-compaction measurement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T152329Z-salton-trough-relative-subsidence
kind: record
repository: CultureBotAI/HabitatMech
title: Relative land subsidence in the Imperial Valley sector of the Salton Trough
started_at: '2026-12-15T15:19:47Z'
finished_at: '2026-12-15T15:23:29.977766Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the original USGS report and Figure 3.
    A second reader independently verified the location, period, annual rate, assumed-stable
    datum and limits of tectonic attribution.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/trough.yaml
    sha256: 77ebca4cf3926634a39c94fab54f08750172976131a1ecd2e610e10df7b8c50f
    role: target
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
targets:
- target_id: ENVO:00000499
  path: data/habitats/terrestrial/trough.yaml
  kind: generated
  label: trough
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trough.yaml
    role: Trough causal graph overlay
scope:
  description: The local observation on cropland along the southern shore, based on
    the combined 1972–77 land-leveling surveys.
  selection: Geodetic field observations on an explicitly identified continental structural
    trough.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000499
summary: Cropland along the southern Salton Sea shore subsided about 3.5 cm per year
  relative to Y58 during 1972–77. The author interpreted the pattern as tectonic and
  identified surface loading as a possible contributor.
checks:
- check_id: C1
  name: Baseline closed validation
  command: just validate data/habitats/terrestrial/trough.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000499
  summary: The graphless trough record passed.
- check_id: C2
  name: Baseline strict validation
  command: just validate-strict data/habitats/terrestrial/trough.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000499
  summary: The native trough record passed strict validation.
- check_id: C3
  name: Candidate overlay
  command: just validate-causal .temp/salton-trough/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000499
  summary: The proposed two-edge field graph passed native overlay validation.
- check_id: C4
  name: Prospective generation and strict validation
  command: just validate-strict .temp/salton-trough/trough.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000499
  summary: The complete native projection changed only the trough graph among 3,218
    records. The projected record passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/trough.yaml
  locator: Complete baseline record, including ontology definition, parent and PREGO
    source assertion
  summary: The record describes a laterally extended structural depression and includes
    oceanic and continental examples within its scope. The PREGO attestation supplies
    1,098 taxon assertions without a site-level crosswalk to this leveling network.
  support: supports
  accessed_at: '2026-12-15T15:23:29.861375Z'
  snapshot_sha256: 77ebca4cf3926634a39c94fab54f08750172976131a1ecd2e610e10df7b8c50f
- evidence_id: E2
  kind: database
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00000499
  summary: The frozen ENVO label is trough. The term is defined as an elongated structural
    depression; its definition permits a basin or rift.
  support: supports
  accessed_at: '2026-12-15T15:23:29.861375Z'
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: primary_source
  reference: https://pubs.usgs.gov/of/1978/0910/report.pdf
  locator: Introduction, printed p. 1, and survey reference, pp. 2–3
  summary: Lofgren identifies Imperial Valley as part of a deep structural trough
    filled with sediment. Three first- and second-order leveling surveys used Y58
    southwest of El Centro as an assumed-stable reference outside the trough.
  support: supports
  accessed_at: '2026-12-15T15:23:29.861375Z'
  snapshot_sha256: b031b4b962ee5c4dcf114bc0b0635383a43e062008d23e44abe9e1bce27b3f3e
- evidence_id: E4
  kind: primary_source
  reference: https://pubs.usgs.gov/of/1978/0910/report.pdf
  locator: Figure 3, PDF page 10; Conclusion 2, printed p. 3
  summary: The map shows change in land-surface elevation for 1972–77. The accompanying
    conclusion gives approximately 3.5 cm per year of relative subsidence of cropland
    along the southern Salton Sea shore.
  support: supports
  accessed_at: '2026-12-15T15:23:29.861375Z'
  snapshot_sha256: b031b4b962ee5c4dcf114bc0b0635383a43e062008d23e44abe9e1bce27b3f3e
- evidence_id: E5
  kind: primary_source
  reference: https://pubs.usgs.gov/of/1978/0910/report.pdf
  locator: Measured Changes, pp. 2–3; Conclusions 3–4, printed p. 3
  summary: Lofgren related the shape of the measured displacement contours to continuing
    tectonism. The report leaves a possible contribution from water and sediment loading
    unresolved.
  support: supports
  accessed_at: '2026-12-15T15:23:29.861375Z'
  snapshot_sha256: b031b4b962ee5c4dcf114bc0b0635383a43e062008d23e44abe9e1bce27b3f3e
assessments:
- assessment_id: A1
  area: identity
  topic: Continental sector of the Salton Trough
  outcome: supported
  target_ids:
  - ENVO:00000499
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The original report identifies the surveyed land as part of a sediment-filled
    structural trough. The land-surface measurements apply to its Imperial Valley
    floor.
- assessment_id: A2
  area: evidence
  topic: Reference and quantitative scope
  outcome: supported
  target_ids:
  - ENVO:00000499
  evidence_ids:
  - E3
  - E4
  summary: The combined map and conclusions support the local annualized land-surface
    displacement against Y58. Dotted 1927 topographic contours use a different reference
    and unit.
- assessment_id: A3
  area: graph
  topic: Observed elevation change and inferred origin
  outcome: supported
  target_ids:
  - ENVO:00000499
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Field observations directly support the elevation decrease. The source
    partly supports its tectonic interpretation and allows a contribution from loading.
findings:
- finding_id: F1
  issue_key: salton-trough-relative-land-subsidence
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: A geodetic survey provides a direct field observation on the trough floor
  description: The graphless record admits a site-specific example at the southern
    shore of the Salton Sea. Lofgren measured land displacement relative to a benchmark
    and gave an interpretation of its crustal origin.
  target_ids:
  - ENVO:00000499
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
    path: curation/causal_graphs/trough.yaml
    role: Trough causal graph overlay
actions:
- action_id: A1
  description: Record the measured relative subsidence in the Imperial Valley sector
    of the Salton Trough and qualify the inferred tectonic contribution.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000499
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trough.yaml
    role: Trough causal graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the land-surface datum, period, units and shore location against Figure
    3 and Conclusions 2–4.
  - Force a native canary and preserve the existing parent and PREGO source assertions.
limitations:
- The result is relative to an assumed-stable benchmark outside the trough. Its spatial
  scope is the southern-shore cropland within the surveyed Imperial Valley sector.
- The leveling observations do not apportion movement among underlying processes.
  Water and sediment loading were proposed as influences. The study gives no experimental
  test of that interpretation or soil-compaction measurement.
```
