# Maize root-tip growth pressure in compact loamy sand

- Review: 20261215T161739Z-maize-root-tip-soil-pressure
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T16:13:12.142835Z
- Finished UTC: 2026-12-15T16:17:39.583183Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At fixed cap status, restoring mucilage reduced mean root growth pressure. Without added mucilage, decapping increased the mean pressure. The readings pertain to living maize seminal roots in compact loamy sand.

## Scope And Provenance

Two contrasts in the compact-soil root pressure experiment.

Selection: The study manipulated the root cap and its surface mucilage, both located at the anatomical tip.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0001191 | data/habitats/host_associated/root_tip.yaml | generated | root tip |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-root_tip | passed | True | BTO:0001191 | The recorded native validation passed. |
| candidate-root_tip | passed | True | BTO:0001191 | The recorded native validation passed. |
| projected-strict | passed | True | BTO:0001191 | The recorded native validation passed. |

## Scientific And Domain Assessments

### Root growth pressure and factorial design

evidence: supported. Targets: BTO:0001191.

Table 2 separates the force-derived root growth pressure from independently measured soil penetrometer resistance. The tests concern the two factorial main effects.

## Findings

### F1: The root tip record lacks the measured response of maize tips in compact soil

minor / open / confirmed; issue key: bto-root-tip-maize-mucilage-growth-pressure.

The cap is part of the root tip. A controlled experiment quantified how restoring mucilage and removing the cap changed the pressure at this interface.

## Recommended Actions And Acceptance Checks

### ACT1

Represent the two root-tip comparisons and their pressure responses.

- Match cap condition, mucilage treatment and units to Table 2.
- Regenerate the anatomical record and retain the original PREGO taxon association rows.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/root_tip.yaml; BTO definition and PREGO source attestation | supports | The native BTO definition includes the root cap in the anatomical tip. PREGO reports three associated taxa. |
| E2 | https://doi.org/10.1093/aob/mch166; Materials and Methods, Experiment 2 | supports | The researchers compared intact and decapped living maize roots with and without restored mucilage in compact loamy sand. They computed root growth pressure from force divided by mean root cross-sectional area. |
| E3 | https://doi.org/10.1093/aob/mch166; Results, Table 2 and its footnote | supports | The intact-root means were 0.272 MPa without and 0.222 MPa with mucilage. In the absence of added mucilage, the decapped mean was 0.328 MPa. Each cell comprised seven to nine replicate plants. |
| E4 | https://doi.org/10.1093/aob/mch166; Statistical analysis and Table 2 | supports | The cap and mucilage main effects were significant in a two-way ANOVA. The reported interaction was nonsignificant. The authors report a single experiment. |

## Limits And Additional Notes

- The plant replicates come from one experiment. Pairwise significance tests for individual cell means were not reported.
- The data quantify the root pressure response in the studied soil. The study measured no microbial-community endpoint.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T161739Z-maize-root-tip-soil-pressure
kind: record
repository: CultureBotAI/HabitatMech
title: Maize root-tip growth pressure in compact loamy sand
started_at: '2026-12-15T16:13:12.142835Z'
finished_at: '2026-12-15T16:17:39.583183Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original article, checked the experimental
    factors and transcribed the table cells against the anatomical owner.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At fixed cap status, restoring mucilage reduced mean root growth pressure.
  Without added mucilage, decapping increased the mean pressure. The readings pertain
  to living maize seminal roots in compact loamy sand.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/root_tip.yaml
    sha256: 46b66976b3a269210628ad0fab849815e9bfb9c0b4230dd0a4ed1241f8efa3c9
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
targets:
- target_id: BTO:0001191
  label: root tip
  kind: generated
  path: data/habitats/host_associated/root_tip.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/root_tip.yaml
    role: Authoritative root tip graph overlay
scope:
  description: Two contrasts in the compact-soil root pressure experiment.
  selection: The study manipulated the root cap and its surface mucilage, both located
    at the anatomical tip.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - BTO:0001191
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/root_tip.yaml
  locator: BTO definition and PREGO source attestation
  summary: The native BTO definition includes the root cap in the anatomical tip.
    PREGO reports three associated taxa.
  snapshot_sha256: 46b66976b3a269210628ad0fab849815e9bfb9c0b4230dd0a4ed1241f8efa3c9
  accessed_at: '2026-12-15T16:17:39.583183Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/aob/mch166
  locator: Materials and Methods, Experiment 2
  summary: The researchers compared intact and decapped living maize roots with and
    without restored mucilage in compact loamy sand. They computed root growth pressure
    from force divided by mean root cross-sectional area.
  snapshot_sha256: e8cd92e81a689bbf4bfbf6033a9fbba0cda78ff6ee25e7c58013ec36aa2d025d
  accessed_at: '2026-12-15T16:17:39.583183Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/aob/mch166
  locator: Results, Table 2 and its footnote
  summary: The intact-root means were 0.272 MPa without and 0.222 MPa with mucilage.
    In the absence of added mucilage, the decapped mean was 0.328 MPa. Each cell comprised
    seven to nine replicate plants.
  snapshot_sha256: e8cd92e81a689bbf4bfbf6033a9fbba0cda78ff6ee25e7c58013ec36aa2d025d
  accessed_at: '2026-12-15T16:17:39.583183Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/aob/mch166
  locator: Statistical analysis and Table 2
  summary: The cap and mucilage main effects were significant in a two-way ANOVA.
    The reported interaction was nonsignificant. The authors report a single experiment.
  snapshot_sha256: e8cd92e81a689bbf4bfbf6033a9fbba0cda78ff6ee25e7c58013ec36aa2d025d
  accessed_at: '2026-12-15T16:17:39.583183Z'
  support: supports
checks:
- check_id: C1
  name: baseline-root_tip
  command: just validate data/habitats/host_associated/root_tip.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0001191
  summary: The recorded native validation passed.
- check_id: C2
  name: candidate-root_tip
  command: just validate-causal .temp/maize-root-tip/root_tip-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0001191
  summary: The recorded native validation passed.
- check_id: C3
  name: projected-strict
  command: just validate-strict .temp/maize-root-tip/root_tip-projected.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0001191
  summary: The recorded native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Root growth pressure and factorial design
  outcome: supported
  summary: Table 2 separates the force-derived root growth pressure from independently
    measured soil penetrometer resistance. The tests concern the two factorial main
    effects.
  target_ids:
  - BTO:0001191
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bto-root-tip-maize-mucilage-growth-pressure
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The root tip record lacks the measured response of maize tips in compact
    soil
  description: The cap is part of the root tip. A controlled experiment quantified
    how restoring mucilage and removing the cap changed the pressure at this interface.
  target_ids:
  - BTO:0001191
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/root_tip.yaml
    role: Authoritative root tip graph overlay
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: ACT1
  description: Represent the two root-tip comparisons and their pressure responses.
  target_ids:
  - BTO:0001191
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/root_tip.yaml
    role: Authoritative root tip graph overlay
  acceptance_checks:
  - Match cap condition, mucilage treatment and units to Table 2.
  - Regenerate the anatomical record and retain the original PREGO taxon association
    rows.
limitations:
- The plant replicates come from one experiment. Pairwise significance tests for individual
  cell means were not reported.
- The data quantify the root pressure response in the studied soil. The study measured
  no microbial-community endpoint.
```
