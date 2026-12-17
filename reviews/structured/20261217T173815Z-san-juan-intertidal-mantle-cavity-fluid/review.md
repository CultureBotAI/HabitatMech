# Mussel mantle cavity fluid chemistry during tidal exposure on San Juan Island

- Review: 20261217T173815Z-san-juan-intertidal-mantle-cavity-fluid
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T17:36:36.351866Z
- Finished UTC: 2026-12-17T17:38:15.962962Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Mantle fluid at Cattle Point had higher chloride and osmolarity relative to seawater than fluid at Eagle Point. In a separate comparison, the fluid oxygen partial pressure declined during emersion and recovered on reimmersion.

## Scope And Provenance

Mantle cavity fluid chemistry in San Juan Island mussels and a separate controlled exposure.

Selection: The exact GOLD path 7841 names mollusc mantle fluid. Its frozen inventory records zero organisms, BioSamples and studies. The complete later export also has zero organisms and BioSamples on this path. The maintained definition identifies fluid in the mantle cavity. Bayne et al. sampled that fluid in mussels from San Juan Island, Washington. Their animals provide an independent study example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6cb602e8f8 | data/habitats/host_associated/mantle_fluid.yaml | generated | mollusc mantle cavity fluid |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6cb602e8f8 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6cb602e8f8 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6cb602e8f8 | The native validation passed. |

## Scientific And Domain Assessments

### Mussel mantle cavity fluid chemistry during tidal exposure on San Juan Island

evidence: supported. Targets: habitatmech:GOLD.6cb602e8f8.

Table 5 compares fluid from Mytilus californianus on four shore surfaces. At Cattle Point the investigators sampled 25 mussels on a sunny horizontal rock face after 4–7 hours of estimated air exposure. At Eagle Point they sampled 12 on a foggy vertical rock face after 3–7 hours. Fluid chloride averaged 117.7 ± 0.9% of seawater chloride on the Cattle Point surface and 100.4 ± 0.7% on the Eagle Point surface (Table 5, mean ± SD; 25 and 12 mussels). Fluid osmolarity averaged 110.0 ± 0.5% of seawater osmolarity on the Cattle Point surface and 98.1 ± 0.5% on the Eagle Point surface (Table 5, mean ± SD; 25 and 12 mussels). Figure 6 describes a separate laboratory comparison. The investigators measured mantle fluid oxygen repeatedly in four intact mussels during immersion, six hours of air exposure and reimmersion. Initially the mantle fluid oxygen partial pressure was 3–6 mm Hg below the surrounding water at 135 mm Hg. It reached about 40 mm Hg within 60 minutes of air exposure and recovered to near the original level within two minutes of reimmersion (Figure 6 and Results).

## Findings

### F1: Mussel mantle cavity fluid chemistry during tidal exposure on San Juan Island

minor / open / confirmed; issue key: san-juan-intertidal-mantle-cavity-fluid.

Table 5 compares fluid from Mytilus californianus on four shore surfaces. At Cattle Point the investigators sampled 25 mussels on a sunny horizontal rock face after 4–7 hours of estimated air exposure. At Eagle Point they sampled 12 on a foggy vertical rock face after 3–7 hours. Fluid chloride averaged 117.7 ± 0.9% of seawater chloride on the Cattle Point surface and 100.4 ± 0.7% on the Eagle Point surface (Table 5, mean ± SD; 25 and 12 mussels). Fluid osmolarity averaged 110.0 ± 0.5% of seawater osmolarity on the Cattle Point surface and 98.1 ± 0.5% on the Eagle Point surface (Table 5, mean ± SD; 25 and 12 mussels). Figure 6 describes a separate laboratory comparison. The investigators measured mantle fluid oxygen repeatedly in four intact mussels during immersion, six hours of air exposure and reimmersion. Initially the mantle fluid oxygen partial pressure was 3–6 mm Hg below the surrounding water at 135 mm Hg. It reached about 40 mm Hg within 60 minutes of air exposure and recovered to near the original level within two minutes of reimmersion (Figure 6 and Results).

