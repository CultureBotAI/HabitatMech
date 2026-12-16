# Wind-driven sand transport at Tazhong in the central Taklimakan Desert

- Review: 20261216T154124Z-tazhong-desert-sand-field-campaigns
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:39:09.766993Z
- Finished UTC: 2026-12-16T15:41:24.751689Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The critical friction velocity reported for a July 2008 sandstorm was 0.24 m/s. In a separate survey across 16 events in 2009, horizontal sand-and-dust transport was strongest near the surface and diminished with height.

## Scope And Provenance

Wind friction velocity during the July 2008 storm and the vertical distribution of horizontal transport at Tazhong in 2009.

Selection: The observations follow material transported from the sandy desert surface at Tazhong. The record denotes desert sand as a material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005800 | data/habitats/terrestrial/desert_sand.yaml | generated | desert sand |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005800 | The native validation passed. |
| overlay | passed | True | ENVO:00005800 | The native validation passed. |
| strict | passed | True | ENVO:00005800 | The native validation passed. |

## Scientific And Domain Assessments

### Wind-driven movement of sand from the surface of the central Taklimakan Desert

evidence: supported. Targets: ENVO:00005800.

The investigators monitored wind and sand transport in the central Taklimakan Desert during the storm of 19 July 2008. For this event Yang and colleagues report 0.24 m/s as the critical friction velocity. This is a shear-velocity estimate rather than wind speed measured two metres above the surface. During 16 events in 2009, investigators collected moving sand and dust at multiple heights on a two-metre sampler tower. The strength of horizontal transport declined with sampling height across the 0–2 m layer. The authors report a power-law fit to this profile.

## Findings

### F1: A single-storm transport threshold and repeated near-surface flux measurements are available for Tazhong sand

minor / open / confirmed; issue key: tazhong-desert-sand-field-campaigns.

The investigators monitored wind and sand transport in the central Taklimakan Desert during the storm of 19 July 2008. For this event Yang and colleagues report 0.24 m/s as the critical friction velocity. This is a shear-velocity estimate rather than wind speed measured two metres above the surface. During 16 events in 2009, investigators collected moving sand and dust at multiple heights on a two-metre sampler tower. The strength of horizontal transport declined with sampling height across the 0–2 m layer. The authors report a power-law fit to this profile.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Tazhong field graph and preserve the existing desert-sand study.

- Preserve the authors’ classification of the 2009 collected material as sand and dust.
- Attribute the reported wind threshold only to the July 2008 event.
- Describe the 2009 profile as horizontal transport sampled at different heights.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/desert_sand.yaml; Native identity and source attestation | supports | The observations follow material transported from the sandy desert surface at Tazhong. The record denotes desert sand as a material. |
| E2 | https://doi.org/10.1007/s40333-013-0159-x; 2009 campaign, original abstract in Journal of Arid Land. | supports | In sixteen events at Tazhong during 2009, horizontal sand-and-dust transport decreased with collection height in the two metres above the surface. |
| E3 | https://doi.org/10.3724/SP.J.1227.2011.00199; July 2008 event, field setting. | supports | The investigators monitored wind and sand transport in the central Taklimakan Desert during the storm of 19 July 2008. |
| E4 | https://doi.org/10.3724/SP.J.1227.2011.00199; Results, critical friction velocity. | supports | For this event Yang and colleagues report 0.24 m/s as the critical friction velocity. This is a shear-velocity estimate rather than wind speed measured two metres above the surface. |
| E5 | https://doi.org/10.1007/s40333-013-0159-x; 2009 study design, sampler tower and event count. | supports | During 16 events in 2009, investigators collected moving sand and dust at multiple heights on a two-metre sampler tower. |
| E6 | https://doi.org/10.1007/s40333-013-0159-x; 2009 campaign, vertical distribution of horizontal flux. | supports | The strength of horizontal transport declined with sampling height across the 0–2 m layer. The authors report a power-law fit to this profile. |

## Limits And Additional Notes

- The threshold was estimated for one storm. The 2009 collectors measured a mixture of sand and dust in transport above the desert surface.
- The studies constrain transport at Tazhong. They do not establish a common threshold for all desert sands.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T154124Z-tazhong-desert-sand-field-campaigns
kind: record
repository: CultureBotAI/HabitatMech
title: Wind-driven sand transport at Tazhong in the central Taklimakan Desert
started_at: '2026-12-16T15:39:09.766993Z'
finished_at: '2026-12-16T15:41:24.751689Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read both Tazhong study abstracts in the journals’ archives.
    Checked the date and threshold of the single storm separately from the height
    profile sampled during the following year.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The critical friction velocity reported for a July 2008 sandstorm was 0.24
  m/s. In a separate survey across 16 events in 2009, horizontal sand-and-dust transport
  was strongest near the surface and diminished with height.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/desert_sand.yaml
    sha256: ce0ad0e97a1c82ee6ccde59b90317985277f19dcb544edb9782c83588e990f94
    role: target
  - path: reviews/structured/20261210T211921Z-desert-sand-identity-and-nitrogen-audit/review.yaml
    sha256: 3406fb3c73665b7fcacbddf2d6a0b264ea354b7d3566a86522ac0684b8078c33
    role: context
