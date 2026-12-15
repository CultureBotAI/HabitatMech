# Surface carbon dioxide efflux from an exposed boreal C horizon

- Review: 20261215T215745Z-boreal-c-horizon-field
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:56:29.860251Z
- Finished UTC: 2026-12-15T21:57:45.514848Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Hyytiälä, chamber measurements at the exposed C horizon in clear-cut soil showed lower CO₂ efflux than measurements at the surface of the adjacent uncut stand.

## Scope And Provenance

Chamber efflux at the exposed C-horizon surface and the adjacent uncut forest surface.

Selection: The native record identifies C-horizon soil in a boreal forest. Pumpanen and colleagues excavated to that named mineral horizon in a Finnish conifer stand.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3bbb8de388 | data/habitats/terrestrial/c_horizon_substratum.yaml | generated | boreal forest soil C horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3bbb8de388 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3bbb8de388 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3bbb8de388 | The native validation passed. |

## Scientific And Domain Assessments

### CO₂ leaving an exposed C-horizon surface in a prepared boreal clear-cut

evidence: supported. Targets: habitatmech:GOLD.3bbb8de388.

The authors report 0.06 versus 0.47 g CO₂ m⁻² h⁻¹ on 24 June 1998 (p &lt; 0.05) and means of 0.13 versus 0.49 across eight sampled dates. The comparison combines site preparation and forest cover.

## Findings

### F1: The record has no measured field response at a C-horizon surface

minor / open / confirmed; issue key: boreal-c-horizon-field.

The existing study describes siderophore recovery in isolate cultures. Hyytiälä offers a chamber measurement at the surface of the exposed mineral horizon.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Hyytiälä exposed C-horizon versus uncut forest surface comparison.

- Preserve the existing isolate graph and history.
- Identify the exposed surface, adjacent uncut comparator and sampling dates.
- Express the measured rate as CO₂ leaving the soil surface.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/c_horizon_substratum.yaml; Native definition and existing graph | supports | The owner is the boreal C horizon and its earlier evidence concerns isolated cultures. |
| E2 | https://doi.org/10.60910/arqp-rv4t; Site description, Figure 2 and chamber methods | supports | Eight clear-cut blocks included pits excavated down to the C horizon. The intact forest beside the clear-cut supplied control measurements. |
| E3 | https://doi.org/10.60910/arqp-rv4t; Pumpanen et al. (2004), Figure 2, closed-chamber methods, Table 3 for 24 June 1998 and Table 4 for eight measurement dates in 1998–2000. | supports | The C-surface rate was lower than the uncut forest surface rate on the first full-block measurement date and in the average across the eight dates. |

## Limits And Additional Notes

- The control and the clear-cut were adjacent stands, each at one site. The comparison combines forest cover, upper-horizon removal and location.
- Chamber observations integrate the remaining profile and any roots. The eight dates do not form an annual budget.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T215745Z-boreal-c-horizon-field
kind: record
repository: CultureBotAI/HabitatMech
title: Surface carbon dioxide efflux from an exposed boreal C horizon
started_at: '2026-12-15T21:56:29.860251Z'
finished_at: '2026-12-15T21:57:45.514848Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the existing C-horizon isolate graph, the applied source
    review, the study layout and the C-horizon and adjacent forest columns of both
    efflux tables in the original article.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Hyytiälä, chamber measurements at the exposed C horizon in clear-cut soil
  showed lower CO₂ efflux than measurements at the surface of the adjacent uncut stand.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/c_horizon_substratum.yaml
    sha256: 31a3f5d20f7935cfc70858a74a4c9dc4f0fbedc605638251b3376b0acaae7f95
    role: target
  - path: reviews/structured/20261211T024638Z-boreal-c-horizon-applied-isolates/review.yaml
    sha256: 89f0842266891a0a11b170746269578b700f4a64bbabf95419d7852da6980712
    role: context
targets:
- target_id: habitatmech:GOLD.3bbb8de388
  label: boreal forest soil C horizon
  path: data/habitats/terrestrial/c_horizon_substratum.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum.yaml
    role: Authoritative study graph
scope:
  description: Chamber efflux at the exposed C-horizon surface and the adjacent uncut
    forest surface.
  selection: The native record identifies C-horizon soil in a boreal forest. Pumpanen
    and colleagues excavated to that named mineral horizon in a Finnish conifer stand.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3bbb8de388
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/c_horizon_substratum.yaml
  locator: Native definition and existing graph
  summary: The owner is the boreal C horizon and its earlier evidence concerns isolated
    cultures.
  snapshot_sha256: 31a3f5d20f7935cfc70858a74a4c9dc4f0fbedc605638251b3376b0acaae7f95
  accessed_at: '2026-12-15T21:57:45.514848Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.60910/arqp-rv4t
  locator: Site description, Figure 2 and chamber methods
  summary: Eight clear-cut blocks included pits excavated down to the C horizon. The
    intact forest beside the clear-cut supplied control measurements.
  snapshot_sha256: 59cb42a0af916bd1f086c8ce49027a84a03c168f1ac38ef85161075888dc3d57
  accessed_at: '2026-12-15T21:57:45.514848Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.60910/arqp-rv4t
  locator: Pumpanen et al. (2004), Figure 2, closed-chamber methods, Table 3 for 24
    June 1998 and Table 4 for eight measurement dates in 1998–2000.
  summary: The C-surface rate was lower than the uncut forest surface rate on the
    first full-block measurement date and in the average across the eight dates.
  snapshot_sha256: b122abbaebd96776cb72c7f8e8dc687c101708fe02fa6739154c19c08d32d9c7
  accessed_at: '2026-12-15T21:57:45.514848Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/c_horizon_substratum.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/boreal-c-horizon-field/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/boreal-c-horizon-field/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/boreal-c-horizon-field/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: CO₂ leaving an exposed C-horizon surface in a prepared boreal clear-cut
  outcome: supported
  summary: The authors report 0.06 versus 0.47 g CO₂ m⁻² h⁻¹ on 24 June 1998 (p <
    0.05) and means of 0.13 versus 0.49 across eight sampled dates. The comparison
    combines site preparation and forest cover.
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: boreal-c-horizon-field
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The record has no measured field response at a C-horizon surface
  description: The existing study describes siderophore recovery in isolate cultures.
    Hyytiälä offers a chamber measurement at the surface of the exposed mineral horizon.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Hyytiälä exposed C-horizon versus uncut forest surface comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing isolate graph and history.
  - Identify the exposed surface, adjacent uncut comparator and sampling dates.
  - Express the measured rate as CO₂ leaving the soil surface.
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum.yaml
    role: Authoritative study graph
limitations:
- The control and the clear-cut were adjacent stands, each at one site. The comparison
  combines forest cover, upper-horizon removal and location.
- Chamber observations integrate the remaining profile and any roots. The eight dates
  do not form an annual budget.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T024638Z-boreal-c-horizon-applied-isolates
  relationship: The earlier review validated culture assays. Pumpanen et al. measured
    CO₂ efflux in the field.
```
