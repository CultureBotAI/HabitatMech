# Brief supplemental light raised oxygen in the outer cortex of attached stem nodules

- Review: 20261217T082824Z-sesbania-stem-nodule-irradiance
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:25:43.318403Z
- Finished UTC: 2026-12-17T08:28:24.663880Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Brief supplemental light raised outer-cortex oxygen partial pressure in attached Sesbania rostrata stem nodules. The response reversed when the light was removed. Under normal growth light, oxygen declined inward and was below detection in the inner cortex and central tissue.

## Scope And Provenance

Physical oxygen measurements in stem nodules of controlled-environment Sesbania rostrata plants. The analysis covers attached nodules in the brief supplemental-light experiment and the radial oxygen profile under growth light.

Selection: The BTO anatomical definition includes stem nodules of Sesbania. PREGO supplies two taxon associations on this owner. James et al. measured oxygen in the specified plant tissue. Their experiment adds a different host and physical comparison to the prior Aeschynomene inoculation study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0001816 | data/habitats/host_associated/stem_nodule.yaml | generated | stem nodule |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | BTO:0001816 | The native validation passed. |
| overlay | passed | True | BTO:0001816 | The native validation passed. |
| strict | passed | True | BTO:0001816 | The native validation passed. |

## Scientific And Domain Assessments

### Light response and radial distribution of oxygen within attached stem nodules

evidence: supported. Targets: BTO:0001816.

James and colleagues recorded oxygen in intact Sesbania rostrata stem nodules while they remained attached to plants grown in a controlled environment. They briefly applied and removed supplemental light while the microelectrode remained in the outer cortex. Figure 3A and B depicts representative traces from five to ten nodules. On the representative outer-cortex trace in Figure 3B, oxygen partial pressure rose from below 0.5% to 2.5% when the authors supplied additional light. The rise reversed when they removed the extra light. These are within-nodule readings. Under the normal growth light, oxygen partial pressure dropped to 0.5–1.0% about 50 µm below the surface of a stem nodule. A further 30 µm inward, in the mid-cortex, it fell below the reported detection limit of about 0.0025% and remained below detection through the inner cortex and central infected tissue (Figure 3A).

## Findings

### F1: Attached Sesbania stem nodules show a reversible outer-cortex oxygen response to light

minor / open / confirmed; issue key: sesbania-stem-nodule-irradiance.

James and colleagues recorded oxygen in intact Sesbania rostrata stem nodules while they remained attached to plants grown in a controlled environment. They briefly applied and removed supplemental light while the microelectrode remained in the outer cortex. Figure 3A and B depicts representative traces from five to ten nodules. On the representative outer-cortex trace in Figure 3B, oxygen partial pressure rose from below 0.5% to 2.5% when the authors supplied additional light. The rise reversed when they removed the extra light. These are within-nodule readings. Under the normal growth light, oxygen partial pressure dropped to 0.5–1.0% about 50 µm below the surface of a stem nodule. A further 30 µm inward, in the mid-cortex, it fell below the reported detection limit of about 0.0025% and remained below detection through the inner cortex and central infected tissue (Figure 3A).

## Recommended Actions And Acceptance Checks

### ACT1

Add the local oxygen response to a brief increase in light and the measured radial oxygen profile in attached stem nodules.

- Preserve the PREGO source associations and the distinct earlier plant study.
- Distinguish attached nodules from the excised high-light preparation, keep the trace values separate from group means and state the original detection limit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/stem_nodule.yaml; Native identity and source attestation | supports | The BTO anatomical definition includes stem nodules of Sesbania. PREGO supplies two taxon associations on this owner. James et al. measured oxygen in the specified plant tissue. Their experiment adds a different host and physical comparison to the prior Aeschynomene inoculation study. |
| E2 | https://doi.org/10.1046/j.1365-313X.1998.00003.x; Oxygen microelectrode measurements, p. 36 and Figure 3 caption, p. 33 | supports | James and colleagues recorded oxygen in intact Sesbania rostrata stem nodules while they remained attached to plants grown in a controlled environment. They briefly applied and removed supplemental light while the microelectrode remained in the outer cortex. Figure 3A and B depicts representative traces from five to ten nodules. |
| E3 | https://doi.org/10.1046/j.1365-313X.1998.00003.x; Results, pp. 30, 32 and Figure 3B, p. 33 | supports | On the representative outer-cortex trace in Figure 3B, oxygen partial pressure rose from below 0.5% to 2.5% when the authors supplied additional light. The rise reversed when they removed the extra light. These are within-nodule readings. |
| E4 | https://doi.org/10.1046/j.1365-313X.1998.00003.x; Results, p. 30 and Figures 2A and 3A, pp. 32–33 | supports | Under the normal growth light, oxygen partial pressure dropped to 0.5–1.0% about 50 µm below the surface of a stem nodule. A further 30 µm inward, in the mid-cortex, it fell below the reported detection limit of about 0.0025% and remained below detection through the inner cortex and central infected tissue (Figure 3A). |

