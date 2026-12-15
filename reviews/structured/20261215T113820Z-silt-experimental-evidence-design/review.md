# Study design for treatment and strength testing of silt specimens

- Review: 20261215T113820Z-silt-experimental-evidence-design
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:35:09Z
- Finished UTC: 2026-12-15T11:38:20.360689Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The hatched treatment bar is higher than the blank-medium bar at Pb0.1. The quantity is unconfined compressive strength of cured material. This is a mechanical specimen test. Both graph evidence items currently use OTHER.

## Scope And Provenance

The setting and response evidence in one current graph.

Selection: One of three controlled environmental experiments flagged by a source-type audit.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000016 | data/habitats/terrestrial/silt.yaml | generated | silt |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-strict | passed | True | ENVO:01000016 | All three complete baseline records pass. |
| silt-baseline | passed | True | ENVO:01000016 | The current mechanism overlay validates. |
| silt-candidate | passed | True | ENVO:01000016 | The proposed study types and context note validate. |
| projected-strict | passed | True | ENVO:01000016 | The three native projected records pass. Only the selected three of 3218 owner concepts change. |

## Scientific And Domain Assessments

### Field source and experimental material

provenance: supported. Targets: ENVO:01000016.

Zha et al. (2021), Methods 2.1.2 and 2.2.1–2.2.2, Table 1. The authors sampled silt from a foundation pit and prepared cured specimens for laboratory compression testing. The culture preparation replaced blank medium in the selected treatment. The independently recorded GOLD source counts describe the habitat.

### Recorded measurement and comparator

evidence: supported. Targets: ENVO:01000016.

The hatched treatment bar is higher than the blank-medium bar at Pb0.1. The quantity is unconfined compressive strength of cured material. This is a mechanical specimen test.

### Study design on both edges

graph: concern. Targets: ENVO:01000016.

The two predicates name an experimental context and its measured response. The paper directly supports both. LABORATORY describes the experiment more specifically than OTHER.

## Findings

### F1: The evidence design is missing for the treatment and its measured response

minor / open / confirmed; issue key: silt-experimental-evidence-design.

The cited primary source documents the design on both edges. OTHER obscures the type of evidence supporting the graph and the context note repeats the generic assignment.

## Recommended Actions And Acceptance Checks

### A1

Assign LABORATORY to the experimental context and measured response and clarify the field source in the context note.

- Keep all graph, node and edge identifiers, comparator, result direction and citations.
- Check the complete generated record against the source-checked proposal and its authentic appended event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/silt.yaml; Both graph edges and complete generated record | supports | The two supporting evidence items use OTHER for a specifically documented experiment. The context note also names the fallback value. |
| E2 | https://doi.org/10.3390/cryst11111303; Original Methods 2.1.2 and 2.2.1–2.2.2, pp. 3–4, and Table 1 | supports | Zha et al. (2021), Methods 2.1.2 and 2.2.1–2.2.2, Table 1. The authors sampled silt from a foundation pit and prepared cured specimens for laboratory compression testing. The culture preparation replaced blank medium in the selected treatment. The independently recorded GOLD source counts describe the habitat. |
| E3 | https://doi.org/10.3390/cryst11111303; Results 3.3 and Figure 8, pp. 10–11, Pb0.1 bars | supports | The hatched treatment bar is higher than the blank-medium bar at Pb0.1. The quantity is unconfined compressive strength of cured material. This is a mechanical specimen test. |
| E4 | src/habitatmech/schema/habitatmech.yaml; EvidenceSourceEnum and SupportLevelEnum | supports | The evidence-source field records the study design behind the narrow claim. The findings below cover the existing experiment and measured endpoint. |
| E5 | reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml; 20261212T183231Z-eighteen-owners-applied-followup F13 | context_only | A previous applied review resolved the original graph-addition finding. This assessment addresses the evidence classifications of the existing graph. |

## Limits And Additional Notes

- The paper does not establish independent specimen count, error-bar meaning or figure-specific dry density. The culture preparation and blank-medium arms do not identify the effect of viable cells alone.
- The prior graph-addition family remains resolved at 20261212T183231Z-eighteen-owners-applied-followup F13.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T113820Z-silt-experimental-evidence-design
kind: record
repository: CultureBotAI/HabitatMech
title: Study design for treatment and strength testing of silt specimens
started_at: '2026-12-15T11:35:09Z'
finished_at: '2026-12-15T11:38:20.360689Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the experiment and existing graph with
    the retained original methods, result and figure or table, and prepared the candidate.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/silt.yaml
    sha256: e24e6027cbcf7a1dd932d6ed82ba2fbff8ed75e4f3f4445bf710f3833c01b3bd
    role: context
  - path: data/habitats/terrestrial/silt.yaml
    sha256: 2393c71e3056f6eb614714aa9c6635c3bfb5468ca27cc4d4420808c19a6975bf
    role: target
  - path: reviews/structured/20261212T023504Z-silt-culture-preparation-strength-response/review.yaml
    sha256: 7021512c923e31662fabd51c40f59036cc12dbb9e38242edd3474b18ceaafe69
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:01000016
  path: data/habitats/terrestrial/silt.yaml
  kind: generated
  label: silt
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative mechanism overlay
summary: The hatched treatment bar is higher than the blank-medium bar at Pb0.1. The
  quantity is unconfined compressive strength of cured material. This is a mechanical
  specimen test. Both graph evidence items currently use OTHER.
