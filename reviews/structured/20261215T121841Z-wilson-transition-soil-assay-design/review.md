# Study design for the Goodwin Islands soil nitrate tracer assays

- Review: 20261215T121841Z-wilson-transition-soil-assay-design
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T12:17:55.015657Z
- Finished UTC: 2026-12-15T12:18:41.507864Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Both habitats represent the same Goodwin Islands soil-slurry experiment. The primary evidence on each graph identifies the preparation and two isotope-product measurements. Its design supports IN_VITRO on all six items.

## Scope And Provenance

The three primary-source study-design values in each of two existing soil graphs.

Selection: Both maintained overlays citing the Wilson and Megonigal isotope study, identified by an ignored-inclusive search of the overlay directory.
Coverage: partial; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base ae667ac490aab4ed66ac63b2cf45bf8745919f6e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7465227149 | data/habitats/terrestrial/wetland_upland_transition.yaml | generated | wetland-upland transition soil |
| habitatmech:GOLD.0bf8cdd127 | data/habitats/terrestrial/salt_marsh.yaml | generated | wetland-upland transition salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline validation | passed | True | habitatmech:GOLD.7465227149 | The native validator accepted the specified file. |
| overlay validation | passed | True | habitatmech:GOLD.7465227149 | The native validator accepted the specified file. |
| candidate validation | passed | True | habitatmech:GOLD.7465227149 | The native validator accepted the specified file. |
| baseline validation | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validator accepted the specified file. |
| overlay validation | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validator accepted the specified file. |
| candidate validation | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validator accepted the specified file. |

## Scientific And Domain Assessments

### Identity of the measured outputs

evidence: supported. Targets: habitatmech:GOLD.7465227149, habitatmech:GOLD.0bf8cdd127.

The Goodwin transition-zone values summarize three soil cores. Both records cite the same experiment and preserve the distinction between analytical duplicates and core replication.

### Primary study design

evidence: concern. Targets: habitatmech:GOLD.7465227149, habitatmech:GOLD.0bf8cdd127.

Both habitats represent the same Goodwin Islands soil-slurry experiment. The primary evidence on each graph identifies the preparation and two isotope-product measurements. Its design supports IN_VITRO on all six items.

## Findings

### F1: Slurry tracer assay has a broad study-design classification

minor / open / confirmed; issue key: wetland-upland-transition-wilson-isotope-assay-design.

The setting link identifies the particular assay conducted on the collected soil. The other two links record labeled nitrogen recovered as dinitrogen or ammonium. All three primary-source items use LABORATORY for a documented in vitro biochemical preparation.

### F2: Slurry tracer assay has a broad study-design classification

minor / open / confirmed; issue key: salt-marsh-wilson-isotope-assay-design.

The setting link identifies the particular assay conducted on the collected soil. The other two links record labeled nitrogen recovered as dinitrogen or ammonium. All three primary-source items use LABORATORY for a documented in vitro biochemical preparation.

## Recommended Actions And Acceptance Checks

### ACT1

Set the design of the six Wilson evidence items to IN_VITRO.

- Compare all graph fields and the reserve citation with their source-bound values.
- Inspect both forced native records and validate the per-owner histories.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1016/j.soilbio.2025.109904; Wilson and Megonigal, Methods 2.1, 2.4 and 2.5, Results 3.2, Figures 3c and 6c, Table 2 | supports | Three transition-zone soil cores from Goodwin Islands supplied separate homogenates. Duplicate portions were preincubated in sealed vials and received labeled nitrate. Isotope measurements quantified potential production of dinitrogen and ammonium in the assay. |
| E2 | docs/EVIDENCE_ASSESSMENT.md; Evidence source definitions for IN_VITRO and LABORATORY | supports | The repository uses the more specific in vitro design for a biochemical assay performed outside an intact organism. |
| E3 | curation/causal_graphs/wetland_upland_transition.yaml; wetland_transition_wilson2025_nitrate_tracer_products | supports | The primary paper is classified as LABORATORY on the material-to-assay link and both measured isotope-transfer links. |
| E4 | curation/causal_graphs/salt_marsh.yaml; saltmarsh_transition_wilson2025_nitrate_tracer_products | supports | The primary paper is classified as LABORATORY on the material-to-assay link and both measured isotope-transfer links. |

## Limits And Additional Notes