## Limits And Additional Notes

- Figures 3A and 3B show representative traces. The caption reports five to ten nodules and gives no between-plant error estimate or separate number of plants for either trace.
- Tissue boundaries on the depth axis are approximate. A signal below the electrode detection limit supplies an upper bound on oxygen.
- Figure 3C used a stronger, sustained light exposure on detached nodules with their base and a piece of stem cortex embedded in agar. Its readings belong to a different preparation.
- The selected measurements quantify local oxygen. They do not quantify N fixation or separately measure the respective contributions of photosynthesis, respiration and diffusion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T082824Z-sesbania-stem-nodule-irradiance
kind: record
repository: CultureBotAI/HabitatMech
title: Brief supplemental light raised oxygen in the outer cortex of attached stem
  nodules
started_at: '2026-12-17T08:25:43.318403Z'
finished_at: '2026-12-17T08:28:24.663880Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the complete original and inspected the compartment-specific
    oxygen experiment. A second reader independently checked the radial depth comparison,
    light response and reported replication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Brief supplemental light raised outer-cortex oxygen partial pressure in attached
  Sesbania rostrata stem nodules. The response reversed when the light was removed.
  Under normal growth light, oxygen declined inward and was below detection in the
  inner cortex and central tissue.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/stem_nodule.yaml
    sha256: 650684f6a191dde9ed72a4d52077a36e83cbe81142fbe16030e885758e38f80d
    role: target
  - path: reviews/structured/20261211T195801Z-stem-nodule-puf-mutant-responses/review.yaml
    sha256: 017020bc2e120678a02b7e9ec4fa342f90cd47efe017c443666aa3dfc26e6314
    role: context
targets:
- target_id: BTO:0001816
  label: stem nodule
  path: data/habitats/host_associated/stem_nodule.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stem_nodule.yaml
    role: Authoritative study graph
