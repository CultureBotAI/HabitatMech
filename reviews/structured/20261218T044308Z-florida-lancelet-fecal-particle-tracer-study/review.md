# Pollen and tracer particles recovered in Florida lancelet fecal casts

- Review: 20261218T044308Z-florida-lancelet-fecal-particle-tracer-study
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:40:50.846435Z
- Finished UTC: 2026-12-18T04:43:08.754749Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Corn and pecan pollen and all five coated microsphere sizes appeared in casts. The smallest recovered coated tracer was estimated at 0.062 µm. Native ferritin was undetected by the visual assay.

## Scope And Provenance

Fecal-cast observations from Branchiostoma floridae collected in Old Tampa Bay and exposed to suspended particles in the laboratory.

Selection: GOLD node 4963 names cephalochordate fecal material, with zero organism, study and BioSample assertions. The November review distinguishes expelled feces from the intestine. These independent laboratory fecal casts directly match that material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.51a8d52cec | data/habitats/host_associated/fecal__0e10427f.yaml | generated | cephalochordate feces |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.51a8d52cec | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.51a8d52cec | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.51a8d52cec | The native validation passed. |

## Scientific And Domain Assessments

### Presence of pollen and coated microspheres in lancelet feces

evidence: supported. Targets: habitatmech:GOLD.51a8d52cec.

The Florida lancelets were collected from Old Tampa Bay. The investigators examined expelled fecal casts after exposure to suspended tracers and scored the presence of tracer in each cast. The casts contained corn pollen (85–90 µm) and pecan pollen (45–52 µm). Many corn grains were also excluded by the oral cirri. Positive observations establish passage of some pollen. Each of the five microsphere sizes appeared in fecal casts. Nominal diameters were 25, 1, 0.45, 0.2 and 0.05 µm. The authors estimated that the coating added 0.012 µm to the diameter, making the smallest recovered tracer about 0.062 µm. The 0.012 µm ferritin treatment yielded gray mucus without the reddish-orange color expected for ferritin. This was a visual detection test.

## Findings

### F1: The Florida lancelet study directly documents particles in expelled fecal casts

minor / open / confirmed; issue key: florida-lancelet-fecal-particle-tracer-study.

The Florida lancelets were collected from Old Tampa Bay. The investigators examined expelled fecal casts after exposure to suspended tracers and scored the presence of tracer in each cast. The casts contained corn pollen (85–90 µm) and pecan pollen (45–52 µm). Many corn grains were also excluded by the oral cirri. Positive observations establish passage of some pollen. Each of the five microsphere sizes appeared in fecal casts. Nominal diameters were 25, 1, 0.45, 0.2 and 0.05 µm. The authors estimated that the coating added 0.012 µm to the diameter, making the smallest recovered tracer about 0.062 µm. The 0.012 µm ferritin treatment yielded gray mucus without the reddish-orange color expected for ferritin. This was a visual detection test.

## Recommended Actions And Acceptance Checks

### ACT1

Record the positive fecal tracer observations and the separately measured ferritin result.

- Compare the reported tracer sizes with Figure 1, including the coating correction.
- Preserve the distinction between visual detection and a measured capture fraction.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/fecal__0e10427f.yaml; Native identity and source attestation | supports | GOLD node 4963 names cephalochordate fecal material, with zero organism, study and BioSample assertions. The November review distinguishes expelled feces from the intestine. These independent laboratory fecal casts directly match that material. |
| E2 | https://doi.org/10.1017/S0025315499001903; Methods, Tampa Bay collection and fecal-cast examination | supports | The Florida lancelets were collected from Old Tampa Bay. The investigators examined expelled fecal casts after exposure to suspended tracers and scored the presence of tracer in each cast. |
| E3 | https://doi.org/10.1017/S0025315499001903; Figure 1A–C and Results, corn and pecan pollen | supports | The casts contained corn pollen (85–90 µm) and pecan pollen (45–52 µm). Many corn grains were also excluded by the oral cirri. Positive observations establish passage of some pollen. |
| E4 | https://doi.org/10.1017/S0025315499001903; Figure 1D–H, caption and Results, microsphere and coating diameters | supports | Each of the five microsphere sizes appeared in fecal casts. Nominal diameters were 25, 1, 0.45, 0.2 and 0.05 µm. The authors estimated that the coating added 0.012 µm to the diameter, making the smallest recovered tracer about 0.062 µm. |
| E5 | https://doi.org/10.1017/S0025315499001903; Figure 1I and Results, gray cast after ferritin exposure | supports | The 0.012 µm ferritin treatment yielded gray mucus without the reddish-orange color expected for ferritin. This was a visual detection test. |

