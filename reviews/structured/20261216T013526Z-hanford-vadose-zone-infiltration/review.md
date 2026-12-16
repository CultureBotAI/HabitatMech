# Field wetting profiles in the Hanford vadose zone

- Review: 20261216T013526Z-hanford-vadose-zone-infiltration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:33:44.706475Z
- Finished UTC: 2026-12-16T01:35:26.657579Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Water applied along a surface line wetted the upper metre at both monitored positions. At one position water content also increased between 1 and 2 m depth.

## Scope And Provenance

Two access tubes west of the clastic dike during the 2002 Army Loop Road infiltration experiment at Hanford, Washington.

Selection: The field team applied water to the surface and measured wetting at depth in unsaturated sediment. The existing record describes a separate sediment incubation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base aaccda9657cf0e99b40c41105125fafb531b06b2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000328 | data/habitats/terrestrial/vadose_zone.yaml | generated | vadose zone |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000328 | The native validation passed. |
| overlay | passed | True | ENVO:00000328 | The native validation passed. |
| strict | passed | True | ENVO:00000328 | The native validation passed. |

## Scientific And Domain Assessments

### Depth-dependent wetting during a controlled field infiltration experiment

evidence: supported. Targets: ENVO:00000328.

The authors calibrated neutron counts against field cores. Figure 3.5 and section 3.2.2 identify the two access tubes and give the observed depth contrast and maxima.

## Findings

### F1: Depth-dependent wetting during a controlled field infiltration experiment has direct field evidence

minor / open / confirmed; issue key: hanford-vadose-zone-infiltration.

The authors calibrated neutron counts against field cores. Figure 3.5 and section 3.2.2 identify the two access tubes and give the observed depth contrast and maxima.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Hanford line-source infiltration experiment to the vadose zone record.

- Keep the position-specific maxima in cubic metres of water per cubic metre of sediment.
- Keep the deeper wetting observation distinct from the proposed geological explanation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/vadose_zone.yaml; Native identity and source attestation | supports | The field team applied water to the surface and measured wetting at depth in unsaturated sediment. The existing record describes a separate sediment incubation. |
| E2 | https://doi.org/10.2172/978552; Ward et al., PNNL-14150, section 3.2.2 and Figure 3.5, printed p. 3.6. Local snapshot is a curator transcription of the public report. | supports | Calibrated neutron-probe profiles give water content at two access tubes in the unsaturated sediments of the Army Loop Road site. |
| E3 | https://www.osti.gov/biblio/978552; DOE OSTI record 978552, report number, authors and DOI. | supports | The official report metadata identifies the FY 2002 field campaign and the report describing it. |

## Limits And Additional Notes

- The profiles compare two access tubes in one experimental transect. They do not establish a general wetting depth for the vadose zone.
- The authors considered a fine sediment lens as an explanation for the deeper response. The profiles alone do not demonstrate that flow path.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T013526Z-hanford-vadose-zone-infiltration
kind: record
repository: CultureBotAI/HabitatMech
title: Field wetting profiles in the Hanford vadose zone
started_at: '2026-12-16T01:33:44.706475Z'
finished_at: '2026-12-16T01:35:26.657579Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study results and checked their site, compartment
    and comparison against the generated record and prior review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Water applied along a surface line wetted the upper metre at both monitored
  positions. At one position water content also increased between 1 and 2 m depth.
source:
  git_revision: aaccda9657cf0e99b40c41105125fafb531b06b2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/vadose_zone.yaml
    sha256: 4b6058d2bb86bf3009d3b5d3ec6798498b6518e06f276c49583535748abd5503
    role: target
  - path: reviews/structured/20261215T113828Z-vadose-zone-experimental-evidence-design/review.yaml
    sha256: 99f6560885bf7479e05e4711950547f76b15a3a5a891c9b67a0f6ee833cd4ff7
    role: context
targets:
- target_id: ENVO:00000328
  label: vadose zone
  path: data/habitats/terrestrial/vadose_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative study graph
scope:
  description: Two access tubes west of the clastic dike during the 2002 Army Loop
    Road infiltration experiment at Hanford, Washington.
  selection: The field team applied water to the surface and measured wetting at depth
    in unsaturated sediment. The existing record describes a separate sediment incubation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000328
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vadose_zone.yaml
  locator: Native identity and source attestation
  summary: The field team applied water to the surface and measured wetting at depth
    in unsaturated sediment. The existing record describes a separate sediment incubation.
  snapshot_sha256: 4b6058d2bb86bf3009d3b5d3ec6798498b6518e06f276c49583535748abd5503
  accessed_at: '2026-12-16T01:35:26.657579Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2172/978552
  locator: Ward et al., PNNL-14150, section 3.2.2 and Figure 3.5, printed p. 3.6.
    Local snapshot is a curator transcription of the public report.
  summary: Calibrated neutron-probe profiles give water content at two access tubes
    in the unsaturated sediments of the Army Loop Road site.
  snapshot_sha256: 1096cd85f64ad678c7b554ede4c18abdc3281a194e1e5f9840a0a0b585a67129
  accessed_at: '2026-12-16T01:35:26.657579Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.osti.gov/biblio/978552
  locator: DOE OSTI record 978552, report number, authors and DOI.
  summary: The official report metadata identifies the FY 2002 field campaign and
    the report describing it.
  snapshot_sha256: d9fd0afedf174451fbdaadeb35f6582e769b2bdf91c53868c84315a8b35b7fa4
  accessed_at: '2026-12-16T01:35:26.657579Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/vadose_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hanford-vadose-zone-infiltration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hanford-vadose-zone-infiltration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hanford-vadose-zone-infiltration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Depth-dependent wetting during a controlled field infiltration experiment
  outcome: supported
  summary: The authors calibrated neutron counts against field cores. Figure 3.5 and
    section 3.2.2 identify the two access tubes and give the observed depth contrast
    and maxima.
  target_ids:
  - ENVO:00000328
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: hanford-vadose-zone-infiltration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Depth-dependent wetting during a controlled field infiltration experiment
    has direct field evidence
  description: The authors calibrated neutron counts against field cores. Figure 3.5
    and section 3.2.2 identify the two access tubes and give the observed depth contrast
    and maxima.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00000328
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Hanford line-source infiltration experiment to the vadose zone
    record.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the position-specific maxima in cubic metres of water per cubic metre of
    sediment.
  - Keep the deeper wetting observation distinct from the proposed geological explanation.
  target_ids:
  - ENVO:00000328
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative study graph
limitations:
- The profiles compare two access tubes in one experimental transect. They do not
  establish a general wetting depth for the vadose zone.
- The authors considered a fine sediment lens as an explanation for the deeper response.
  The profiles alone do not demonstrate that flow path.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T113828Z-vadose-zone-experimental-evidence-design
  relationship: The prior review documents the source identity and its existing qualifications.
```