scope:
  description: Physical oxygen measurements in stem nodules of controlled-environment
    Sesbania rostrata plants. The analysis covers attached nodules in the brief supplemental-light
    experiment and the radial oxygen profile under growth light.
  selection: The BTO anatomical definition includes stem nodules of Sesbania. PREGO
    supplies two taxon associations on this owner. James et al. measured oxygen in
    the specified plant tissue. Their experiment adds a different host and physical
    comparison to the prior Aeschynomene inoculation study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - BTO:0001816
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/stem_nodule.yaml
  locator: Native identity and source attestation
  summary: The BTO anatomical definition includes stem nodules of Sesbania. PREGO
    supplies two taxon associations on this owner. James et al. measured oxygen in
    the specified plant tissue. Their experiment adds a different host and physical
    comparison to the prior Aeschynomene inoculation study.
  snapshot_sha256: 650684f6a191dde9ed72a4d52077a36e83cbe81142fbe16030e885758e38f80d
  accessed_at: '2026-12-17T08:28:24.663880Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1046/j.1365-313X.1998.00003.x
  locator: Oxygen microelectrode measurements, p. 36 and Figure 3 caption, p. 33
  summary: James and colleagues recorded oxygen in intact Sesbania rostrata stem nodules
    while they remained attached to plants grown in a controlled environment. They
    briefly applied and removed supplemental light while the microelectrode remained
    in the outer cortex. Figure 3A and B depicts representative traces from five to
    ten nodules.
  snapshot_sha256: 2782e069ecaf54ee7a41e66d3aafba830f91584d29bef7dafe87554f8da55582
  accessed_at: '2026-12-17T08:28:24.663880Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1046/j.1365-313X.1998.00003.x
  locator: Results, pp. 30, 32 and Figure 3B, p. 33
  summary: On the representative outer-cortex trace in Figure 3B, oxygen partial pressure
    rose from below 0.5% to 2.5% when the authors supplied additional light. The rise
    reversed when they removed the extra light. These are within-nodule readings.
  snapshot_sha256: 2782e069ecaf54ee7a41e66d3aafba830f91584d29bef7dafe87554f8da55582
  accessed_at: '2026-12-17T08:28:24.663880Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1046/j.1365-313X.1998.00003.x
  locator: Results, p. 30 and Figures 2A and 3A, pp. 32–33
  summary: Under the normal growth light, oxygen partial pressure dropped to 0.5–1.0%
    about 50 µm below the surface of a stem nodule. A further 30 µm inward, in the
    mid-cortex, it fell below the reported detection limit of about 0.0025% and remained
    below detection through the inner cortex and central infected tissue (Figure 3A).
  snapshot_sha256: 2782e069ecaf54ee7a41e66d3aafba830f91584d29bef7dafe87554f8da55582
  accessed_at: '2026-12-17T08:28:24.663880Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/stem_nodule.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001816
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/sesbania-stem-nodule-irradiance/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001816
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/sesbania-stem-nodule-irradiance/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/sesbania-stem-nodule-irradiance/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001816
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Light response and radial distribution of oxygen within attached stem nodules
  outcome: supported
  summary: James and colleagues recorded oxygen in intact Sesbania rostrata stem nodules
    while they remained attached to plants grown in a controlled environment. They
    briefly applied and removed supplemental light while the microelectrode remained
    in the outer cortex. Figure 3A and B depicts representative traces from five to
    ten nodules. On the representative outer-cortex trace in Figure 3B, oxygen partial
    pressure rose from below 0.5% to 2.5% when the authors supplied additional light.
    The rise reversed when they removed the extra light. These are within-nodule readings.
    Under the normal growth light, oxygen partial pressure dropped to 0.5–1.0% about
    50 µm below the surface of a stem nodule. A further 30 µm inward, in the mid-cortex,
    it fell below the reported detection limit of about 0.0025% and remained below
    detection through the inner cortex and central infected tissue (Figure 3A).
  target_ids:
  - BTO:0001816
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: sesbania-stem-nodule-irradiance
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Attached Sesbania stem nodules show a reversible outer-cortex oxygen response
    to light
  description: James and colleagues recorded oxygen in intact Sesbania rostrata stem
    nodules while they remained attached to plants grown in a controlled environment.
    They briefly applied and removed supplemental light while the microelectrode remained
    in the outer cortex. Figure 3A and B depicts representative traces from five to
    ten nodules. On the representative outer-cortex trace in Figure 3B, oxygen partial
    pressure rose from below 0.5% to 2.5% when the authors supplied additional light.
    The rise reversed when they removed the extra light. These are within-nodule readings.
    Under the normal growth light, oxygen partial pressure dropped to 0.5–1.0% about
    50 µm below the surface of a stem nodule. A further 30 µm inward, in the mid-cortex,
    it fell below the reported detection limit of about 0.0025% and remained below
    detection through the inner cortex and central infected tissue (Figure 3A).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - BTO:0001816
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stem_nodule.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the local oxygen response to a brief increase in light and the
    measured radial oxygen profile in attached stem nodules.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the PREGO source associations and the distinct earlier plant study.
  - Distinguish attached nodules from the excised high-light preparation, keep the
    trace values separate from group means and state the original detection limit.
  target_ids:
  - BTO:0001816
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stem_nodule.yaml
    role: Authoritative study graph
limitations:
- Figures 3A and 3B show representative traces. The caption reports five to ten nodules
  and gives no between-plant error estimate or separate number of plants for either
  trace.
- Tissue boundaries on the depth axis are approximate. A signal below the electrode
  detection limit supplies an upper bound on oxygen.
- Figure 3C used a stronger, sustained light exposure on detached nodules with their
  base and a piece of stem cortex embedded in agar. Its readings belong to a different
  preparation.
- The selected measurements quantify local oxygen. They do not quantify N fixation
  or separately measure the respective contributions of photosynthesis, respiration
  and diffusion.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T195801Z-stem-nodule-puf-mutant-responses
  relationship: follows_up
```
