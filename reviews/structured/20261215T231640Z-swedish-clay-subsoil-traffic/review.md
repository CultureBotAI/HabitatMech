# Field traffic and transport through intact Swedish clay subsoil

- Review: 20261215T231640Z-swedish-clay-subsoil-traffic
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T23:14:53.045972Z
- Finished UTC: 2026-12-15T23:16:40.287313Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Columns from trafficked plots at the Lower site near Uppsala had lower water conductivity and air permeability and later relative bromide arrival than controls. The nearby Upper site showed no significant treatment effect on these properties.

## Scope And Provenance

The 30–50 cm subsoil of two clay-soil field sites in central Sweden.

Selection: This randomized traffic trial complements the native clay-soil evidence on winter tillage and carbon dioxide release after litter addition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f106e73d751e19e44aaa93d2a65a62be61391edc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002262 | data/habitats/terrestrial/clay_soil.yaml | generated | clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002262 | The native validation passed. |
| overlay | passed | True | ENVO:00002262 | The native validation passed. |
| strict | passed | True | ENVO:00002262 | The native validation passed. |

## Scientific And Domain Assessments

### Transport in intact clay subsoil one year after field traffic

evidence: supported. Targets: ENVO:00002262.

Measured plot contrasts support site-specific changes in saturated hydraulic conductivity, air permeability and a dimensionless tracer breakthrough metric.

## Findings

### F1: A randomized field trial measures transport through trafficked clay subsoil

minor / open / confirmed; issue key: swedish-clay-subsoil-traffic.

This field intervention measures properties of undisturbed subsoil columns from paired plots at two clay sites.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Lower-site comparisons and state the outcome at the Upper site.

- Identify the site, sampling depth and delay after the intervention.
- Preserve the separation between randomized plots and their sampled columns.
- State the dimensionless nature of the breakthrough measure and the air permeability units.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/clay_soil.yaml; ENVO definition and two existing graphs | supports | The native record represents clay-dominated soil. |
| E2 | https://earchive.slu.se/items/4dec219e-887f-4d68-b9a5-82425b9eddf1/full; First author's 2020 thesis, sections 3.1–3.2 and Table 2, large columns from Paper I | supports | The author gives the plot design and treatment means for both sites. These measurements correspond to Tables 2 and 3 of the associated original article (DOI 10.1016/j.still.2015.09.013). |

## Limits And Additional Notes

- The hydraulic and tracer measurements were made on columns after sampling.
- The response was specific to the Lower site, and the experiment supplies no catchment-wide flux measurement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T231640Z-swedish-clay-subsoil-traffic
kind: record
repository: CultureBotAI/HabitatMech
title: Field traffic and transport through intact Swedish clay subsoil
started_at: '2026-12-15T23:14:53.045972Z'
finished_at: '2026-12-15T23:16:40.287313Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the primary article methods, Tables 2 and 3 and the
    Results against the first author's thesis, including units, comparison direction
    and the plot design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Columns from trafficked plots at the Lower site near Uppsala had lower water
  conductivity and air permeability and later relative bromide arrival than controls.
  The nearby Upper site showed no significant treatment effect on these properties.
source:
  git_revision: f106e73d751e19e44aaa93d2a65a62be61391edc
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/clay_soil.yaml
    sha256: 0b410bda83b633f19b28e96d99f62ea11b5412d62e0f4155b7bffc5a9e4a57ff
    role: target
  - path: reviews/structured/20261215T201208Z-kotkanoja-field-clay-runoff/review.yaml
    sha256: e5141e0a75f51a058fb01c185750b07a634b488461ab6491301129743778fbbd
    role: context
targets:
- target_id: ENVO:00002262
  label: clay soil
  path: data/habitats/terrestrial/clay_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
scope:
  description: The 30–50 cm subsoil of two clay-soil field sites in central Sweden.
  selection: This randomized traffic trial complements the native clay-soil evidence
    on winter tillage and carbon dioxide release after litter addition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002262
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/clay_soil.yaml
  locator: ENVO definition and two existing graphs
  summary: The native record represents clay-dominated soil.
  snapshot_sha256: 0b410bda83b633f19b28e96d99f62ea11b5412d62e0f4155b7bffc5a9e4a57ff
  accessed_at: '2026-12-15T23:16:40.287313Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://earchive.slu.se/items/4dec219e-887f-4d68-b9a5-82425b9eddf1/full
  locator: First author's 2020 thesis, sections 3.1–3.2 and Table 2, large columns
    from Paper I
  summary: The author gives the plot design and treatment means for both sites. These
    measurements correspond to Tables 2 and 3 of the associated original article (DOI
    10.1016/j.still.2015.09.013).
  snapshot_sha256: 5a5b493b67153d1509646b1a015d1f4bd707132d633d59a5ba22da66d548ebbe
  accessed_at: '2026-12-15T23:16:40.287313Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/clay_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/swedish-clay-subsoil-traffic/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/swedish-clay-subsoil-traffic/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/swedish-clay-subsoil-traffic/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Transport in intact clay subsoil one year after field traffic
  outcome: supported
  summary: Measured plot contrasts support site-specific changes in saturated hydraulic
    conductivity, air permeability and a dimensionless tracer breakthrough metric.
  target_ids:
  - ENVO:00002262
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: swedish-clay-subsoil-traffic
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A randomized field trial measures transport through trafficked clay subsoil
  description: This field intervention measures properties of undisturbed subsoil
    columns from paired plots at two clay sites.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:00002262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Lower-site comparisons and state the outcome at the Upper site.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the site, sampling depth and delay after the intervention.
  - Preserve the separation between randomized plots and their sampled columns.
  - State the dimensionless nature of the breakthrough measure and the air permeability
    units.
  target_ids:
  - ENVO:00002262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
limitations:
- The hydraulic and tracer measurements were made on columns after sampling.
- The response was specific to the Lower site, and the experiment supplies no catchment-wide
  flux measurement.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T201208Z-kotkanoja-field-clay-runoff
  relationship: The Kotkanoja review supports the separate winter runoff comparison
    in this clay-soil record.
```