- The measured values are ex-situ potential rates from the same set of field cores. Neither record adds independent replication.
- The reserve citation on the narrower owner supports the site's geographic setting. Its existing PARTIAL assessment remains appropriate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T121841Z-wilson-transition-soil-assay-design
kind: batch
repository: CultureBotAI/HabitatMech
title: Study design for the Goodwin Islands soil nitrate tracer assays
started_at: '2026-12-15T12:17:55.015657Z'
finished_at: '2026-12-15T12:18:41.507864Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked both overlays against the original paper
    and prepared the correction.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: ae667ac490aab4ed66ac63b2cf45bf8745919f6e
  state: git_commit
  inputs:
  - path: curation/causal_graphs/salt_marsh.yaml
    sha256: aefe7cc6c65f3866663fcb924cde5ab7343f6b772043fd3d0333213379303e99
    role: context
  - path: curation/causal_graphs/wetland_upland_transition.yaml
    sha256: d6a844bd97505933a86164286cd84ef0e18f40a7e006e9db56c36ff35e038bf0
    role: context
  - path: data/habitats/terrestrial/salt_marsh.yaml
    sha256: cf507319647994b85f51f9ed8ba7d2e45fe0a5bec3d2bbc82d6795967f606279
    role: target
  - path: data/habitats/terrestrial/wetland_upland_transition.yaml
    sha256: 69ef184919554d5583c2891040fea114bcf2caa1f02bfffaeb0798424d9dcbab
    role: target
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261210T215406Z-wetland-transition-soil-applied-tracers-and-citations/review.yaml
    sha256: 38ac5d4ee6cad3cd17673c0c84f8a83a319aadd9d816411d9b9912c5b01e1f8b
    role: context
  - path: reviews/structured/20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers/review.yaml
    sha256: fb744e89ee5970132926543fc4857ee4b6b4620bb427a1f26d9d233984033a3d
    role: context
  - path: reviews/structured/20261215T113651Z-saltmarsh-reserve-assay-support/review.yaml
    sha256: a7b47c071ba0f42c044cb27528cb8163a4858e21e2bafe381efd33bf6d318b32
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.7465227149
  path: data/habitats/terrestrial/wetland_upland_transition.yaml
  label: wetland-upland transition soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Maintained causal graph
- target_id: habitatmech:GOLD.0bf8cdd127
  path: data/habitats/terrestrial/salt_marsh.yaml
  label: wetland-upland transition salt marsh soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Maintained causal graph
summary: Both habitats represent the same Goodwin Islands soil-slurry experiment.
  The primary evidence on each graph identifies the preparation and two isotope-product
  measurements. Its design supports IN_VITRO on all six items.
scope:
  description: The three primary-source study-design values in each of two existing
    soil graphs.
  selection: Both maintained overlays citing the Wilson and Megonigal isotope study,
    identified by an ignored-inclusive search of the overlay directory.
  coverage: partial
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.7465227149
  - habitatmech:GOLD.0bf8cdd127
checks:
- check_id: C1
  name: baseline validation
  command: just validate data/habitats/terrestrial/wetland_upland_transition.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validator accepted the specified file.
- check_id: C2
  name: overlay validation
  command: just validate-causal curation/causal_graphs/wetland_upland_transition.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validator accepted the specified file.
- check_id: C3
  name: candidate validation
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/wilson-study-design/wetland_upland_transition.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validator accepted the specified file.
- check_id: C4
  name: baseline validation
  command: just validate data/habitats/terrestrial/salt_marsh.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validator accepted the specified file.
- check_id: C5
  name: overlay validation
  command: just validate-causal curation/causal_graphs/salt_marsh.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validator accepted the specified file.
- check_id: C6
  name: candidate validation
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/wilson-study-design/salt_marsh.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validator accepted the specified file.
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2025.109904
  locator: Wilson and Megonigal, Methods 2.1, 2.4 and 2.5, Results 3.2, Figures 3c
    and 6c, Table 2
  summary: Three transition-zone soil cores from Goodwin Islands supplied separate
    homogenates. Duplicate portions were preincubated in sealed vials and received
    labeled nitrate. Isotope measurements quantified potential production of dinitrogen
    and ammonium in the assay.
  accessed_at: '2026-12-15T12:18:41.507864Z'
  support: supports
  snapshot_sha256: 35ff4ee9eba0068ea80c1962f42bec69467dd505e882152883ee858244b63dd6
