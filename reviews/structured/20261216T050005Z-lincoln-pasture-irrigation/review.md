# Nitrous oxide emissions and soil nitrate in bovine urine patches on a New Zealand pasture

- Review: 20261216T050005Z-lincoln-pasture-irrigation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T04:57:08.818388Z
- Finished UTC: 2026-12-16T05:00:05.492762Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the Lincoln pasture trial, urine-treated plots emitted more cumulative nitrous oxide nitrogen than the control. Nitrate accumulated in the surface soil following application. The two irrigation schedules within the urine treatment had a less certain difference in cumulative emissions.

## Scope And Provenance

The Lincoln University pasture trial, February–March 2020. Four chamber plots per treatment measured gas flux. Additional plots allowed destructive soil sampling during the experiment.

Selection: The native class covers pasture soil on agricultural land. GOLD terminal node 5729 has one frozen organism occurrence, Ellin6076. The Rousset study measures a separate named experimental pasture. The existing graph was based on a California wetting study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b43776b642 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml | generated | pasture agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |

## Scientific And Domain Assessments

### Pasture urine input, surface soil nitrate and cumulative nitrous oxide nitrogen

evidence: supported. Targets: habitatmech:GOLD.b43776b642.

Figure 7 reports mean cumulative flux in three arms with four chamber plots each. The urine comparison had p = 0.002 and the difference between irrigation schedules among urine-treated plots had p = 0.09. The experiment lacked an optimised-irrigation arm without urine.

## Findings

### F1: The Lincoln field trial adds a supported soil nitrogen response to the existing pasture carbon dioxide graph

minor / open / confirmed; issue key: lincoln-pasture-irrigation.

Figure 7 reports mean cumulative flux in three arms with four chamber plots each. The urine comparison had p = 0.002 and the difference between irrigation schedules among urine-treated plots had p = 0.09. The experiment lacked an optimised-irrigation arm without urine.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the pasture agricultural soil graph collection with the Lincoln urine-patch experiment, retaining the prior soil wetting response.

- Read the three treatment labels and the cumulative flux units and uncertainty in Figure 7 and section 3.2.
- Check depth and date in Table 1. Preserve the incomplete factorial design and the separate soil sampling plots.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml; Native identity and source attestation | supports | The native class covers pasture soil on agricultural land. GOLD terminal node 5729 has one frozen organism occurrence, Ellin6076. The Rousset study measures a separate named experimental pasture. The existing graph was based on a California wetting study. |
| E2 | https://doi.org/10.3390/agriculture11050443; Site and design (§§2.1–2.2), soil sampling and chamber methods, Table 1, Figure 7 and §3.2. | supports | The authors compared three field treatments in a mown ryegrass pasture, measuring nitrous oxide emissions with automated chambers and sampling inorganic nitrogen in the surface soil. |

## Limits And Additional Notes

- The test did not identify the microbial pathway that produced the gas. Relative gas diffusivity was modelled from soil measurements.
- The cumulative irrigation-only difference among urine-treated plots was not significant at 0.05. This trial cannot estimate an interaction for an unmeasured fourth treatment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T050005Z-lincoln-pasture-irrigation
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrous oxide emissions and soil nitrate in bovine urine patches on a New Zealand
  pasture
started_at: '2026-12-16T04:57:08.818388Z'
finished_at: '2026-12-16T05:00:05.492762Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the field trial design, Figure 7, Table 1 and the reported
    p-values. Checked the single direct frozen GOLD occurrence separately.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the Lincoln pasture trial, urine-treated plots emitted more cumulative
  nitrous oxide nitrogen than the control. Nitrate accumulated in the surface soil
  following application. The two irrigation schedules within the urine treatment had
  a less certain difference in cumulative emissions.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
    sha256: fc02521f631fd58ae15befdbd2177572caa41e510a45c0db06b4f07f35ea7547
    role: target
  - path: reviews/structured/20261211T140627Z-pasture-ranch-soil-wetting-responses/review.yaml
    sha256: 753e024459678e8b81ba05dcdefb08ec50af3987eabc04d2dd613c301c1f74cc
    role: context
targets:
- target_id: habitatmech:GOLD.b43776b642
  label: pasture agricultural soil
  path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
scope:
  description: The Lincoln University pasture trial, February–March 2020. Four chamber
    plots per treatment measured gas flux. Additional plots allowed destructive soil
    sampling during the experiment.
  selection: The native class covers pasture soil on agricultural land. GOLD terminal
    node 5729 has one frozen organism occurrence, Ellin6076. The Rousset study measures
    a separate named experimental pasture. The existing graph was based on a California
    wetting study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b43776b642
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  locator: Native identity and source attestation
  summary: The native class covers pasture soil on agricultural land. GOLD terminal
    node 5729 has one frozen organism occurrence, Ellin6076. The Rousset study measures
    a separate named experimental pasture. The existing graph was based on a California
    wetting study.
  snapshot_sha256: fc02521f631fd58ae15befdbd2177572caa41e510a45c0db06b4f07f35ea7547
  accessed_at: '2026-12-16T05:00:05.492762Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/agriculture11050443
  locator: Site and design (§§2.1–2.2), soil sampling and chamber methods, Table 1,
    Figure 7 and §3.2.
  summary: The authors compared three field treatments in a mown ryegrass pasture,
    measuring nitrous oxide emissions with automated chambers and sampling inorganic
    nitrogen in the surface soil.
  snapshot_sha256: e7afca117c7d0886c4f2254c553e4b264bbbb40d3545e04f13547285462b3c54
  accessed_at: '2026-12-16T05:00:05.492762Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/lincoln-pasture-irrigation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/lincoln-pasture-irrigation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/lincoln-pasture-irrigation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Pasture urine input, surface soil nitrate and cumulative nitrous oxide nitrogen
  outcome: supported
  summary: Figure 7 reports mean cumulative flux in three arms with four chamber plots
    each. The urine comparison had p = 0.002 and the difference between irrigation
    schedules among urine-treated plots had p = 0.09. The experiment lacked an optimised-irrigation
    arm without urine.
  target_ids:
  - habitatmech:GOLD.b43776b642
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: lincoln-pasture-irrigation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Lincoln field trial adds a supported soil nitrogen response to the existing
    pasture carbon dioxide graph
  description: Figure 7 reports mean cumulative flux in three arms with four chamber
    plots each. The urine comparison had p = 0.002 and the difference between irrigation
    schedules among urine-treated plots had p = 0.09. The experiment lacked an optimised-irrigation
    arm without urine.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the pasture agricultural soil graph collection with the Lincoln
    urine-patch experiment, retaining the prior soil wetting response.
  finding_ids:
  - F1
  acceptance_checks:
  - Read the three treatment labels and the cumulative flux units and uncertainty
    in Figure 7 and section 3.2.
  - Check depth and date in Table 1. Preserve the incomplete factorial design and
    the separate soil sampling plots.
  target_ids:
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
limitations:
- The test did not identify the microbial pathway that produced the gas. Relative
  gas diffusivity was modelled from soil measurements.
- The cumulative irrigation-only difference among urine-treated plots was not significant
  at 0.05. This trial cannot estimate an interaction for an unmeasured fourth treatment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T140627Z-pasture-ranch-soil-wetting-responses
  relationship: The earlier study established a carbon dioxide response to wetting
    on grazed land. The Lincoln trial measures soil nitrate and nitrous oxide nitrogen
    after an applied urine treatment.
```
