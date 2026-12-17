# Surface sealing under simulated rainfall in Butterwick silty clay loam

- Review: 20261217T133526Z-butterwick-surface-soil-rainfall-and-sealing
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:33:48.183744Z
- Finished UTC: 2026-12-17T13:35:26.860300Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Longer rainfall produced a thicker surface seal in repacked Butterwick soil. The uppermost layer lost pore volume relative to the deeper reference, and slow-penetrating drops became more frequent on the wet surface.

## Scope And Provenance

Laboratory observations of the exposed Butterwick soil surface in a three-soil experiment.

Selection: Repacked soil from the upper 30 cm provided the surface on which the researchers measured pore volume, seal thickness and water-drop penetration.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7eb0dfcd6b1438a571cd8dcf2757fd5c50e27d03.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:02000059 | data/habitats/terrestrial/surface_soil.yaml | generated | surface soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:02000059 | The native validation passed. |
| overlay | passed | True | ENVO:02000059 | The native validation passed. |
| strict | passed | True | ENVO:02000059 | The native validation passed. |

## Scientific And Domain Assessments

### Rainfall duration and the physical properties of the soil surface

evidence: supported. Targets: ENVO:02000059.

Armenise and colleagues sampled the top 30 cm of a horticultural field at Butterwick, Lincolnshire. They sieved the composite silty clay loam and repacked it. Each rainfall duration had three replicate cores per measurement method. Rainfall lasted 2, 5, 9 or 14 minutes at 60 mm per hour. The treatments therefore differed in total water and impact energy. Seal thickness from the CT profiles rose from 1.08 to 1.80, 2.28 and 5.40 mm over the four durations. The authors derived one thickness per duration from the depth where the pore volume returned to the deeper reference range. Pore volume in the uppermost layer was 40%, 73%, 87% and 87% lower than the reference at the four successive durations. Reference porosity was measured 36.3 mm below the surface. On wet Butterwick soil surfaces, 0%, 22%, 44% and 67% of drops took 15–20 seconds to penetrate after 2, 5, 9 and 14 minutes of rain. The percentages describe tested drops on three replicate cores per duration.

## Findings

### F1: Laboratory rainfall altered the structure and wettability of the Butterwick soil surface

minor / open / confirmed; issue key: butterwick-surface-soil-rainfall-and-sealing.

Armenise and colleagues sampled the top 30 cm of a horticultural field at Butterwick, Lincolnshire. They sieved the composite silty clay loam and repacked it. Each rainfall duration had three replicate cores per measurement method. Rainfall lasted 2, 5, 9 or 14 minutes at 60 mm per hour. The treatments therefore differed in total water and impact energy. Seal thickness from the CT profiles rose from 1.08 to 1.80, 2.28 and 5.40 mm over the four durations. The authors derived one thickness per duration from the depth where the pore volume returned to the deeper reference range. Pore volume in the uppermost layer was 40%, 73%, 87% and 87% lower than the reference at the four successive durations. Reference porosity was measured 36.3 mm below the surface. On wet Butterwick soil surfaces, 0%, 22%, 44% and 67% of drops took 15–20 seconds to penetrate after 2, 5, 9 and 14 minutes of rain. The percentages describe tested drops on three replicate cores per duration.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured response of the Butterwick soil surface to rainfall duration.

- Check the field source, soil preparation, duration and replication against the methods.
- Check each structural measurement and the denominator of the wet-surface drop frequencies against its figure.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/surface_soil.yaml; Native identity and source attestation | supports | Repacked soil from the upper 30 cm provided the surface on which the researchers measured pore volume, seal thickness and water-drop penetration. |
| E2 | https://doi.org/10.1016/j.jhydrol.2017.10.073; Sections 2.1–2.2 and Table 1 | supports | Armenise and colleagues sampled the top 30 cm of a horticultural field at Butterwick, Lincolnshire. They sieved the composite silty clay loam and repacked it. Each rainfall duration had three replicate cores per measurement method. |
| E3 | https://doi.org/10.1016/j.jhydrol.2017.10.073; Section 2.2, rainfall treatments | supports | Rainfall lasted 2, 5, 9 or 14 minutes at 60 mm per hour. The treatments therefore differed in total water and impact energy. |
| E4 | https://doi.org/10.1016/j.jhydrol.2017.10.073; Sections 2.7 and 3.1, Figures 1 and 2 | supports | Seal thickness from the CT profiles rose from 1.08 to 1.80, 2.28 and 5.40 mm over the four durations. The authors derived one thickness per duration from the depth where the pore volume returned to the deeper reference range. |
| E5 | https://doi.org/10.1016/j.jhydrol.2017.10.073; Section 3.2 and Figure 1a | supports | Pore volume in the uppermost layer was 40%, 73%, 87% and 87% lower than the reference at the four successive durations. Reference porosity was measured 36.3 mm below the surface. |
| E6 | https://doi.org/10.1016/j.jhydrol.2017.10.073; Sections 2.4 and 3.3, Figure 5 | supports | On wet Butterwick soil surfaces, 0%, 22%, 44% and 67% of drops took 15–20 seconds to penetrate after 2, 5, 9 and 14 minutes of rain. The percentages describe tested drops on three replicate cores per duration. |

