# Plot allocation and shallow soil heat in a Phoenix botanical garden

- Review: 20261218T211914Z-phoenix-botanical-garden-plot-allocation-and-shallow-soil-heat
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:17:26.340071Z
- Finished UTC: 2026-12-18T21:19:14.698736Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Singer and Martin assigned surface covers to fourteen field plots. The plots under organic mulch spent less time above 40 °C at 5 cm than the bare and granite-covered plots during the reported mean summer cycles.

## Scope And Provenance

Experimental assignment and shallow soil temperature in Experiment 1.

Selection: The original companion poster identifies the botanical-garden plots. The paper identifies the field soil and assigns covers at plot level.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 11982fe069198834de6f9bde301c8bd59061eeef.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d47196cd59 | data/habitats/terrestrial/botanical_garden_soil.yaml | generated | botanical garden soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d47196cd59 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d47196cd59 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d47196cd59 | The native validation passed. |

## Scientific And Domain Assessments

### Plot allocation and shallow soil heat in a Phoenix botanical garden

evidence: supported. Targets: habitatmech:GOLD.d47196cd59.

The investigators randomly assigned 14 field plots of Rillito gravelly loam to surface covers. Each of three mulches covered four plots, and two plots remained bare. Each plot measured 9 × 9 m. This allocation applies to Experiment 1 at the Phoenix field site. Singer and Martin assigned surface covers to fourteen field plots. The plots under organic mulch spent less time above 40 °C at 5 cm than the bare and granite-covered plots during the reported mean summer cycles.

## Findings

### F1: The shallow-temperature edge currently names the soil as its subject

minor / open / confirmed; issue key: phoenix-botanical-garden-plot-allocation-and-shallow-soil-heat.

The assigned cover is the experimental factor. The present subject leaves plot assignment disconnected from the shallow temperature contrast.

## Recommended Actions And Acceptance Checks

### ACT1

Represent surface cover as the intervention for the 5 cm temperature outcome and connect its assignment to the botanical-garden soil.

- Keep the original outcome identifiers, citations and measurements.
- Represent the four, four, four and two field plots and retain the null result for water content.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.48044/jauf.2008.031; Experiment 1, Materials and Methods, field plot allocation | supports | The investigators randomly assigned 14 field plots of Rillito gravelly loam to surface covers. Each of three mulches covered four plots, and two plots remained bare. Each plot measured 9 × 9 m. This allocation applies to Experiment 1 at the Phoenix field site. |
| E2 | https://doi.org/10.48044/jauf.2008.031; Experiment 1, Results and Figure 2, shallow soil | supports | Singer and Martin assigned surface covers to fourteen field plots. The plots under organic mulch spent less time above 40 °C at 5 cm than the bare and granite-covered plots during the reported mean summer cycles. |
| E3 | reviews/structured/20261217T141303Z-phoenix-botanical-garden-soil-mulch/review.yaml; Earlier assessment of the Phoenix garden field graph | supports | The earlier graph identifies the soil, field covers and three outcomes. |

## Limits And Additional Notes

- The hours above the temperature threshold describe mean daily cycles for two summer months.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T211914Z-phoenix-botanical-garden-plot-allocation-and-shallow-soil-heat
kind: record
repository: CultureBotAI/HabitatMech
title: Plot allocation and shallow soil heat in a Phoenix botanical garden
started_at: '2026-12-18T21:17:26.340071Z'
finished_at: '2026-12-18T21:19:14.698736Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read Experiment 1 and the field site and assignments in the
    investigators’ companion poster, then checked the current subject and object of
    each outcome.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Singer and Martin assigned surface covers to fourteen field plots. The plots
  under organic mulch spent less time above 40 °C at 5 cm than the bare and granite-covered
  plots during the reported mean summer cycles.