## Limits And Additional Notes

- The study used discrete tracers with different compositions. These observations do not establish an exact lower size threshold or a natural particle flux.
- The study supplies an independent laboratory example. GOLD node 4963 records no occurrence for the experimental animals.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T044308Z-florida-lancelet-fecal-particle-tracer-study
kind: record
repository: CultureBotAI/HabitatMech
title: Pollen and tracer particles recovered in Florida lancelet fecal casts
started_at: '2026-12-18T04:40:50.846435Z'
finished_at: '2026-12-18T04:43:08.754749Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the full Cambridge paper and checked Figure 1 and the Results
    against the exact fecal material and tracer observations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Corn and pecan pollen and all five coated microsphere sizes appeared in casts.
  The smallest recovered coated tracer was estimated at 0.062 µm. Native ferritin
  was undetected by the visual assay.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/fecal__0e10427f.yaml
    sha256: 653ec0f5cb4dd6205e1ec06b1016787b052f11bdcbcc3ad4fd6d84748eb6623b
    role: target
  - path: reviews/structured/20261108T114911Z-fecal__0e10427f-record/review.yaml
    sha256: 02f37b928327194190751877ff0882ff49d7d8d23dd7af3d2dc10bfb186c9157
    role: context
targets:
- target_id: habitatmech:GOLD.51a8d52cec
  label: cephalochordate feces
  path: data/habitats/host_associated/fecal__0e10427f.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fecal__0e10427f.yaml
    role: Authoritative study graph
