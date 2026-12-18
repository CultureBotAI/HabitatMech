# Soil water pressure and observed bank failures under three covers at Goodwin Creek

- Review: 20261218T001645Z-goodwin-creek-bank-soil-pore-pressure-and-failure
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T00:14:36.962850Z
- Finished UTC: 2026-12-18T00:16:45.511976Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Simon and Collison installed five tensiometers at depths of 30 to 433 cm in each of three creek-bank plots in northern Mississippi. The plots carried mature trees, eastern gamma grass, or short turf with bare ground. Pressure readings were taken every ten minutes. Before the winter wet season, the authors reported 40 to 60 kPa greater suction in the tree plot than under the other two covers. The tensiometers could measure suction only up to 83 kPa. At one metre depth, suction in the short-turf and bare-ground control was approximately 10 to 20 kPa higher than beneath gamma grass. Stemflow was proposed as one explanation and was not isolated by this comparison.

## Scope And Provenance

Monitored soil profiles under three vegetation covers on an unstable creek bank in Mississippi.

Selection: A soil on the bank of a creek.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6056d96f1cc227375847fdbb04205ffa39dc2a2b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.59cb2c0cce | data/habitats/terrestrial/creek.yaml | generated | creek bank soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |

## Scientific And Domain Assessments

### Soil water pressure and observed bank failures under three covers at Goodwin Creek

evidence: supported. Targets: habitatmech:GOLD.59cb2c0cce.

Simon and Collison installed five tensiometers at depths of 30 to 433 cm in each of three creek-bank plots in northern Mississippi. The plots carried mature trees, eastern gamma grass, or short turf with bare ground. Pressure readings were taken every ten minutes. Before the winter wet season, the authors reported 40 to 60 kPa greater suction in the tree plot than under the other two covers. The tensiometers could measure suction only up to 83 kPa. At one metre depth, suction in the short-turf and bare-ground control was approximately 10 to 20 kPa higher than beneath gamma grass. Stemflow was proposed as one explanation and was not isolated by this comparison. After spring rainfall the shallow tree-plot sensor recorded brief periods of positive pore-water pressure. Comparisons of vegetation cover alone do not resolve the flow pathway. In April 2000 the investigators observed failure only at the bare control. In February 2001 they observed failures at the bare and grass plots. These are observed events. Factors of safety in Figure 7 are model estimates.

## Findings

### F1: Soil water pressure and observed bank failures under three covers at Goodwin Creek

minor / open / confirmed; issue key: goodwin-creek-bank-soil-pore-pressure-and-failure.

Simon and Collison installed five tensiometers at depths of 30 to 433 cm in each of three creek-bank plots in northern Mississippi. The plots carried mature trees, eastern gamma grass, or short turf with bare ground. Pressure readings were taken every ten minutes. Before the winter wet season, the authors reported 40 to 60 kPa greater suction in the tree plot than under the other two covers. The tensiometers could measure suction only up to 83 kPa. At one metre depth, suction in the short-turf and bare-ground control was approximately 10 to 20 kPa higher than beneath gamma grass. Stemflow was proposed as one explanation and was not isolated by this comparison. After spring rainfall the shallow tree-plot sensor recorded brief periods of positive pore-water pressure. Comparisons of vegetation cover alone do not resolve the flow pathway. In April 2000 the investigators observed failure only at the bare control. In February 2001 they observed failures at the bare and grass plots. These are observed events. Factors of safety in Figure 7 are model estimates.

## Recommended Actions And Acceptance Checks

### ACT1

Add the study-specific comparisons and reference each measured endpoint.

- Match each comparison to its study group and corresponding evidence.
- Verify the native overlay, review provenance and regenerated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/creek.yaml; Native identity and source attestation | supports | A soil on the bank of a creek. |
| E2 | https://doi.org/10.1002/esp.325; Experimental design and field data collection, pp. 529–531 | supports | Simon and Collison installed five tensiometers at depths of 30 to 433 cm in each of three creek-bank plots in northern Mississippi. The plots carried mature trees, eastern gamma grass, or short turf with bare ground. Pressure readings were taken every ten minutes. |
| E3 | https://doi.org/10.1002/esp.325; Bank hydrology, Figure 6 | supports | Before the winter wet season, the authors reported 40 to 60 kPa greater suction in the tree plot than under the other two covers. The tensiometers could measure suction only up to 83 kPa. |
| E4 | https://doi.org/10.1002/esp.325; Bank hydrology, Figure 6, 100 cm panel | supports | At one metre depth, suction in the short-turf and bare-ground control was approximately 10 to 20 kPa higher than beneath gamma grass. Stemflow was proposed as one explanation and was not isolated by this comparison. |
| E5 | https://doi.org/10.1002/esp.325; Bank hydrology, Figure 6, 30 cm panel | supports | After spring rainfall the shallow tree-plot sensor recorded brief periods of positive pore-water pressure. Comparisons of vegetation cover alone do not resolve the flow pathway. |
| E6 | https://doi.org/10.1002/esp.325; Bank stability modeling, field observations beside Figure 7 | supports | In April 2000 the investigators observed failure only at the bare control. In February 2001 they observed failures at the bare and grass plots. These are observed events. Factors of safety in Figure 7 are model estimates. |

