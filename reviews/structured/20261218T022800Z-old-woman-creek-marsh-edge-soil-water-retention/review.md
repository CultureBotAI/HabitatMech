# Water loss and soil water tension during laboratory drying of freshwater marsh-edge soil

- Review: 20261218T022800Z-old-woman-creek-marsh-edge-soil-water-retention
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T02:25:08.286354Z
- Finished UTC: 2026-12-18T02:28:00.716228Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

As intact transition soil dried in the laboratory, it held less water and measured suction increased. The authors also recorded two dry-end points.

## Scope And Provenance

Intact soil from the transition between forest and freshwater marsh at Old Woman Creek, Lake Erie, Ohio.

Selection: Intact soil from the transition between forest and freshwater marsh at Old Woman Creek, Lake Erie, Ohio.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 94ea041c92b2080d1097093c17d5cd10e1b8e13d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.04d1069c2d | data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml | generated | wetland-upland transition freshwater marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |

## Scientific And Domain Assessments

### Water loss and soil water tension during laboratory drying of freshwater marsh-edge soil

evidence: supported. Targets: habitatmech:GOLD.04d1069c2d.

Patel and colleagues saturated intact soil rings before air-drying them at room temperature. They recorded weight and water tension with a HYPROP apparatus and measured the dry end of the curve separately with a WP4C water-potential sensor. The measured transition curve paired 66.16% volumetric water content with 1.01 kPa of suction, 53.87% with 10.72 kPa, and 52.61% with 15.49 kPa. Suction is the positive magnitude reported in the data table. Two dry-end observations have volumetric water contents of 1.83% and 1.77%, paired with suction magnitudes of 79,432.82 and 74,131.02 kPa, respectively.

## Findings

### F1: Water loss and soil water tension during laboratory drying of freshwater marsh-edge soil

minor / open / confirmed; issue key: old-woman-creek-marsh-edge-soil-water-retention.

Patel and colleagues saturated intact soil rings before air-drying them at room temperature. They recorded weight and water tension with a HYPROP apparatus and measured the dry end of the curve separately with a WP4C water-potential sensor. The measured transition curve paired 66.16% volumetric water content with 1.01 kPa of suction, 53.87% with 10.72 kPa, and 52.61% with 15.49 kPa. Suction is the positive magnitude reported in the data table. Two dry-end observations have volumetric water contents of 1.83% and 1.77%, paired with suction magnitudes of 79,432.82 and 74,131.02 kPa, respectively.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured drying curve and distinguish the readings from fitted parameters.

- Verify every water-content and tension pair in the measured data.
- Validate the regenerated habitat and evidence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml; Native identity and source attestation | supports | Intact soil from the transition between forest and freshwater marsh at Old Woman Creek, Lake Erie, Ohio. |
| E2 | https://doi.org/10.1029/2025JG008978; Methods §2.3 and Appendix A2 | supports | Patel and colleagues saturated intact soil rings before air-drying them at room temperature. They recorded weight and water tension with a HYPROP apparatus and measured the dry end of the curve separately with a WP4C water-potential sensor. |
| E3 | https://doi.org/10.15485/2583150; physics-water_retention_curve_data.csv, OWC transition measured rows | supports | Volumetric water content fell during drying. The measured transition-soil curve includes 66.16%, 53.87% and 52.61% at the wetter end and values below 2% at the dry end. |
| E4 | https://doi.org/10.15485/2583150; OWC transition, water_content_vol_percent and kpa_eval | supports | The measured transition curve paired 66.16% volumetric water content with 1.01 kPa of suction, 53.87% with 10.72 kPa, and 52.61% with 15.49 kPa. Suction is the positive magnitude reported in the data table. Two dry-end observations have volumetric water contents of 1.83% and 1.77%, paired with suction magnitudes of 79,432.82 and 74,131.02 kPa, respectively. Individual adjacent readings fluctuated along the drying curve. |

## Limits And Additional Notes

- The released table identifies the site and transect position but gives no independent replicate count or identifiers for individual cores. This laboratory curve cannot establish seasonal field tension.
- Appendix A5 and the released parameter file give different fitted coefficients for the transition. Only entries identified as measured by the data dictionary are used.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T022800Z-old-woman-creek-marsh-edge-soil-water-retention
kind: record
repository: CultureBotAI/HabitatMech
title: Water loss and soil water tension during laboratory drying of freshwater marsh-edge
  soil
started_at: '2026-12-18T02:25:08.286354Z'
finished_at: '2026-12-18T02:28:00.716228Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the original methods and Appendix A5 with the measured
    and modeled columns in the author data and their dictionary.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: As intact transition soil dried in the laboratory, it held less water and
  measured suction increased. The authors also recorded two dry-end points.
