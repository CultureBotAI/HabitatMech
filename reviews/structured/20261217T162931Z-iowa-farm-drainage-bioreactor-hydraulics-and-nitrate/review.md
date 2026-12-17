# Nitrate removal and tracer retention in Iowa bioreactors treating farm drainage

- Review: 20261217T162931Z-iowa-farm-drainage-bioreactor-hydraulics-and-nitrate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T16:27:42.975571Z
- Finished UTC: 2026-12-17T16:29:31.434154Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

All ten installations showed positive median concentration-based removal. Two sites with high efficiencies differed markedly in the mass removed per unit reactor volume and time. Tracer measurements also showed that actual and theoretical retention times could differ.

## Scope And Provenance

Ten mature woodchip bioreactors receiving farm tile drainage, with tracer tests at five sites.

Selection: The native bioreactor class includes containment units with an active biological medium. The GOLD, Madin and PREGO counts use their own organism or taxon units. This study is an independent example of one reactor design in agricultural drainage.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002123 | data/habitats/engineered/bioreactor.yaml | generated | bioreactor |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002123 | The native validation passed. |
| overlay | passed | True | ENVO:00002123 | The native validation passed. |
| strict | passed | True | ENVO:00002123 | The native validation passed. |

## Scientific And Domain Assessments

### Nitrate and water retention in field-scale bioreactors

evidence: supported. Targets: ENVO:00002123.

Buseman et al. compared inlet and outlet water at ten woodchip bioreactors receiving subsurface agricultural drainage in Iowa. The field series included 1,395 paired water samples over 59 reported site-years. One reactor, NERF, contributed 990 pairs. At each installation the median of paired concentration-based nitrate-N removal efficiencies was positive. Those medians ranged from 13.94% at DV to 99.66% at SC. These fractions describe the water routed through each reactor. In the latest sampled year, WDV01 had median concentration-based removal of 95.20% and a flow-based removal rate of 0.01 g nitrate-N per cubic metre of reactor per day. At CC the corresponding values were 91.69% and 4.47 g per cubic metre per day. Of five tracer tests, four yielded a retention-time estimate. At DV the mean tracer retention time was 9.2 hours against a theoretical 13.3 hours. Corresponding values at SC were 53.8 and 52.8 hours.

## Findings

### F1: Paired drainage-water measurements show the difference between concentration and mass removal

minor / open / confirmed; issue key: iowa-farm-drainage-bioreactor-hydraulics-and-nitrate.

Buseman et al. compared inlet and outlet water at ten woodchip bioreactors receiving subsurface agricultural drainage in Iowa. The field series included 1,395 paired water samples over 59 reported site-years. One reactor, NERF, contributed 990 pairs. At each installation the median of paired concentration-based nitrate-N removal efficiencies was positive. Those medians ranged from 13.94% at DV to 99.66% at SC. These fractions describe the water routed through each reactor. In the latest sampled year, WDV01 had median concentration-based removal of 95.20% and a flow-based removal rate of 0.01 g nitrate-N per cubic metre of reactor per day. At CC the corresponding values were 91.69% and 4.47 g per cubic metre per day. Of five tracer tests, four yielded a retention-time estimate. At DV the mean tracer retention time was 9.2 hours against a theoretical 13.3 hours. Corresponding values at SC were 53.8 and 52.8 hours.

## Recommended Actions And Acceptance Checks

### ACT1

Add paired nitrate measurements, flow-based removal rates and observed tracer retention for Iowa farm drainage bioreactors.

- Recompute the sample count from Table 1 and check each site median and unit in Table 3.
- Read tracer residence times in Table 4 and keep the NERF non-recovery distinct from an estimated residence time.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/bioreactor.yaml; Native identity and source attestation | supports | The native bioreactor class includes containment units with an active biological medium. The GOLD, Madin and PREGO counts use their own organism or taxon units. This study is an independent example of one reactor design in agricultural drainage. |
| E2 | https://doi.org/10.1002/jeq2.70206; Sections 2.1–2.4 and Table 1, reactor design and paired sampling | supports | Buseman et al. compared inlet and outlet water at ten woodchip bioreactors receiving subsurface agricultural drainage in Iowa. The field series included 1,395 paired water samples over 59 reported site-years. One reactor, NERF, contributed 990 pairs. |
| E3 | https://doi.org/10.1002/jeq2.70206; Equations 1–2 and Table 3, site medians and flow-normalized rates | supports | At each installation the median of paired concentration-based nitrate-N removal efficiencies was positive. Those medians ranged from 13.94% at DV to 99.66% at SC. These fractions describe the water routed through each reactor. In the latest sampled year, WDV01 had median concentration-based removal of 95.20% and a flow-based removal rate of 0.01 g nitrate-N per cubic metre of reactor per day. At CC the corresponding values were 91.69% and 4.47 g per cubic metre per day. |
| E4 | https://doi.org/10.1002/jeq2.70206; Figure 1 and Table 3, tests of trends in annual median efficiency | supports | Of ten annual efficiency series, only NERF showed a statistically detectable monotonic trend (increasing). Table 3 has no flow-based rate for NERF, and tracer did not emerge there during testing. |
| E5 | https://doi.org/10.1002/jeq2.70206; Tables 2 and 4, conservative tracer tests and retention times | supports | Of five tracer tests, four yielded a retention-time estimate. At DV the mean tracer retention time was 9.2 hours against a theoretical 13.3 hours. Corresponding values at SC were 53.8 and 52.8 hours. |