targets:
- target_id: ENVO:00005800
  label: desert sand
  path: data/habitats/terrestrial/desert_sand.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Authoritative study graph
scope:
  description: Wind friction velocity during the July 2008 storm and the vertical
    distribution of horizontal transport at Tazhong in 2009.
  selection: The observations follow material transported from the sandy desert surface
    at Tazhong. The record denotes desert sand as a material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005800
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/desert_sand.yaml
  locator: Native identity and source attestation
  summary: The observations follow material transported from the sandy desert surface
    at Tazhong. The record denotes desert sand as a material.
  snapshot_sha256: ce0ad0e97a1c82ee6ccde59b90317985277f19dcb544edb9782c83588e990f94
  accessed_at: '2026-12-16T15:41:24.751689Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s40333-013-0159-x
  locator: 2009 campaign, original abstract in Journal of Arid Land.
  summary: In sixteen events at Tazhong during 2009, horizontal sand-and-dust transport
    decreased with collection height in the two metres above the surface.
  snapshot_sha256: 556b7ad9ab96032fe019ad93c686dd6c7bb1bc3960db4313e977088a166966c9
  accessed_at: '2026-12-16T15:41:24.751689Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3724/SP.J.1227.2011.00199
  locator: July 2008 event, field setting.
  summary: The investigators monitored wind and sand transport in the central Taklimakan
    Desert during the storm of 19 July 2008.
  snapshot_sha256: 8b2f1b910c441758dcfd370d4b5d9676f77937cbe7e663c3c2764b603326ab46
  accessed_at: '2026-12-16T15:41:24.751689Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3724/SP.J.1227.2011.00199
  locator: Results, critical friction velocity.
  summary: For this event Yang and colleagues report 0.24 m/s as the critical friction
    velocity. This is a shear-velocity estimate rather than wind speed measured two
    metres above the surface.
  snapshot_sha256: 8b2f1b910c441758dcfd370d4b5d9676f77937cbe7e663c3c2764b603326ab46
  accessed_at: '2026-12-16T15:41:24.751689Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s40333-013-0159-x
  locator: 2009 study design, sampler tower and event count.
  summary: During 16 events in 2009, investigators collected moving sand and dust
    at multiple heights on a two-metre sampler tower.
  snapshot_sha256: 556b7ad9ab96032fe019ad93c686dd6c7bb1bc3960db4313e977088a166966c9
  accessed_at: '2026-12-16T15:41:24.751689Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s40333-013-0159-x
  locator: 2009 campaign, vertical distribution of horizontal flux.
  summary: The strength of horizontal transport declined with sampling height across
    the 0–2 m layer. The authors report a power-law fit to this profile.
  snapshot_sha256: 556b7ad9ab96032fe019ad93c686dd6c7bb1bc3960db4313e977088a166966c9
  accessed_at: '2026-12-16T15:41:24.751689Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/desert_sand.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005800
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/tazhong-desert-sand-field-campaigns/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005800
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/tazhong-desert-sand-field-campaigns/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/tazhong-desert-sand-field-campaigns/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005800
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Wind-driven movement of sand from the surface of the central Taklimakan Desert
  outcome: supported
  summary: The investigators monitored wind and sand transport in the central Taklimakan
    Desert during the storm of 19 July 2008. For this event Yang and colleagues report
    0.24 m/s as the critical friction velocity. This is a shear-velocity estimate
    rather than wind speed measured two metres above the surface. During 16 events
    in 2009, investigators collected moving sand and dust at multiple heights on a
    two-metre sampler tower. The strength of horizontal transport declined with sampling
    height across the 0–2 m layer. The authors report a power-law fit to this profile.
  target_ids:
  - ENVO:00005800
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: tazhong-desert-sand-field-campaigns
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A single-storm transport threshold and repeated near-surface flux measurements
    are available for Tazhong sand
  description: The investigators monitored wind and sand transport in the central
    Taklimakan Desert during the storm of 19 July 2008. For this event Yang and colleagues
    report 0.24 m/s as the critical friction velocity. This is a shear-velocity estimate
    rather than wind speed measured two metres above the surface. During 16 events
    in 2009, investigators collected moving sand and dust at multiple heights on a
    two-metre sampler tower. The strength of horizontal transport declined with sampling
    height across the 0–2 m layer. The authors report a power-law fit to this profile.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - ENVO:00005800
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Tazhong field graph and preserve the existing desert-sand
    study.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the authors’ classification of the 2009 collected material as sand and
    dust.
  - Attribute the reported wind threshold only to the July 2008 event.
  - Describe the 2009 profile as horizontal transport sampled at different heights.
  target_ids:
  - ENVO:00005800
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Authoritative study graph
limitations:
- The threshold was estimated for one storm. The 2009 collectors measured a mixture
  of sand and dust in transport above the desert surface.
- The studies constrain transport at Tazhong. They do not establish a common threshold
  for all desert sands.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T211921Z-desert-sand-identity-and-nitrogen-audit
  relationship: The previous review documents the sand identity and a soil-gas experiment.
    These field studies directly concern movement of the sand.
```