## Limits And Additional Notes

- Each soil came from one field composite. The three replicate cores per assay characterize the repacked material.
- Duration varied with total water and impact energy. Drop counts are subsamples.
- For Butterwick soil the fitted unsaturated hydraulic conductivity trend had P = 0.10. The selected endpoints are CT structure and wet-surface penetration time.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T133526Z-butterwick-surface-soil-rainfall-and-sealing
kind: record
repository: CultureBotAI/HabitatMech
title: Surface sealing under simulated rainfall in Butterwick silty clay loam
started_at: '2026-12-17T13:33:48.183744Z'
finished_at: '2026-12-17T13:35:26.860300Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the site, repacked surface and measured endpoints against
    the original methods and figures.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Longer rainfall produced a thicker surface seal in repacked Butterwick soil.
  The uppermost layer lost pore volume relative to the deeper reference, and slow-penetrating
  drops became more frequent on the wet surface.
source:
  git_revision: 7eb0dfcd6b1438a571cd8dcf2757fd5c50e27d03
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/surface_soil.yaml
    sha256: e7025407b9438dd2e0ca0bcf24621e641f5bac8a56bcc0009a7a52760b712850
    role: target
  - path: reviews/structured/20261216T002907Z-santa-teresa-surface-soil-residues/review.yaml
    sha256: b1c598d2a6d481687cc379effdd7a0311c82ecc22d8ef01c6e35c144c77d1e7b
    role: context
targets:
- target_id: ENVO:02000059
  label: surface soil
  path: data/habitats/terrestrial/surface_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_soil.yaml
    role: Authoritative study graph