## Recommended Actions And Acceptance Checks

### ACT1

Add the shore comparison and separate oxygen response in the mantle cavity fluid of intact mussels.

- Verify the measured material and preserve the source counts.
- Check exposure times, individuals, units and uncertainty in the field and separate controlled comparison.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/mantle_fluid.yaml; Native identity and source attestation | supports | The exact GOLD path 7841 names mollusc mantle fluid. Its frozen inventory records zero organisms, BioSamples and studies. The complete later export also has zero organisms and BioSamples on this path. The maintained definition identifies fluid in the mantle cavity. Bayne et al. sampled that fluid in mussels from San Juan Island, Washington. Their animals provide an independent study example. |
| E2 | https://doi.org/10.1007/BF00344794; Table 5, field sampling at Cattle Point and Eagle Point | supports | Table 5 compares fluid from Mytilus californianus on four shore surfaces. At Cattle Point the investigators sampled 25 mussels on a sunny horizontal rock face after 4–7 hours of estimated air exposure. At Eagle Point they sampled 12 on a foggy vertical rock face after 3–7 hours. |
| E3 | https://doi.org/10.1007/BF00344794; Table 5, habitats 3 and 4, fluid chloride | supports | Fluid chloride averaged 117.7 ± 0.9% of seawater chloride on the Cattle Point surface and 100.4 ± 0.7% on the Eagle Point surface (Table 5, mean ± SD; 25 and 12 mussels). |
| E4 | https://doi.org/10.1007/BF00344794; Table 5, habitats 3 and 4, fluid osmolarity | supports | Fluid osmolarity averaged 110.0 ± 0.5% of seawater osmolarity on the Cattle Point surface and 98.1 ± 0.5% on the Eagle Point surface (Table 5, mean ± SD; 25 and 12 mussels). |
| E5 | https://doi.org/10.1007/BF00344794; Exposure experiment 1, four intact mussels | supports | Figure 6 describes a separate laboratory comparison. The investigators measured mantle fluid oxygen repeatedly in four intact mussels during immersion, six hours of air exposure and reimmersion. |
| E6 | https://doi.org/10.1007/BF00344794; Figure 6a–b and Results, fluid oxygen during emersion and reimmersion | supports | Initially the mantle fluid oxygen partial pressure was 3–6 mm Hg below the surrounding water at 135 mm Hg. It reached about 40 mm Hg within 60 minutes of air exposure and recovered to near the original level within two minutes of reimmersion (Figure 6 and Results). |

## Limits And Additional Notes

- The two field groups were observed at distinct rock faces. Weather, surface orientation, temperature and exposure duration covaried. The reported dispersions are among animals in each setting.
- Chloride and osmolarity each use the corresponding seawater value as their denominator. The independent controlled exposure measured oxygen partial pressure. The study reports no microbial response.
- No counted GOLD organism or BioSample has been attributed to the specimens examined in this separate study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T173815Z-san-juan-intertidal-mantle-cavity-fluid
kind: record
repository: CultureBotAI/HabitatMech
title: Mussel mantle cavity fluid chemistry during tidal exposure on San Juan Island
started_at: '2026-12-17T17:36:36.351866Z'
finished_at: '2026-12-17T17:38:15.962962Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original field table, shore exposures,
    sample units and the individual experimental comparison.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Mantle fluid at Cattle Point had higher chloride and osmolarity relative
  to seawater than fluid at Eagle Point. In a separate comparison, the fluid oxygen
  partial pressure declined during emersion and recovered on reimmersion.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/host_associated/mantle_fluid.yaml
    sha256: 4acb4f3ff76bbc89e4cdf79605e1f7005cabafc345d9c2791f3662a8031f5949
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.6cb602e8f8
  label: mollusc mantle cavity fluid
  path: data/habitats/host_associated/mantle_fluid.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mantle_fluid.yaml
    role: Authoritative study graph
