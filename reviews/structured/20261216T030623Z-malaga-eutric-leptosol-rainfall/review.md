# Simulated rainfall, runoff and soil loss on vineyard Eutric Leptosol in Málaga

- Review: 20261216T030623Z-malaga-eutric-leptosol-rainfall
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T03:02:55.704587Z
- Finished UTC: 2026-12-16T03:06:23.407522Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Rainfall simulations on fourteen vineyard plots produced mean runoff of 1.6 L/m² and mean suspended sediment export of 9.4 g/m² over thirty minutes. Three plots yielded no measurable runoff or sediment.

## Scope And Provenance

Small field plots in a steep vineyard in the Montes de Málaga, Spain, covering upper, middle and foot slope positions.

Selection: The investigators classified the soil as Eutric Leptosol. That designation matches the Leptosol and Eutric levels in the native GOLD path.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bfd28de801 | data/habitats/terrestrial/eutric.yaml | generated | eutric leptosol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.bfd28de801 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.bfd28de801 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.bfd28de801 | The native validation passed. |

## Scientific And Domain Assessments

### Field runoff and suspended sediment from a vineyard Eutric Leptosol

evidence: supported. Targets: habitatmech:GOLD.bfd28de801.

Runoff and dry sediment mass came from outlet collections during the applied rain. The study gives the soil classification, sampled surface area and position of each plot.

## Findings

### F1: The Málaga plots provide a measured response to rainfall on a classified Eutric Leptosol

minor / open / confirmed; issue key: malaga-eutric-leptosol-rainfall.

Runoff and dry sediment mass came from outlet collections during the applied rain. The study gives the soil classification, sampled surface area and position of each plot.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured plot-scale runoff and sediment export during rainfall on vineyard Eutric Leptosol.

- Use the total mean and its units in Table 5. Preserve the zero-runoff plots.
- Keep the plot experiment and the authors’ soil classification separate from annual erosion estimates or a reclassification under a newer WRB edition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/eutric.yaml; Native identity and source attestation | supports | The investigators classified the soil as Eutric Leptosol. That designation matches the Leptosol and Eutric levels in the native GOLD path. |
| E2 | https://doi.org/10.1016/j.catena.2016.06.012; Rodrigo Comino et al. (2016), rainfall-simulator methods, Results 3.1 and Table 5. Values transcribed from the article copy in the University of Granada repository. | supports | The authors assign the vineyard soil to the Eutric Leptosol class under FAO-WRB. They measured runoff volume and suspended sediment collected at each plot outlet during 30-minute rainfall simulations. |

## Limits And Additional Notes

- The plots were small, stony and managed as a vineyard. The single nominal rainfall intensity and particle collections do not establish a response curve or annual soil loss.
- The investigators reported the Eutric Leptosol classification. They did not publish the full diagnostic dataset needed to repeat that classification under the current WRB criteria.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T030623Z-malaga-eutric-leptosol-rainfall
kind: record
repository: CultureBotAI/HabitatMech
title: Simulated rainfall, runoff and soil loss on vineyard Eutric Leptosol in Málaga
started_at: '2026-12-16T03:02:55.704587Z'
finished_at: '2026-12-16T03:06:23.407522Z'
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
summary: Rainfall simulations on fourteen vineyard plots produced mean runoff of 1.6
  L/m² and mean suspended sediment export of 9.4 g/m² over thirty minutes. Three plots
  yielded no measurable runoff or sediment.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/eutric.yaml
    sha256: fe95dfe2ea1357860fb8c6ec919b73b7e5242104b717bea13e2da6bca44ffe48
    role: target
  - path: reviews/structured/20261211T124329Z-leptosol-eutric-solonetz-rebased/review.yaml
    sha256: 97312dc19fe3fc99cac9f0b1db368ecb73f6fa33ad96caf14740931053a3099f
    role: context
targets:
- target_id: habitatmech:GOLD.bfd28de801
  label: eutric leptosol
  path: data/habitats/terrestrial/eutric.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Authoritative study graph
scope:
  description: Small field plots in a steep vineyard in the Montes de Málaga, Spain,
    covering upper, middle and foot slope positions.
  selection: The investigators classified the soil as Eutric Leptosol. That designation
    matches the Leptosol and Eutric levels in the native GOLD path.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bfd28de801
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/eutric.yaml
  locator: Native identity and source attestation
  summary: The investigators classified the soil as Eutric Leptosol. That designation
    matches the Leptosol and Eutric levels in the native GOLD path.
  snapshot_sha256: fe95dfe2ea1357860fb8c6ec919b73b7e5242104b717bea13e2da6bca44ffe48
  accessed_at: '2026-12-16T03:06:23.407522Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.catena.2016.06.012
  locator: Rodrigo Comino et al. (2016), rainfall-simulator methods, Results 3.1 and
    Table 5. Values transcribed from the article copy in the University of Granada
    repository.
  summary: The authors assign the vineyard soil to the Eutric Leptosol class under
    FAO-WRB. They measured runoff volume and suspended sediment collected at each
    plot outlet during 30-minute rainfall simulations.
  snapshot_sha256: a25c5ffbee1fc2445dd7b1ab13d98f5e8595a85101bce93057da1db306bd91b6
  accessed_at: '2026-12-16T03:06:23.407522Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/eutric.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bfd28de801
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/malaga-eutric-leptosol-rainfall/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bfd28de801
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/malaga-eutric-leptosol-rainfall/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/malaga-eutric-leptosol-rainfall/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bfd28de801
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field runoff and suspended sediment from a vineyard Eutric Leptosol
  outcome: supported
  summary: Runoff and dry sediment mass came from outlet collections during the applied
    rain. The study gives the soil classification, sampled surface area and position
    of each plot.
  target_ids:
  - habitatmech:GOLD.bfd28de801
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: malaga-eutric-leptosol-rainfall
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Málaga plots provide a measured response to rainfall on a classified
    Eutric Leptosol
  description: Runoff and dry sediment mass came from outlet collections during the
    applied rain. The study gives the soil classification, sampled surface area and
    position of each plot.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.bfd28de801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured plot-scale runoff and sediment export during rainfall
    on vineyard Eutric Leptosol.
  finding_ids:
  - F1
  acceptance_checks:
  - Use the total mean and its units in Table 5. Preserve the zero-runoff plots.
  - Keep the plot experiment and the authors’ soil classification separate from annual
    erosion estimates or a reclassification under a newer WRB edition.
  target_ids:
  - habitatmech:GOLD.bfd28de801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Authoritative study graph
limitations:
- The plots were small, stony and managed as a vineyard. The single nominal rainfall
  intensity and particle collections do not establish a response curve or annual soil
  loss.
- The investigators reported the Eutric Leptosol classification. They did not publish
  the full diagnostic dataset needed to repeat that classification under the current
  WRB criteria.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T124329Z-leptosol-eutric-solonetz-rebased
  relationship: The prior review documents the source identity and its existing qualifications.
```