- evidence_id: E2
  kind: authority
  reference: docs/EVIDENCE_ASSESSMENT.md
  locator: Evidence source definitions for IN_VITRO and LABORATORY
  summary: The repository uses the more specific in vitro design for a biochemical
    assay performed outside an intact organism.
  accessed_at: '2026-12-15T12:18:41.507864Z'
  support: supports
  snapshot_sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
- evidence_id: E3
  kind: record_content
  reference: curation/causal_graphs/wetland_upland_transition.yaml
  locator: wetland_transition_wilson2025_nitrate_tracer_products
  summary: The primary paper is classified as LABORATORY on the material-to-assay
    link and both measured isotope-transfer links.
  accessed_at: '2026-12-15T12:18:41.507864Z'
  support: supports
  snapshot_sha256: d6a844bd97505933a86164286cd84ef0e18f40a7e006e9db56c36ff35e038bf0
- evidence_id: E4
  kind: record_content
  reference: curation/causal_graphs/salt_marsh.yaml
  locator: saltmarsh_transition_wilson2025_nitrate_tracer_products
  summary: The primary paper is classified as LABORATORY on the material-to-assay
    link and both measured isotope-transfer links.
  accessed_at: '2026-12-15T12:18:41.507864Z'
  support: supports
  snapshot_sha256: aefe7cc6c65f3866663fcb924cde5ab7343f6b772043fd3d0333213379303e99
assessments:
- assessment_id: A1
  area: evidence
  topic: Identity of the measured outputs
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7465227149
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E1
  summary: The Goodwin transition-zone values summarize three soil cores. Both records
    cite the same experiment and preserve the distinction between analytical duplicates
    and core replication.
- assessment_id: A2
  area: evidence
  topic: Primary study design
  outcome: concern
  target_ids:
  - habitatmech:GOLD.7465227149
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Both habitats represent the same Goodwin Islands soil-slurry experiment.
    The primary evidence on each graph identifies the preparation and two isotope-product
    measurements. Its design supports IN_VITRO on all six items.
findings:
- finding_id: F1
  issue_key: wetland-upland-transition-wilson-isotope-assay-design
  category: evidence
  status: open
  severity: minor
  certainty: confirmed
  title: Slurry tracer assay has a broad study-design classification
  description: The setting link identifies the particular assay conducted on the collected
    soil. The other two links record labeled nitrogen recovered as dinitrogen or ammonium.
    All three primary-source items use LABORATORY for a documented in vitro biochemical
    preparation.
  target_ids:
  - habitatmech:GOLD.7465227149
  field_paths:
  - causal_graphs.edges.evidence.evidence_source
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Maintained causal graph
- finding_id: F2
  issue_key: salt-marsh-wilson-isotope-assay-design
  category: evidence
  status: open
  severity: minor
  certainty: confirmed
  title: Slurry tracer assay has a broad study-design classification
  description: The setting link identifies the particular assay conducted on the collected
    soil. The other two links record labeled nitrogen recovered as dinitrogen or ammonium.
    All three primary-source items use LABORATORY for a documented in vitro biochemical
    preparation.
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  field_paths:
  - causal_graphs.edges.evidence.evidence_source
  evidence_ids:
  - E1
  - E2
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Maintained causal graph
actions:
- action_id: ACT1
  description: Set the design of the six Wilson evidence items to IN_VITRO.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.7465227149
  - habitatmech:GOLD.0bf8cdd127
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Maintained causal graph
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Maintained causal graph
  acceptance_checks:
  - Compare all graph fields and the reserve citation with their source-bound values.
  - Inspect both forced native records and validate the per-owner histories.
limitations:
- The measured values are ex-situ potential rates from the same set of field cores.
  Neither record adds independent replication.
- The reserve citation on the narrower owner supports the site's geographic setting.
  Its existing PARTIAL assessment remains appropriate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T215406Z-wetland-transition-soil-applied-tracers-and-citations
  relationship: Previous scientific assessment of these records or the site citation.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers
  relationship: Previous scientific assessment of these records or the site citation.
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T113651Z-saltmarsh-reserve-assay-support
  relationship: Previous scientific assessment of these records or the site citation.
```