## Limits And Additional Notes

- Samples were paired at the same time rather than tracked as water parcels. Flow observations were intermittent and came only from the latest monitored year. Concentrations alone cannot establish the mass removed from all field drainage.
- The monitoring series establish changes across the installations. They do not directly measure denitrification rates or nitrogen gas production.
- The previous review’s F4 remains open for detailed claims in the separate dilution and biomass-selection graph. This study does not test those claims.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T162931Z-iowa-farm-drainage-bioreactor-hydraulics-and-nitrate
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrate removal and tracer retention in Iowa bioreactors treating farm drainage
started_at: '2026-12-17T16:27:42.975571Z'
finished_at: '2026-12-17T16:29:31.434154Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked all ten concentration medians, the site-level sampling
    denominators, latest-year flow-derived rates, four tracer results and the conclusions
    of the earlier review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: All ten installations showed positive median concentration-based removal.
  Two sites with high efficiencies differed markedly in the mass removed per unit
  reactor volume and time. Tracer measurements also showed that actual and theoretical
  retention times could differ.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/bioreactor.yaml
    sha256: e16c558a11a93aee99cb6d3fc40b2892697dee2597015de4ec7d3b2dda3b632d
    role: target
  - path: reviews/structured/20261011T052208Z-bioreactor-followup/review.yaml
    sha256: 47cb64a0e3fa94d40cc75591a53c805a1d73437db05c8da255778843a2282bfc
    role: context
targets:
- target_id: ENVO:00002123
  label: bioreactor
  path: data/habitats/engineered/bioreactor.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bioreactor.yaml
    role: Authoritative study graph