scope:
  description: Fecal-cast observations from Branchiostoma floridae collected in Old
    Tampa Bay and exposed to suspended particles in the laboratory.
  selection: GOLD node 4963 names cephalochordate fecal material, with zero organism,
    study and BioSample assertions. The November review distinguishes expelled feces
    from the intestine. These independent laboratory fecal casts directly match that
    material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.51a8d52cec
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/fecal__0e10427f.yaml
  locator: Native identity and source attestation
  summary: GOLD node 4963 names cephalochordate fecal material, with zero organism,
    study and BioSample assertions. The November review distinguishes expelled feces
    from the intestine. These independent laboratory fecal casts directly match that
    material.
  snapshot_sha256: 653ec0f5cb4dd6205e1ec06b1016787b052f11bdcbcc3ad4fd6d84748eb6623b
  accessed_at: '2026-12-18T04:43:08.754749Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1017/S0025315499001903
  locator: Methods, Tampa Bay collection and fecal-cast examination
  summary: The Florida lancelets were collected from Old Tampa Bay. The investigators
    examined expelled fecal casts after exposure to suspended tracers and scored the
    presence of tracer in each cast.
  snapshot_sha256: 257a80f1d55854361cc419efb99cc12e2585606f5a6363d0867269850a31e33e
  accessed_at: '2026-12-18T04:43:08.754749Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1017/S0025315499001903
  locator: Figure 1A–C and Results, corn and pecan pollen
  summary: The casts contained corn pollen (85–90 µm) and pecan pollen (45–52 µm).
    Many corn grains were also excluded by the oral cirri. Positive observations establish
    passage of some pollen.
  snapshot_sha256: 257a80f1d55854361cc419efb99cc12e2585606f5a6363d0867269850a31e33e
  accessed_at: '2026-12-18T04:43:08.754749Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1017/S0025315499001903
  locator: Figure 1D–H, caption and Results, microsphere and coating diameters
  summary: Each of the five microsphere sizes appeared in fecal casts. Nominal diameters
    were 25, 1, 0.45, 0.2 and 0.05 µm. The authors estimated that the coating added
    0.012 µm to the diameter, making the smallest recovered tracer about 0.062 µm.
  snapshot_sha256: 257a80f1d55854361cc419efb99cc12e2585606f5a6363d0867269850a31e33e
  accessed_at: '2026-12-18T04:43:08.754749Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1017/S0025315499001903
  locator: Figure 1I and Results, gray cast after ferritin exposure
  summary: The 0.012 µm ferritin treatment yielded gray mucus without the reddish-orange
    color expected for ferritin. This was a visual detection test.
  snapshot_sha256: 257a80f1d55854361cc419efb99cc12e2585606f5a6363d0867269850a31e33e
  accessed_at: '2026-12-18T04:43:08.754749Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/fecal__0e10427f.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.51a8d52cec
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/florida-lancelet-fecal-particle-tracer-study/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.51a8d52cec
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/florida-lancelet-fecal-particle-tracer-study/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/florida-lancelet-fecal-particle-tracer-study/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.51a8d52cec
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Presence of pollen and coated microspheres in lancelet feces
  outcome: supported
  summary: The Florida lancelets were collected from Old Tampa Bay. The investigators
    examined expelled fecal casts after exposure to suspended tracers and scored the
    presence of tracer in each cast. The casts contained corn pollen (85–90 µm) and
    pecan pollen (45–52 µm). Many corn grains were also excluded by the oral cirri.
    Positive observations establish passage of some pollen. Each of the five microsphere
    sizes appeared in fecal casts. Nominal diameters were 25, 1, 0.45, 0.2 and 0.05
    µm. The authors estimated that the coating added 0.012 µm to the diameter, making
    the smallest recovered tracer about 0.062 µm. The 0.012 µm ferritin treatment
    yielded gray mucus without the reddish-orange color expected for ferritin. This
    was a visual detection test.
  target_ids:
  - habitatmech:GOLD.51a8d52cec
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: florida-lancelet-fecal-particle-tracer-study
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Florida lancelet study directly documents particles in expelled fecal
    casts
  description: The Florida lancelets were collected from Old Tampa Bay. The investigators
    examined expelled fecal casts after exposure to suspended tracers and scored the
    presence of tracer in each cast. The casts contained corn pollen (85–90 µm) and
    pecan pollen (45–52 µm). Many corn grains were also excluded by the oral cirri.
    Positive observations establish passage of some pollen. Each of the five microsphere
    sizes appeared in fecal casts. Nominal diameters were 25, 1, 0.45, 0.2 and 0.05
    µm. The authors estimated that the coating added 0.012 µm to the diameter, making
    the smallest recovered tracer about 0.062 µm. The 0.012 µm ferritin treatment
    yielded gray mucus without the reddish-orange color expected for ferritin. This
    was a visual detection test.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.51a8d52cec
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fecal__0e10427f.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the positive fecal tracer observations and the separately measured
    ferritin result.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare the reported tracer sizes with Figure 1, including the coating correction.
  - Preserve the distinction between visual detection and a measured capture fraction.
  target_ids:
  - habitatmech:GOLD.51a8d52cec
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fecal__0e10427f.yaml
    role: Authoritative study graph
limitations:
- The study used discrete tracers with different compositions. These observations
  do not establish an exact lower size threshold or a natural particle flux.
- The study supplies an independent laboratory example. GOLD node 4963 records no
  occurrence for the experimental animals.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261108T114911Z-fecal__0e10427f-record
  relationship: The November review established the identity of the fecal material.
    The present review examines an independent particle-recovery experiment.
```