source:
  git_revision: 11982fe069198834de6f9bde301c8bd59061eeef
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/botanical_garden_soil.yaml
    sha256: 3d4722befe6ad3eb52cabecd70c331de0567c86b4fc00c148baadeefd2475f3c
    role: target
  - path: reviews/structured/20261217T141303Z-phoenix-botanical-garden-soil-mulch/review.yaml
    sha256: 6bd1a7be941890c986d88697e60f6497f1a7119d83a3ccd885bda3c2422ca9c6
    role: context
  - path: reviews/structured/20261217T212705Z-bayreuth-botanical-garden-soil-phosphorus/review.yaml
    sha256: 14bc3f0ad3e6fcd3155403a5b551bc19e7ce1ec82bdf76218758d226f2e5a3ec
    role: context
targets:
- target_id: habitatmech:GOLD.d47196cd59
  label: botanical garden soil
  path: data/habitats/terrestrial/botanical_garden_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Authoritative study graph
scope:
  description: Experimental assignment and shallow soil temperature in Experiment
    1.
  selection: The original companion poster identifies the botanical-garden plots.
    The paper identifies the field soil and assigns covers at plot level.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d47196cd59
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.48044/jauf.2008.031
  locator: Experiment 1, Materials and Methods, field plot allocation
  summary: The investigators randomly assigned 14 field plots of Rillito gravelly
    loam to surface covers. Each of three mulches covered four plots, and two plots
    remained bare. Each plot measured 9 × 9 m. This allocation applies to Experiment
    1 at the Phoenix field site.
  snapshot_sha256: f1bd84716e2bd4d3ded326164c69e76d602f12b608e3f4b75ae9ec501dfd5d19
  accessed_at: '2026-12-18T21:19:14.698736Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.48044/jauf.2008.031
  locator: Experiment 1, Results and Figure 2, shallow soil
  summary: Singer and Martin assigned surface covers to fourteen field plots. The
    plots under organic mulch spent less time above 40 °C at 5 cm than the bare and
    granite-covered plots during the reported mean summer cycles.
  snapshot_sha256: f1bd84716e2bd4d3ded326164c69e76d602f12b608e3f4b75ae9ec501dfd5d19
  accessed_at: '2026-12-18T21:19:14.698736Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261217T141303Z-phoenix-botanical-garden-soil-mulch/review.yaml
  locator: Earlier assessment of the Phoenix garden field graph
  summary: The earlier graph identifies the soil, field covers and three outcomes.
  snapshot_sha256: 6bd1a7be941890c986d88697e60f6497f1a7119d83a3ccd885bda3c2422ca9c6
  accessed_at: '2026-12-18T21:19:14.698736Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/botanical_garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-freshwater-vernal-ravenna-c384/.temp/phoenix-botanical-garden-plot-allocation-and-shallow-soil-heat/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-freshwater-vernal-ravenna-c384/.temp/phoenix-botanical-garden-plot-allocation-and-shallow-soil-heat/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-freshwater-vernal-ravenna-c384/.temp/phoenix-botanical-garden-plot-allocation-and-shallow-soil-heat/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Plot allocation and shallow soil heat in a Phoenix botanical garden
  outcome: supported
  summary: The investigators randomly assigned 14 field plots of Rillito gravelly
    loam to surface covers. Each of three mulches covered four plots, and two plots
    remained bare. Each plot measured 9 × 9 m. This allocation applies to Experiment
    1 at the Phoenix field site. Singer and Martin assigned surface covers to fourteen
    field plots. The plots under organic mulch spent less time above 40 °C at 5 cm
    than the bare and granite-covered plots during the reported mean summer cycles.
  target_ids:
  - habitatmech:GOLD.d47196cd59
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: phoenix-botanical-garden-plot-allocation-and-shallow-soil-heat
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The shallow-temperature edge currently names the soil as its subject
  description: The assigned cover is the experimental factor. The present subject
    leaves plot assignment disconnected from the shallow temperature contrast.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.d47196cd59
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent surface cover as the intervention for the 5 cm temperature
    outcome and connect its assignment to the botanical-garden soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the original outcome identifiers, citations and measurements.
  - Represent the four, four, four and two field plots and retain the null result
    for water content.
  target_ids:
  - habitatmech:GOLD.d47196cd59
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Authoritative study graph
limitations:
- The hours above the temperature threshold describe mean daily cycles for two summer
  months.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T141303Z-phoenix-botanical-garden-soil-mulch
  relationship: follows_up
```