scope:
  description: Ten mature woodchip bioreactors receiving farm tile drainage, with
    tracer tests at five sites.
  selection: The native bioreactor class includes containment units with an active
    biological medium. The GOLD, Madin and PREGO counts use their own organism or
    taxon units. This study is an independent example of one reactor design in agricultural
    drainage.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002123
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/bioreactor.yaml
  locator: Native identity and source attestation
  summary: The native bioreactor class includes containment units with an active biological
    medium. The GOLD, Madin and PREGO counts use their own organism or taxon units.
    This study is an independent example of one reactor design in agricultural drainage.
  snapshot_sha256: e16c558a11a93aee99cb6d3fc40b2892697dee2597015de4ec7d3b2dda3b632d
  accessed_at: '2026-12-17T16:29:31.434154Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/jeq2.70206
  locator: Sections 2.1–2.4 and Table 1, reactor design and paired sampling
  summary: Buseman et al. compared inlet and outlet water at ten woodchip bioreactors
    receiving subsurface agricultural drainage in Iowa. The field series included
    1,395 paired water samples over 59 reported site-years. One reactor, NERF, contributed
    990 pairs.
  snapshot_sha256: 1494db78a0d3bc4701f9d90bf407b526dbcc7e6259b17fb31a5d2802368df0a0
  accessed_at: '2026-12-17T16:29:31.434154Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/jeq2.70206
  locator: Equations 1–2 and Table 3, site medians and flow-normalized rates
  summary: At each installation the median of paired concentration-based nitrate-N
    removal efficiencies was positive. Those medians ranged from 13.94% at DV to 99.66%
    at SC. These fractions describe the water routed through each reactor. In the
    latest sampled year, WDV01 had median concentration-based removal of 95.20% and
    a flow-based removal rate of 0.01 g nitrate-N per cubic metre of reactor per day.
    At CC the corresponding values were 91.69% and 4.47 g per cubic metre per day.
  snapshot_sha256: 1494db78a0d3bc4701f9d90bf407b526dbcc7e6259b17fb31a5d2802368df0a0
  accessed_at: '2026-12-17T16:29:31.434154Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/jeq2.70206
  locator: Figure 1 and Table 3, tests of trends in annual median efficiency
  summary: Of ten annual efficiency series, only NERF showed a statistically detectable
    monotonic trend (increasing). Table 3 has no flow-based rate for NERF, and tracer
    did not emerge there during testing.
  snapshot_sha256: 1494db78a0d3bc4701f9d90bf407b526dbcc7e6259b17fb31a5d2802368df0a0
  accessed_at: '2026-12-17T16:29:31.434154Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/jeq2.70206
  locator: Tables 2 and 4, conservative tracer tests and retention times
  summary: Of five tracer tests, four yielded a retention-time estimate. At DV the
    mean tracer retention time was 9.2 hours against a theoretical 13.3 hours. Corresponding
    values at SC were 53.8 and 52.8 hours.
  snapshot_sha256: 1494db78a0d3bc4701f9d90bf407b526dbcc7e6259b17fb31a5d2802368df0a0
  accessed_at: '2026-12-17T16:29:31.434154Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/bioreactor.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002123
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/iowa-farm-drainage-bioreactor-hydraulics-and-nitrate/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002123
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/iowa-farm-drainage-bioreactor-hydraulics-and-nitrate/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/iowa-farm-drainage-bioreactor-hydraulics-and-nitrate/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002123
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrate and water retention in field-scale bioreactors
  outcome: supported
  summary: Buseman et al. compared inlet and outlet water at ten woodchip bioreactors
    receiving subsurface agricultural drainage in Iowa. The field series included
    1,395 paired water samples over 59 reported site-years. One reactor, NERF, contributed
    990 pairs. At each installation the median of paired concentration-based nitrate-N
    removal efficiencies was positive. Those medians ranged from 13.94% at DV to 99.66%
    at SC. These fractions describe the water routed through each reactor. In the
    latest sampled year, WDV01 had median concentration-based removal of 95.20% and
    a flow-based removal rate of 0.01 g nitrate-N per cubic metre of reactor per day.
    At CC the corresponding values were 91.69% and 4.47 g per cubic metre per day.
    Of five tracer tests, four yielded a retention-time estimate. At DV the mean tracer
    retention time was 9.2 hours against a theoretical 13.3 hours. Corresponding values
    at SC were 53.8 and 52.8 hours.
  target_ids:
  - ENVO:00002123
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: iowa-farm-drainage-bioreactor-hydraulics-and-nitrate
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Paired drainage-water measurements show the difference between concentration
    and mass removal
  description: Buseman et al. compared inlet and outlet water at ten woodchip bioreactors
    receiving subsurface agricultural drainage in Iowa. The field series included
    1,395 paired water samples over 59 reported site-years. One reactor, NERF, contributed
    990 pairs. At each installation the median of paired concentration-based nitrate-N
    removal efficiencies was positive. Those medians ranged from 13.94% at DV to 99.66%
    at SC. These fractions describe the water routed through each reactor. In the
    latest sampled year, WDV01 had median concentration-based removal of 95.20% and
    a flow-based removal rate of 0.01 g nitrate-N per cubic metre of reactor per day.
    At CC the corresponding values were 91.69% and 4.47 g per cubic metre per day.
    Of five tracer tests, four yielded a retention-time estimate. At DV the mean tracer
    retention time was 9.2 hours against a theoretical 13.3 hours. Corresponding values
    at SC were 53.8 and 52.8 hours.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00002123
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bioreactor.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add paired nitrate measurements, flow-based removal rates and observed
    tracer retention for Iowa farm drainage bioreactors.
  finding_ids:
  - F1
  acceptance_checks:
  - Recompute the sample count from Table 1 and check each site median and unit in
    Table 3.
  - Read tracer residence times in Table 4 and keep the NERF non-recovery distinct
    from an estimated residence time.
  target_ids:
  - ENVO:00002123
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bioreactor.yaml
    role: Authoritative study graph
limitations:
- Samples were paired at the same time rather than tracked as water parcels. Flow
  observations were intermittent and came only from the latest monitored year. Concentrations
  alone cannot establish the mass removed from all field drainage.
- The monitoring series establish changes across the installations. They do not directly
  measure denitrification rates or nitrogen gas production.
- The previous review’s F4 remains open for detailed claims in the separate dilution
  and biomass-selection graph. This study does not test those claims.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T052208Z-bioreactor-followup
  relationship: The previous review documents the scope and remaining evidence-locator
    finding for the existing operating-mode graph.
```