## Limits And Additional Notes

- Each cover occupied a single monitored plot. Differences between covers can include other differences between the plots.
- Readings saturated at 83 kPa. The authors removed observations made during the July 2000 irrigation experiment.
- Root strength measurements included a second field site. Model factors of safety, assumed root effects and forecasts are outside the field endpoints curated here.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T001645Z-goodwin-creek-bank-soil-pore-pressure-and-failure
kind: record
repository: CultureBotAI/HabitatMech
title: Soil water pressure and observed bank failures under three covers at Goodwin
  Creek
started_at: '2026-12-18T00:14:36.962850Z'
finished_at: '2026-12-18T00:16:45.511976Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original methods, statistical results, observation
    units and sampled material against the native habitat and its source attestation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Simon and Collison installed five tensiometers at depths of 30 to 433 cm
  in each of three creek-bank plots in northern Mississippi. The plots carried mature
  trees, eastern gamma grass, or short turf with bare ground. Pressure readings were
  taken every ten minutes. Before the winter wet season, the authors reported 40 to
  60 kPa greater suction in the tree plot than under the other two covers. The tensiometers
  could measure suction only up to 83 kPa. At one metre depth, suction in the short-turf
  and bare-ground control was approximately 10 to 20 kPa higher than beneath gamma
  grass. Stemflow was proposed as one explanation and was not isolated by this comparison.
source:
  git_revision: 6056d96f1cc227375847fdbb04205ffa39dc2a2b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/creek.yaml
    sha256: 8f6eff7ccad6d98f778c54d8be04b1dc320cf6f4aeb76ba9ff06c6eb75c4fd50
    role: target
  - path: reviews/structured/20261217T112253Z-akita-creek-bank-soil-denitrification/review.yaml
    sha256: c8db605800aa8a1d06e7cb0f5af073bd369ad0bf09e49d8f77f888fa94cd3aac
    role: context
targets:
- target_id: habitatmech:GOLD.59cb2c0cce
  label: creek bank soil
  path: data/habitats/terrestrial/creek.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