scope:
  description: The setting and response evidence in one current graph.
  selection: One of three controlled environmental experiments flagged by a source-type
    audit.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000016
checks:
- check_id: C1
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/silt.yaml data/habitats/terrestrial/vadose_zone.yaml
    data/habitats/terrestrial/sea_coast.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: All three complete baseline records pass.
- check_id: C2
  name: silt-baseline
  command: just validate-causal curation/causal_graphs/silt.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The current mechanism overlay validates.
- check_id: C3
  name: silt-candidate
  command: just validate-causal .temp/assay-design/silt.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The proposed study types and context note validate.
- check_id: C4
  name: projected-strict
  command: just validate-strict .temp/assay-design/silt-record.yaml .temp/assay-design/vadose_zone-record.yaml
    .temp/assay-design/sea_coast-record.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The three native projected records pass. Only the selected three of 3218
    owner concepts change.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/silt.yaml
  locator: Both graph edges and complete generated record
  summary: The two supporting evidence items use OTHER for a specifically documented
    experiment. The context note also names the fallback value.
  support: supports
  accessed_at: '2026-12-15T11:38:20.329261Z'
  snapshot_sha256: e24e6027cbcf7a1dd932d6ed82ba2fbff8ed75e4f3f4445bf710f3833c01b3bd
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/cryst11111303
  locator: Original Methods 2.1.2 and 2.2.1–2.2.2, pp. 3–4, and Table 1
  summary: Zha et al. (2021), Methods 2.1.2 and 2.2.1–2.2.2, Table 1. The authors
    sampled silt from a foundation pit and prepared cured specimens for laboratory
    compression testing. The culture preparation replaced blank medium in the selected
    treatment. The independently recorded GOLD source counts describe the habitat.
  support: supports
  accessed_at: '2026-12-15T11:38:20.329631Z'
  snapshot_sha256: f5ce6675ceeb474309ef9c48c5137bc588297cbf39a8299c1fb7067235e7bab9
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/cryst11111303
  locator: Results 3.3 and Figure 8, pp. 10–11, Pb0.1 bars
  summary: The hatched treatment bar is higher than the blank-medium bar at Pb0.1.
    The quantity is unconfined compressive strength of cured material. This is a mechanical
    specimen test.
  support: supports
  accessed_at: '2026-12-15T11:38:20.343895Z'
  snapshot_sha256: f5ce6675ceeb474309ef9c48c5137bc588297cbf39a8299c1fb7067235e7bab9
- evidence_id: E4
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: EvidenceSourceEnum and SupportLevelEnum
  summary: The evidence-source field records the study design behind the narrow claim.
    The findings below cover the existing experiment and measured endpoint.
  support: supports
  accessed_at: '2026-12-15T11:38:20.358224Z'
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
  locator: 20261212T183231Z-eighteen-owners-applied-followup F13
  summary: A previous applied review resolved the original graph-addition finding.
    This assessment addresses the evidence classifications of the existing graph.
  support: context_only
  accessed_at: '2026-12-15T11:38:20.358726Z'
  snapshot_sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
assessments:
- assessment_id: A1
  area: provenance
  topic: Field source and experimental material
  outcome: supported
  target_ids:
  - ENVO:01000016
  evidence_ids:
  - E1
  - E2
  summary: Zha et al. (2021), Methods 2.1.2 and 2.2.1–2.2.2, Table 1. The authors
    sampled silt from a foundation pit and prepared cured specimens for laboratory
    compression testing. The culture preparation replaced blank medium in the selected
    treatment. The independently recorded GOLD source counts describe the habitat.
- assessment_id: A2
  area: evidence
  topic: Recorded measurement and comparator
  outcome: supported
  target_ids:
  - ENVO:01000016
  evidence_ids:
  - E2
  - E3
  summary: The hatched treatment bar is higher than the blank-medium bar at Pb0.1.
    The quantity is unconfined compressive strength of cured material. This is a mechanical
    specimen test.
- assessment_id: A3
  area: graph
  topic: Study design on both edges
  outcome: concern
  target_ids:
  - ENVO:01000016
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The two predicates name an experimental context and its measured response.
    The paper directly supports both. LABORATORY describes the experiment more specifically
    than OTHER.
findings:
- finding_id: F1
  issue_key: silt-experimental-evidence-design
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The evidence design is missing for the treatment and its measured response
  description: The cited primary source documents the design on both edges. OTHER
    obscures the type of evidence supporting the graph and the context note repeats
    the generic assignment.
  target_ids:
  - ENVO:01000016
  field_paths:
  - causal_graphs[0].edges[0].evidence[0].evidence_source
  - causal_graphs[0].edges[0].evidence[0].notes
  - causal_graphs[0].edges[1].evidence[0].evidence_source
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative mechanism overlay
actions:
- action_id: A1
  description: Assign LABORATORY to the experimental context and measured response
    and clarify the field source in the context note.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000016
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Keep all graph, node and edge identifiers, comparator, result direction and citations.
  - Check the complete generated record against the source-checked proposal and its
    authentic appended event.
limitations:
- The paper does not establish independent specimen count, error-bar meaning or figure-specific
  dry density. The culture preparation and blank-medium arms do not identify the effect
  of viable cells alone.
- The prior graph-addition family remains resolved at 20261212T183231Z-eighteen-owners-applied-followup
  F13.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T023504Z-silt-culture-preparation-strength-response
  relationship: Previously assessed the graph addition for this owner.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: Previously assessed the graph addition for this owner.
```