source:
  git_revision: 94ea041c92b2080d1097093c17d5cd10e1b8e13d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: d82114b505a2023c35847d065902d75c06db23a7ab66d7eaa48134135bba316d
    role: target
  - path: reviews/structured/20261217T145157Z-olentangy-freshwater-marsh-edge-soil/review.yaml
    sha256: 7adf749be01b6324ffc02635eba06fa36da0ec57ccde4dc8126c291c4672dfb4
    role: context
targets:
- target_id: habitatmech:GOLD.04d1069c2d
  label: wetland-upland transition freshwater marsh soil
  path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
scope:
  description: Intact soil from the transition between forest and freshwater marsh
    at Old Woman Creek, Lake Erie, Ohio.
  selection: Intact soil from the transition between forest and freshwater marsh at
    Old Woman Creek, Lake Erie, Ohio.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.04d1069c2d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  locator: Native identity and source attestation
  summary: Intact soil from the transition between forest and freshwater marsh at
    Old Woman Creek, Lake Erie, Ohio.
  snapshot_sha256: d82114b505a2023c35847d065902d75c06db23a7ab66d7eaa48134135bba316d
  accessed_at: '2026-12-18T02:28:00.716228Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2025JG008978
  locator: Methods §2.3 and Appendix A2
  summary: Patel and colleagues saturated intact soil rings before air-drying them
    at room temperature. They recorded weight and water tension with a HYPROP apparatus
    and measured the dry end of the curve separately with a WP4C water-potential sensor.
  snapshot_sha256: 152961385401c913636acda7c0e4efdefb3eff909a706813de9387dfd15deab1
  accessed_at: '2026-12-18T02:28:00.716228Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.15485/2583150
  locator: physics-water_retention_curve_data.csv, OWC transition measured rows
  summary: Volumetric water content fell during drying. The measured transition-soil
    curve includes 66.16%, 53.87% and 52.61% at the wetter end and values below 2%
    at the dry end.
  snapshot_sha256: 6bc2bf87a5ed4f7ebde1730a12060c4f595d2557eb6f349ae0c4d4b1bf54790d
  accessed_at: '2026-12-18T02:28:00.716228Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.15485/2583150
  locator: OWC transition, water_content_vol_percent and kpa_eval
  summary: The measured transition curve paired 66.16% volumetric water content with
    1.01 kPa of suction, 53.87% with 10.72 kPa, and 52.61% with 15.49 kPa. Suction
    is the positive magnitude reported in the data table. Two dry-end observations
    have volumetric water contents of 1.83% and 1.77%, paired with suction magnitudes
    of 79,432.82 and 74,131.02 kPa, respectively. Individual adjacent readings fluctuated
    along the drying curve.
  snapshot_sha256: 6bc2bf87a5ed4f7ebde1730a12060c4f595d2557eb6f349ae0c4d4b1bf54790d
  accessed_at: '2026-12-18T02:28:00.716228Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/old-woman-creek-marsh-edge-soil-water-retention/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/old-woman-creek-marsh-edge-soil-water-retention/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/old-woman-creek-marsh-edge-soil-water-retention/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water loss and soil water tension during laboratory drying of freshwater
    marsh-edge soil
  outcome: supported
  summary: Patel and colleagues saturated intact soil rings before air-drying them
    at room temperature. They recorded weight and water tension with a HYPROP apparatus
    and measured the dry end of the curve separately with a WP4C water-potential sensor.
    The measured transition curve paired 66.16% volumetric water content with 1.01
    kPa of suction, 53.87% with 10.72 kPa, and 52.61% with 15.49 kPa. Suction is the
    positive magnitude reported in the data table. Two dry-end observations have volumetric
    water contents of 1.83% and 1.77%, paired with suction magnitudes of 79,432.82
    and 74,131.02 kPa, respectively.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: old-woman-creek-marsh-edge-soil-water-retention
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Water loss and soil water tension during laboratory drying of freshwater
    marsh-edge soil
  description: Patel and colleagues saturated intact soil rings before air-drying
    them at room temperature. They recorded weight and water tension with a HYPROP
    apparatus and measured the dry end of the curve separately with a WP4C water-potential
    sensor. The measured transition curve paired 66.16% volumetric water content with
    1.01 kPa of suction, 53.87% with 10.72 kPa, and 52.61% with 15.49 kPa. Suction
    is the positive magnitude reported in the data table. Two dry-end observations
    have volumetric water contents of 1.83% and 1.77%, paired with suction magnitudes
    of 79,432.82 and 74,131.02 kPa, respectively.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured drying curve and distinguish the readings from fitted
    parameters.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify every water-content and tension pair in the measured data.
  - Validate the regenerated habitat and evidence.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
limitations:
- The released table identifies the site and transect position but gives no independent
  replicate count or identifiers for individual cores. This laboratory curve cannot
  establish seasonal field tension.
- Appendix A5 and the released parameter file give different fitted coefficients for
  the transition. Only entries identified as measured by the data dictionary are used.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T145157Z-olentangy-freshwater-marsh-edge-soil
  relationship: The existing Old Woman Creek field graph uses grab-sample chemistry
    and water content. This experiment uses intact soil rings.
```