scope:
  description: Monitored soil profiles under three vegetation covers on an unstable
    creek bank in Mississippi.
  selection: A soil on the bank of a creek.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.59cb2c0cce
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/creek.yaml
  locator: Native identity and source attestation
  summary: A soil on the bank of a creek.
  snapshot_sha256: 8f6eff7ccad6d98f778c54d8be04b1dc320cf6f4aeb76ba9ff06c6eb75c4fd50
  accessed_at: '2026-12-18T00:16:45.511976Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/esp.325
  locator: Experimental design and field data collection, pp. 529–531
  summary: Simon and Collison installed five tensiometers at depths of 30 to 433 cm
    in each of three creek-bank plots in northern Mississippi. The plots carried mature
    trees, eastern gamma grass, or short turf with bare ground. Pressure readings
    were taken every ten minutes.
  snapshot_sha256: 6adb15fee778aa2a5f5ac318fd2ba95d8ddf3406f889615ff1711ce92b222164
  accessed_at: '2026-12-18T00:16:45.511976Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/esp.325
  locator: Bank hydrology, Figure 6
  summary: Before the winter wet season, the authors reported 40 to 60 kPa greater
    suction in the tree plot than under the other two covers. The tensiometers could
    measure suction only up to 83 kPa.
  snapshot_sha256: 6adb15fee778aa2a5f5ac318fd2ba95d8ddf3406f889615ff1711ce92b222164
  accessed_at: '2026-12-18T00:16:45.511976Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/esp.325
  locator: Bank hydrology, Figure 6, 100 cm panel
  summary: At one metre depth, suction in the short-turf and bare-ground control was
    approximately 10 to 20 kPa higher than beneath gamma grass. Stemflow was proposed
    as one explanation and was not isolated by this comparison.
  snapshot_sha256: 6adb15fee778aa2a5f5ac318fd2ba95d8ddf3406f889615ff1711ce92b222164
  accessed_at: '2026-12-18T00:16:45.511976Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/esp.325
  locator: Bank hydrology, Figure 6, 30 cm panel
  summary: After spring rainfall the shallow tree-plot sensor recorded brief periods
    of positive pore-water pressure. Comparisons of vegetation cover alone do not
    resolve the flow pathway.
  snapshot_sha256: 6adb15fee778aa2a5f5ac318fd2ba95d8ddf3406f889615ff1711ce92b222164
  accessed_at: '2026-12-18T00:16:45.511976Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1002/esp.325
  locator: Bank stability modeling, field observations beside Figure 7
  summary: In April 2000 the investigators observed failure only at the bare control.
    In February 2001 they observed failures at the bare and grass plots. These are
    observed events. Factors of safety in Figure 7 are model estimates.
  snapshot_sha256: 6adb15fee778aa2a5f5ac318fd2ba95d8ddf3406f889615ff1711ce92b222164
  accessed_at: '2026-12-18T00:16:45.511976Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/creek.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/goodwin-creek-bank-soil-pore-pressure-and-failure/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/goodwin-creek-bank-soil-pore-pressure-and-failure/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/goodwin-creek-bank-soil-pore-pressure-and-failure/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil water pressure and observed bank failures under three covers at Goodwin
    Creek
  outcome: supported
  summary: Simon and Collison installed five tensiometers at depths of 30 to 433 cm
    in each of three creek-bank plots in northern Mississippi. The plots carried mature
    trees, eastern gamma grass, or short turf with bare ground. Pressure readings
    were taken every ten minutes. Before the winter wet season, the authors reported
    40 to 60 kPa greater suction in the tree plot than under the other two covers.
    The tensiometers could measure suction only up to 83 kPa. At one metre depth,
    suction in the short-turf and bare-ground control was approximately 10 to 20 kPa
    higher than beneath gamma grass. Stemflow was proposed as one explanation and
    was not isolated by this comparison. After spring rainfall the shallow tree-plot
    sensor recorded brief periods of positive pore-water pressure. Comparisons of
    vegetation cover alone do not resolve the flow pathway. In April 2000 the investigators
    observed failure only at the bare control. In February 2001 they observed failures
    at the bare and grass plots. These are observed events. Factors of safety in Figure
    7 are model estimates.
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: goodwin-creek-bank-soil-pore-pressure-and-failure
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Soil water pressure and observed bank failures under three covers at Goodwin
    Creek
  description: Simon and Collison installed five tensiometers at depths of 30 to 433
    cm in each of three creek-bank plots in northern Mississippi. The plots carried
    mature trees, eastern gamma grass, or short turf with bare ground. Pressure readings
    were taken every ten minutes. Before the winter wet season, the authors reported
    40 to 60 kPa greater suction in the tree plot than under the other two covers.
    The tensiometers could measure suction only up to 83 kPa. At one metre depth,
    suction in the short-turf and bare-ground control was approximately 10 to 20 kPa
    higher than beneath gamma grass. Stemflow was proposed as one explanation and
    was not isolated by this comparison. After spring rainfall the shallow tree-plot
    sensor recorded brief periods of positive pore-water pressure. Comparisons of
    vegetation cover alone do not resolve the flow pathway. In April 2000 the investigators
    observed failure only at the bare control. In February 2001 they observed failures
    at the bare and grass plots. These are observed events. Factors of safety in Figure
    7 are model estimates.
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
  - habitatmech:GOLD.59cb2c0cce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the study-specific comparisons and reference each measured endpoint.
  finding_ids:
  - F1
  acceptance_checks:
  - Match each comparison to its study group and corresponding evidence.
  - Verify the native overlay, review provenance and regenerated record.
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
limitations:
- Each cover occupied a single monitored plot. Differences between covers can include
  other differences between the plots.
- Readings saturated at 83 kPa. The authors removed observations made during the July
  2000 irrigation experiment.
- Root strength measurements included a second field site. Model factors of safety,
  assumed root effects and forecasts are outside the field endpoints curated here.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T112253Z-akita-creek-bank-soil-denitrification
  relationship: The prior Akita assay addressed soil nitrogen transformations. This
    field series supplies soil-water pressure readings and observed bank failures
    at Goodwin Creek.
```
