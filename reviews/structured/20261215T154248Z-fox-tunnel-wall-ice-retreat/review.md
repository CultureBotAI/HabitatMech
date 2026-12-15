# Wedge ice and loess retreat in the Fox permafrost tunnel

- Review: 20261215T154248Z-fox-tunnel-wall-ice-retreat
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T15:39:00.548034Z
- Finished UTC: 2026-12-15T15:42:48.588527Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Over 386 days wedge ice retreated farther than adjacent ice-cemented loess at a marked wall in the Fox tunnel. The site and relative displacement both match the proposed physical graph.

## Scope And Provenance

The instrumented tunnel wall in the first measurement campaign of Douglas and Mellon (2019).

Selection: The authors located a paired field comparison inside a named permafrost tunnel.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0b9c7e79e06f6997d006dec3b5c685498a89300d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000068 | data/habitats/terrestrial/tunnel.yaml | generated | tunnel |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-tunnel | passed | True | ENVO:00000068 | The committed tunnel record passed closed-schema validation. |
| candidate-tunnel | passed | True | ENVO:00000068 | The graph for the Fox tunnel wall passed native validation. |
| projected-strict | passed | True | ENVO:00000068 | The regenerated tunnel candidate passed strict validation. |

## Scientific And Domain Assessments

### Paired wall material and relative retreat

evidence: supported. Targets: ENVO:00000068.

The measured difference is relative retreat at one marked feature. The historic tunnel exposures in the second campaign have different ages and spatial reference points.

## Findings

### F1: The Fox tunnel wall measurements can fill the graph gap

minor / open / confirmed; issue key: envo-00000068-causal-evidence-gap.

The reviewed record has no graph. A marked exposure in the Fox permafrost tunnel offers direct evidence of different sublimation responses in adjacent materials.

## Recommended Actions And Acceptance Checks

### ACT1

Add the instrumented Fox tunnel wall as a site-specific graph.

- Verify the duration, paired materials and relative retreat distance against the authors’ original measurements and photographs.
- Preserve the earlier synonym correction and source attestation when regenerating the record. Validate the canary and new history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tunnel.yaml; Definition, PREGO attestation, synonyms and curation history | supports | The record is an underground or underwater passage. Its one PREGO taxon observation is independent of the physical study. The December curation event corrected the ENVO cave alias. |
| E2 | https://doi.org/10.1038/s41467-019-09410-8; Study site and measurements and observations | supports | The study site is the excavated permafrost tunnel at Fox, Alaska. One marked feature 32 m into the main tunnel exposed wedge ice adjacent to ice-cemented loess. |
| E3 | https://doi.org/10.1038/s41467-019-09410-8; Figure 2a–f and the 386-day wall measurements | supports | Repeated measurements showed that the wedge ice retreated 1–2 cm farther into the marked wall than the adjacent loess over the first campaign. The sequence of photographs tracks that same feature. |
| E4 | reviews/structured/20261215T102506Z-tunnel-source-review/review.yaml; F3 and its proposed ice-wedge isolate evidence | supports | The previous audit left the tunnel graph open after examining an isolate study. It also documented two separate synonym findings. |

## Limits And Additional Notes

- One paired exposure supports the observed difference between these materials at this tunnel wall.
- The PREGO isolate and the synonym findings are outside the scope of the physical measurements.
- The authors make the underlying data available on request. This review used their reported measurements and photographs.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T154248Z-fox-tunnel-wall-ice-retreat
kind: record
repository: CultureBotAI/HabitatMech
title: Wedge ice and loess retreat in the Fox permafrost tunnel
started_at: '2026-12-15T15:39:00.548034Z'
finished_at: '2026-12-15T15:42:48.588527Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the original figure and its caption, verified
    the measurement endpoints in the publisher PDF and checked the versioned full
    text against the published DOI.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Over 386 days wedge ice retreated farther than adjacent ice-cemented loess
  at a marked wall in the Fox tunnel. The site and relative displacement both match
  the proposed physical graph.
source:
  git_revision: 0b9c7e79e06f6997d006dec3b5c685498a89300d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tunnel.yaml
    sha256: 57bcb1ca419fb2aeec47e0706507e9759d97564c9524b56aee4a7e16ab64aa4f
    role: target
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261215T102506Z-tunnel-source-review/review.yaml
    sha256: 0ee6109a69f78d057c4f94aeebb2038ae042f0d51d15fe4cae76411b23eac407
    role: context
