# Field humidity, conductivity and experimental wetting of endolithic halite at Yungay

- Review: 20261215T234157Z-yungay-halite-pore-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T23:40:29.059443Z
- Finished UTC: 2026-12-15T23:41:57.744719Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The colonized interior of desert halite had higher mean relative humidity than the exterior air, and the interior conductivity showed long periods of wetness. A laboratory humidity increase expanded brine-associated image contrast.

## Scope And Provenance

Monitored endolithic halite at the Yungay station and the authors' laboratory observations of halite material from this locality.

Selection: The physical sampling compartment is the interior of a colonized rock and fits the ENVO definition directly.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000303 | data/habitats/other/endolithic_environment.yaml | generated | endolithic environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000303 | The native validation passed. |
| overlay | passed | True | ENVO:01000303 | The native validation passed. |
| strict | passed | True | ENVO:01000303 | The native validation passed. |

## Scientific And Domain Assessments

### Evidence for brine in endolithic halite

evidence: supported. Targets: ENVO:01000303.

Table 2 supports the interior humidity and conductivity comparisons. In Figure 9, environmental scanning electron microscopy shows partial salt dissolution during controlled humidification.

## Findings

### F1: The endolithic habitat has directly measured humidity and wetness evidence from desert halite

minor / open / confirmed; issue key: yungay-halite-pore-water.

A new site-specific graph can describe the physical environment measured inside colonized rock with an experimental comparison on the collected material.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Yungay sensor comparisons and controlled halite humidification observations.

- Identify the field measurements as a single station time series and distinguish air from the mineral surface.
- Describe the threshold-derived wet hours and the relative humidity as separate measurements.
- Use the laboratory observations for the direct humidification response.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/endolithic_environment.yaml; ENVO definition, environmental parameters and existing graph | supports | The habitat is an environment within solid rock. |
| E2 | https://doi.org/10.5194/bg-9-2275-2012; Wierzchos et al. (2012), methods, Table 2, sections 3.2 and 3.4.3 and Figure 9 | supports | Paired field monitoring measured humidity and inferred interior wetness, while controlled humidity changes altered the appearance of brine in a halite sample. |

## Limits And Additional Notes

- The time series does not provide multiple independent field sites.
- The conductivity threshold indicates wetness. It does not measure liquid volume or microbial activity.
- Mechanistic explanations for condensation at low humidity are separate from the directly observed sensor and image comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T234157Z-yungay-halite-pore-water
kind: record
repository: CultureBotAI/HabitatMech
title: Field humidity, conductivity and experimental wetting of endolithic halite
  at Yungay
started_at: '2026-12-15T23:40:29.059443Z'
finished_at: '2026-12-15T23:41:57.744719Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original paper, including the sampling zones, monitoring
    interval, distinct wet-hour criteria, humidity manipulations and interpretation
    of electron-microscopy contrast.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The colonized interior of desert halite had higher mean relative humidity
  than the exterior air, and the interior conductivity showed long periods of wetness.
  A laboratory humidity increase expanded brine-associated image contrast.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/other/endolithic_environment.yaml
    sha256: 88fda1fe7e548e30ce936e3c6bb750740bd6cda0b233c58dbadb248562c52f7a
    role: target
targets:
- target_id: ENVO:01000303
  label: endolithic environment
  path: data/habitats/other/endolithic_environment.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endolithic_environment.yaml
    role: Authoritative study graph
scope:
  description: Monitored endolithic halite at the Yungay station and the authors'
    laboratory observations of halite material from this locality.
  selection: The physical sampling compartment is the interior of a colonized rock
    and fits the ENVO definition directly.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000303
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/endolithic_environment.yaml
  locator: ENVO definition, environmental parameters and existing graph
  summary: The habitat is an environment within solid rock.
  snapshot_sha256: 88fda1fe7e548e30ce936e3c6bb750740bd6cda0b233c58dbadb248562c52f7a
  accessed_at: '2026-12-15T23:41:57.744719Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/bg-9-2275-2012
  locator: Wierzchos et al. (2012), methods, Table 2, sections 3.2 and 3.4.3 and Figure
    9
  summary: Paired field monitoring measured humidity and inferred interior wetness,
    while controlled humidity changes altered the appearance of brine in a halite
    sample.
  snapshot_sha256: 903c52cbac9d5b8cac35d51576612be7e4b14e7f01f25b427eac889c3dcf6d30
  accessed_at: '2026-12-15T23:41:57.744719Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/other/endolithic_environment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000303
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/yungay-halite-pore-water/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000303
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/yungay-halite-pore-water/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/yungay-halite-pore-water/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000303
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Evidence for brine in endolithic halite
  outcome: supported
  summary: Table 2 supports the interior humidity and conductivity comparisons. In
    Figure 9, environmental scanning electron microscopy shows partial salt dissolution
    during controlled humidification.
  target_ids:
  - ENVO:01000303
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: yungay-halite-pore-water
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The endolithic habitat has directly measured humidity and wetness evidence
    from desert halite
  description: A new site-specific graph can describe the physical environment measured
    inside colonized rock with an experimental comparison on the collected material.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:01000303
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endolithic_environment.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Yungay sensor comparisons and controlled halite humidification
    observations.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the field measurements as a single station time series and distinguish
    air from the mineral surface.
  - Describe the threshold-derived wet hours and the relative humidity as separate
    measurements.
  - Use the laboratory observations for the direct humidification response.
  target_ids:
  - ENVO:01000303
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endolithic_environment.yaml
    role: Authoritative study graph
limitations:
- The time series does not provide multiple independent field sites.
- The conductivity threshold indicates wetness. It does not measure liquid volume
  or microbial activity.
- Mechanistic explanations for condensation at low humidity are separate from the
  directly observed sensor and image comparisons.
related_reviews: []
```