scope:
  description: Mantle cavity fluid chemistry in San Juan Island mussels and a separate
    controlled exposure.
  selection: The exact GOLD path 7841 names mollusc mantle fluid. Its frozen inventory
    records zero organisms, BioSamples and studies. The complete later export also
    has zero organisms and BioSamples on this path. The maintained definition identifies
    fluid in the mantle cavity. Bayne et al. sampled that fluid in mussels from San
    Juan Island, Washington. Their animals provide an independent study example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6cb602e8f8
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/mantle_fluid.yaml
  locator: Native identity and source attestation
  summary: The exact GOLD path 7841 names mollusc mantle fluid. Its frozen inventory
    records zero organisms, BioSamples and studies. The complete later export also
    has zero organisms and BioSamples on this path. The maintained definition identifies
    fluid in the mantle cavity. Bayne et al. sampled that fluid in mussels from San
    Juan Island, Washington. Their animals provide an independent study example.
  snapshot_sha256: 4acb4f3ff76bbc89e4cdf79605e1f7005cabafc345d9c2791f3662a8031f5949
  accessed_at: '2026-12-17T17:38:15.962962Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/BF00344794
  locator: Table 5, field sampling at Cattle Point and Eagle Point
  summary: Table 5 compares fluid from Mytilus californianus on four shore surfaces.
    At Cattle Point the investigators sampled 25 mussels on a sunny horizontal rock
    face after 4–7 hours of estimated air exposure. At Eagle Point they sampled 12
    on a foggy vertical rock face after 3–7 hours.
  snapshot_sha256: e3f7c681088a98d9d66d00ddabacacc18643e53a08caff5fb6828c4da005db59
  accessed_at: '2026-12-17T17:38:15.962962Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/BF00344794
  locator: Table 5, habitats 3 and 4, fluid chloride
  summary: Fluid chloride averaged 117.7 ± 0.9% of seawater chloride on the Cattle
    Point surface and 100.4 ± 0.7% on the Eagle Point surface (Table 5, mean ± SD;
    25 and 12 mussels).
  snapshot_sha256: e3f7c681088a98d9d66d00ddabacacc18643e53a08caff5fb6828c4da005db59
  accessed_at: '2026-12-17T17:38:15.962962Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/BF00344794
  locator: Table 5, habitats 3 and 4, fluid osmolarity
  summary: Fluid osmolarity averaged 110.0 ± 0.5% of seawater osmolarity on the Cattle
    Point surface and 98.1 ± 0.5% on the Eagle Point surface (Table 5, mean ± SD;
    25 and 12 mussels).
  snapshot_sha256: e3f7c681088a98d9d66d00ddabacacc18643e53a08caff5fb6828c4da005db59
  accessed_at: '2026-12-17T17:38:15.962962Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/BF00344794
  locator: Exposure experiment 1, four intact mussels
  summary: Figure 6 describes a separate laboratory comparison. The investigators
    measured mantle fluid oxygen repeatedly in four intact mussels during immersion,
    six hours of air exposure and reimmersion.
  snapshot_sha256: e3f7c681088a98d9d66d00ddabacacc18643e53a08caff5fb6828c4da005db59
  accessed_at: '2026-12-17T17:38:15.962962Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/BF00344794
  locator: Figure 6a–b and Results, fluid oxygen during emersion and reimmersion
  summary: Initially the mantle fluid oxygen partial pressure was 3–6 mm Hg below
    the surrounding water at 135 mm Hg. It reached about 40 mm Hg within 60 minutes
    of air exposure and recovered to near the original level within two minutes of
    reimmersion (Figure 6 and Results).
  snapshot_sha256: e3f7c681088a98d9d66d00ddabacacc18643e53a08caff5fb6828c4da005db59
  accessed_at: '2026-12-17T17:38:15.962962Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/mantle_fluid.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6cb602e8f8
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-juan-intertidal-mantle-cavity-fluid/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6cb602e8f8
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-juan-intertidal-mantle-cavity-fluid/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-juan-intertidal-mantle-cavity-fluid/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6cb602e8f8
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Mussel mantle cavity fluid chemistry during tidal exposure on San Juan Island
  outcome: supported
  summary: Table 5 compares fluid from Mytilus californianus on four shore surfaces.
    At Cattle Point the investigators sampled 25 mussels on a sunny horizontal rock
    face after 4–7 hours of estimated air exposure. At Eagle Point they sampled 12
    on a foggy vertical rock face after 3–7 hours. Fluid chloride averaged 117.7 ±
    0.9% of seawater chloride on the Cattle Point surface and 100.4 ± 0.7% on the
    Eagle Point surface (Table 5, mean ± SD; 25 and 12 mussels). Fluid osmolarity
    averaged 110.0 ± 0.5% of seawater osmolarity on the Cattle Point surface and 98.1
    ± 0.5% on the Eagle Point surface (Table 5, mean ± SD; 25 and 12 mussels). Figure
    6 describes a separate laboratory comparison. The investigators measured mantle
    fluid oxygen repeatedly in four intact mussels during immersion, six hours of
    air exposure and reimmersion. Initially the mantle fluid oxygen partial pressure
    was 3–6 mm Hg below the surrounding water at 135 mm Hg. It reached about 40 mm
    Hg within 60 minutes of air exposure and recovered to near the original level
    within two minutes of reimmersion (Figure 6 and Results).
  target_ids:
  - habitatmech:GOLD.6cb602e8f8
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: san-juan-intertidal-mantle-cavity-fluid
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Mussel mantle cavity fluid chemistry during tidal exposure on San Juan Island
  description: Table 5 compares fluid from Mytilus californianus on four shore surfaces.
    At Cattle Point the investigators sampled 25 mussels on a sunny horizontal rock
    face after 4–7 hours of estimated air exposure. At Eagle Point they sampled 12
    on a foggy vertical rock face after 3–7 hours. Fluid chloride averaged 117.7 ±
    0.9% of seawater chloride on the Cattle Point surface and 100.4 ± 0.7% on the
    Eagle Point surface (Table 5, mean ± SD; 25 and 12 mussels). Fluid osmolarity
    averaged 110.0 ± 0.5% of seawater osmolarity on the Cattle Point surface and 98.1
    ± 0.5% on the Eagle Point surface (Table 5, mean ± SD; 25 and 12 mussels). Figure
    6 describes a separate laboratory comparison. The investigators measured mantle
    fluid oxygen repeatedly in four intact mussels during immersion, six hours of
    air exposure and reimmersion. Initially the mantle fluid oxygen partial pressure
    was 3–6 mm Hg below the surrounding water at 135 mm Hg. It reached about 40 mm
    Hg within 60 minutes of air exposure and recovered to near the original level
    within two minutes of reimmersion (Figure 6 and Results).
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
  - habitatmech:GOLD.6cb602e8f8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mantle_fluid.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the shore comparison and separate oxygen response in the mantle
    cavity fluid of intact mussels.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measured material and preserve the source counts.
  - Check exposure times, individuals, units and uncertainty in the field and separate
    controlled comparison.
  target_ids:
  - habitatmech:GOLD.6cb602e8f8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mantle_fluid.yaml
    role: Authoritative study graph
limitations:
- The two field groups were observed at distinct rock faces. Weather, surface orientation,
  temperature and exposure duration covaried. The reported dispersions are among animals
  in each setting.
- Chloride and osmolarity each use the corresponding seawater value as their denominator.
  The independent controlled exposure measured oxygen partial pressure. The study
  reports no microbial response.
- No counted GOLD organism or BioSample has been attributed to the specimens examined
  in this separate study.
related_reviews: []
```