targets:
- target_id: ENVO:00000068
  label: tunnel
  kind: generated
  path: data/habitats/terrestrial/tunnel.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tunnel.yaml
    role: Tunnel causal graph overlay
scope:
  description: The instrumented tunnel wall in the first measurement campaign of Douglas
    and Mellon (2019).
  selection: The authors located a paired field comparison inside a named permafrost
    tunnel.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000068
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tunnel.yaml
  locator: Definition, PREGO attestation, synonyms and curation history
  summary: The record is an underground or underwater passage. Its one PREGO taxon
    observation is independent of the physical study. The December curation event
    corrected the ENVO cave alias.
  accessed_at: '2026-12-15T15:42:48.588527Z'
  support: supports
  snapshot_sha256: 57bcb1ca419fb2aeec47e0706507e9759d97564c9524b56aee4a7e16ab64aa4f
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-019-09410-8
  locator: Study site and measurements and observations
  summary: The study site is the excavated permafrost tunnel at Fox, Alaska. One marked
    feature 32 m into the main tunnel exposed wedge ice adjacent to ice-cemented loess.
  accessed_at: '2026-12-15T15:42:48.588527Z'
  support: supports
  snapshot_sha256: 9d07d07dceee7caa1529c357e843f8925487c6b700a7c7cb081f7925d6a1b487
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-019-09410-8
  locator: Figure 2a–f and the 386-day wall measurements
  summary: Repeated measurements showed that the wedge ice retreated 1–2 cm farther
    into the marked wall than the adjacent loess over the first campaign. The sequence
    of photographs tracks that same feature.
  accessed_at: '2026-12-15T15:42:48.588527Z'
  support: supports
  snapshot_sha256: 9d07d07dceee7caa1529c357e843f8925487c6b700a7c7cb081f7925d6a1b487
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261215T102506Z-tunnel-source-review/review.yaml
  locator: F3 and its proposed ice-wedge isolate evidence
  summary: The previous audit left the tunnel graph open after examining an isolate
    study. It also documented two separate synonym findings.
  accessed_at: '2026-12-15T15:42:48.588527Z'
  support: supports
  snapshot_sha256: 0ee6109a69f78d057c4f94aeebb2038ae042f0d51d15fe4cae76411b23eac407
checks:
- check_id: C1
  name: baseline-tunnel
  command: just validate data/habitats/terrestrial/tunnel.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000068
  summary: The committed tunnel record passed closed-schema validation.
- check_id: C2
  name: candidate-tunnel
  command: just validate-causal .temp/fox-tunnel/tunnel-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000068
  summary: The graph for the Fox tunnel wall passed native validation.
- check_id: C3
  name: projected-strict
  command: just validate-strict .temp/fox-tunnel/tunnel-projected.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000068
  summary: The regenerated tunnel candidate passed strict validation.
assessments:
- assessment_id: A1
  area: evidence
  topic: Paired wall material and relative retreat
  outcome: supported
  summary: The measured difference is relative retreat at one marked feature. The
    historic tunnel exposures in the second campaign have different ages and spatial
    reference points.
  target_ids:
  - ENVO:00000068
  evidence_ids:
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: envo-00000068-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Fox tunnel wall measurements can fill the graph gap
  description: The reviewed record has no graph. A marked exposure in the Fox permafrost
    tunnel offers direct evidence of different sublimation responses in adjacent materials.
  target_ids:
  - ENVO:00000068
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tunnel.yaml
    role: Tunnel causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261215T102506Z-tunnel-source-review
    finding_id: F3
actions:
- action_id: ACT1
  description: Add the instrumented Fox tunnel wall as a site-specific graph.
  target_ids:
  - ENVO:00000068
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tunnel.yaml
    role: Tunnel causal graph overlay
  acceptance_checks:
  - Verify the duration, paired materials and relative retreat distance against the
    authors’ original measurements and photographs.
  - Preserve the earlier synonym correction and source attestation when regenerating
    the record. Validate the canary and new history.
limitations:
- One paired exposure supports the observed difference between these materials at
  this tunnel wall.
- The PREGO isolate and the synonym findings are outside the scope of the physical
  measurements.
- The authors make the underlying data available on request. This review used their
  reported measurements and photographs.
```