scope:
  description: Laboratory observations of the exposed Butterwick soil surface in a
    three-soil experiment.
  selection: Repacked soil from the upper 30 cm provided the surface on which the
    researchers measured pore volume, seal thickness and water-drop penetration.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:02000059
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/surface_soil.yaml
  locator: Native identity and source attestation
  summary: Repacked soil from the upper 30 cm provided the surface on which the researchers
    measured pore volume, seal thickness and water-drop penetration.
  snapshot_sha256: e7025407b9438dd2e0ca0bcf24621e641f5bac8a56bcc0009a7a52760b712850
  accessed_at: '2026-12-17T13:35:26.860300Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.jhydrol.2017.10.073
  locator: Sections 2.1–2.2 and Table 1
  summary: Armenise and colleagues sampled the top 30 cm of a horticultural field
    at Butterwick, Lincolnshire. They sieved the composite silty clay loam and repacked
    it. Each rainfall duration had three replicate cores per measurement method.
  snapshot_sha256: 33a1708cbe686d97c20b8d1321d7ebf267048dd14eb01795a90f26c57551004a
  accessed_at: '2026-12-17T13:35:26.860300Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.jhydrol.2017.10.073
  locator: Section 2.2, rainfall treatments
  summary: Rainfall lasted 2, 5, 9 or 14 minutes at 60 mm per hour. The treatments
    therefore differed in total water and impact energy.
  snapshot_sha256: 33a1708cbe686d97c20b8d1321d7ebf267048dd14eb01795a90f26c57551004a
  accessed_at: '2026-12-17T13:35:26.860300Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.jhydrol.2017.10.073
  locator: Sections 2.7 and 3.1, Figures 1 and 2
  summary: Seal thickness from the CT profiles rose from 1.08 to 1.80, 2.28 and 5.40
    mm over the four durations. The authors derived one thickness per duration from
    the depth where the pore volume returned to the deeper reference range.
  snapshot_sha256: 33a1708cbe686d97c20b8d1321d7ebf267048dd14eb01795a90f26c57551004a
  accessed_at: '2026-12-17T13:35:26.860300Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.jhydrol.2017.10.073
  locator: Section 3.2 and Figure 1a
  summary: Pore volume in the uppermost layer was 40%, 73%, 87% and 87% lower than
    the reference at the four successive durations. Reference porosity was measured
    36.3 mm below the surface.
  snapshot_sha256: 33a1708cbe686d97c20b8d1321d7ebf267048dd14eb01795a90f26c57551004a
  accessed_at: '2026-12-17T13:35:26.860300Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.jhydrol.2017.10.073
  locator: Sections 2.4 and 3.3, Figure 5
  summary: On wet Butterwick soil surfaces, 0%, 22%, 44% and 67% of drops took 15–20
    seconds to penetrate after 2, 5, 9 and 14 minutes of rain. The percentages describe
    tested drops on three replicate cores per duration.
  snapshot_sha256: 33a1708cbe686d97c20b8d1321d7ebf267048dd14eb01795a90f26c57551004a
  accessed_at: '2026-12-17T13:35:26.860300Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/surface_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000059
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/butterwick-surface-soil-rainfall-and-sealing/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000059
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/butterwick-surface-soil-rainfall-and-sealing/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/butterwick-surface-soil-rainfall-and-sealing/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000059
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rainfall duration and the physical properties of the soil surface
  outcome: supported
  summary: Armenise and colleagues sampled the top 30 cm of a horticultural field
    at Butterwick, Lincolnshire. They sieved the composite silty clay loam and repacked
    it. Each rainfall duration had three replicate cores per measurement method. Rainfall
    lasted 2, 5, 9 or 14 minutes at 60 mm per hour. The treatments therefore differed
    in total water and impact energy. Seal thickness from the CT profiles rose from
    1.08 to 1.80, 2.28 and 5.40 mm over the four durations. The authors derived one
    thickness per duration from the depth where the pore volume returned to the deeper
    reference range. Pore volume in the uppermost layer was 40%, 73%, 87% and 87%
    lower than the reference at the four successive durations. Reference porosity
    was measured 36.3 mm below the surface. On wet Butterwick soil surfaces, 0%, 22%,
    44% and 67% of drops took 15–20 seconds to penetrate after 2, 5, 9 and 14 minutes
    of rain. The percentages describe tested drops on three replicate cores per duration.
  target_ids:
  - ENVO:02000059
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: butterwick-surface-soil-rainfall-and-sealing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Laboratory rainfall altered the structure and wettability of the Butterwick
    soil surface
  description: Armenise and colleagues sampled the top 30 cm of a horticultural field
    at Butterwick, Lincolnshire. They sieved the composite silty clay loam and repacked
    it. Each rainfall duration had three replicate cores per measurement method. Rainfall
    lasted 2, 5, 9 or 14 minutes at 60 mm per hour. The treatments therefore differed
    in total water and impact energy. Seal thickness from the CT profiles rose from
    1.08 to 1.80, 2.28 and 5.40 mm over the four durations. The authors derived one
    thickness per duration from the depth where the pore volume returned to the deeper
    reference range. Pore volume in the uppermost layer was 40%, 73%, 87% and 87%
    lower than the reference at the four successive durations. Reference porosity
    was measured 36.3 mm below the surface. On wet Butterwick soil surfaces, 0%, 22%,
    44% and 67% of drops took 15–20 seconds to penetrate after 2, 5, 9 and 14 minutes
    of rain. The percentages describe tested drops on three replicate cores per duration.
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
  - ENVO:02000059
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured response of the Butterwick soil surface to rainfall
    duration.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the field source, soil preparation, duration and replication against the
    methods.
  - Check each structural measurement and the denominator of the wet-surface drop
    frequencies against its figure.
  target_ids:
  - ENVO:02000059
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_soil.yaml
    role: Authoritative study graph
limitations:
- Each soil came from one field composite. The three replicate cores per assay characterize
  the repacked material.
- Duration varied with total water and impact energy. Drop counts are subsamples.
- For Butterwick soil the fitted unsaturated hydraulic conductivity trend had P =
  0.10. The selected endpoints are CT structure and wet-surface penetration time.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T002907Z-santa-teresa-surface-soil-residues
  relationship: follows_up
```
