# Voltage at buried and air-facing cathodes in rice-paddy soil fuel cells

- Review: 20261217T140323Z-rice-root-oxygen-and-sediment-fuel-cell-voltage
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:01:54.881909Z
- Finished UTC: 2026-12-17T14:03:23.714189Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In planted paddy-soil fuel cells, the voltage with a buried rhizosphere cathode briefly exceeded that with an air-facing cathode. Oxygenated and deoxygenated additions produced different short-lived voltage responses.

## Scope And Provenance

Voltage across the two circuits in experimental devices containing Jiaxing paddy soil, and the independent root oxygen measurements used to interpret the voltage time series.

Selection: The study compared complete sediment microbial fuel cells. Its paired electrical circuits and measured device voltages fit the GOLD whole-device record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cdf0160423 | data/habitats/engineered/microbial_fuel_cells_mfc.yaml | generated | microbial fuel cell |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cdf0160423 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cdf0160423 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cdf0160423 | The native validation passed. |

## Scientific And Domain Assessments

### Cathode position, soil-cathode solution changes and whole-device voltage

evidence: supported. Targets: habitatmech:GOLD.cdf0160423.

The authors ran planted and unplanted sediment microbial fuel cells containing fresh paddy soil from Jiaxing, China. A common buried anode could be paired with a cathode beside rice roots or with one at the air–water interface. In the activated-anode trial, voltage measured across the external resistor in the planted device rose as the seedlings developed. During days 11–17 the buried soil-cathode circuit exceeded the air-cathode circuit. The maxima in that phase were 201 and 191 mV, respectively. The soil-cathode signal declined after day 17. On day 20, addition of nutrient solution near the soil cathode produced a 167 mV peak. A deoxygenated addition later the same day briefly brought the measured voltage to −9 mV. These observations come from sequential additions. Separate microelectrode measurements near rice roots in a low-oxygen solution showed oxygen uptake near the root tip and oxygen release farther along the root. Those measurements characterized root surfaces outside the fuel cells.

## Findings

### F1: Jiaxing rice-soil fuel cells provide a measured comparison of two cathode positions

minor / open / confirmed; issue key: rice-root-oxygen-and-sediment-fuel-cell-voltage.

The authors ran planted and unplanted sediment microbial fuel cells containing fresh paddy soil from Jiaxing, China. A common buried anode could be paired with a cathode beside rice roots or with one at the air–water interface. In the activated-anode trial, voltage measured across the external resistor in the planted device rose as the seedlings developed. During days 11–17 the buried soil-cathode circuit exceeded the air-cathode circuit. The maxima in that phase were 201 and 191 mV, respectively. The soil-cathode signal declined after day 17. On day 20, addition of nutrient solution near the soil cathode produced a 167 mV peak. A deoxygenated addition later the same day briefly brought the measured voltage to −9 mV. These observations come from sequential additions. Separate microelectrode measurements near rice roots in a low-oxygen solution showed oxygen uptake near the root tip and oxygen release farther along the root. Those measurements characterized root surfaces outside the fuel cells.

## Recommended Actions And Acceptance Checks

### ACT1

Add the source-scoped voltage comparison and distinguish it from the parallel root oxygen measurements.

- Verify the whole-device operating mode, common anode and two cathode positions in Figure 1.
- Read Figure 2 with its external load and sampling period, Figure 3B with its sequential additions and Figure 4 with its separate oxygen probe.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/microbial_fuel_cells_mfc.yaml; Native identity and source attestation | supports | The study compared complete sediment microbial fuel cells. Its paired electrical circuits and measured device voltages fit the GOLD whole-device record. |
| E2 | https://doi.org/10.1016/j.biortech.2011.10.040; Methods §§2.2–2.4, Figure 1 | supports | The authors ran planted and unplanted sediment microbial fuel cells containing fresh paddy soil from Jiaxing, China. A common buried anode could be paired with a cathode beside rice roots or with one at the air–water interface. |
| E3 | https://doi.org/10.1016/j.biortech.2011.10.040; Results §3.1, Figure 2 | supports | In the activated-anode trial, voltage measured across the external resistor in the planted device rose as the seedlings developed. During days 11–17 the buried soil-cathode circuit exceeded the air-cathode circuit. The maxima in that phase were 201 and 191 mV, respectively. The soil-cathode signal declined after day 17. |
| E4 | https://doi.org/10.1016/j.biortech.2011.10.040; Results §3.3, Figure 3B | supports | On day 20, addition of nutrient solution near the soil cathode produced a 167 mV peak. A deoxygenated addition later the same day briefly brought the measured voltage to −9 mV. These observations come from sequential additions. |
| E5 | https://doi.org/10.1016/j.biortech.2011.10.040; Methods §2.5 and Results §3.3, Figure 4 | supports | Separate microelectrode measurements near rice roots in a low-oxygen solution showed oxygen uptake near the root tip and oxygen release farther along the root. Those measurements characterized root surfaces outside the fuel cells. |

## Limits And Additional Notes

- The reported maxima describe the displayed device series. The same device supplied both circuit comparisons. These are voltages under load.
- The day-20 additions occurred in a fixed order in the same apparatus. Each peak describes a short-term response.
- The root microelectrode measurements were made in a separate chamber. The authors calculated oxygen consumption inferred from device current under a cathode-reaction assumption. They did not profile microbial activity by taxon.
- GOLD records the whole-device path with three ecosystem nodes and no direct occurrence counts. This experiment does not identify a historical GOLD specimen.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T140323Z-rice-root-oxygen-and-sediment-fuel-cell-voltage
kind: record
repository: CultureBotAI/HabitatMech
title: Voltage at buried and air-facing cathodes in rice-paddy soil fuel cells
started_at: '2026-12-17T14:01:54.881909Z'
finished_at: '2026-12-17T14:03:23.714189Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the GOLD whole-device path and the primary comparison
    of paired cathodes, transient voltages and independent root-surface oxygen measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In planted paddy-soil fuel cells, the voltage with a buried rhizosphere cathode
  briefly exceeded that with an air-facing cathode. Oxygenated and deoxygenated additions
  produced different short-lived voltage responses.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/microbial_fuel_cells_mfc.yaml
    sha256: 6753910b1ff8a504d5778e92e6340abfe0a243310a15bd5d62957f5c0f07fa94
    role: target
  - path: reviews/structured/20261009T113629Z-microbial_fuel_cells_mfc/review.yaml
    sha256: c077e80e0b9a6e18ea5c2a995e20567cc4995ed0b987cbaf40c8f8fd1ba9d85c
    role: context
targets:
- target_id: habitatmech:GOLD.cdf0160423
  label: microbial fuel cell
  path: data/habitats/engineered/microbial_fuel_cells_mfc.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/microbial_fuel_cells_mfc.yaml
    role: Authoritative study graph
scope:
  description: Voltage across the two circuits in experimental devices containing
    Jiaxing paddy soil, and the independent root oxygen measurements used to interpret
    the voltage time series.
  selection: The study compared complete sediment microbial fuel cells. Its paired
    electrical circuits and measured device voltages fit the GOLD whole-device record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cdf0160423
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/microbial_fuel_cells_mfc.yaml
  locator: Native identity and source attestation
  summary: The study compared complete sediment microbial fuel cells. Its paired electrical
    circuits and measured device voltages fit the GOLD whole-device record.
  snapshot_sha256: 6753910b1ff8a504d5778e92e6340abfe0a243310a15bd5d62957f5c0f07fa94
  accessed_at: '2026-12-17T14:03:23.714189Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.biortech.2011.10.040
  locator: Methods §§2.2–2.4, Figure 1
  summary: The authors ran planted and unplanted sediment microbial fuel cells containing
    fresh paddy soil from Jiaxing, China. A common buried anode could be paired with
    a cathode beside rice roots or with one at the air–water interface.
  snapshot_sha256: f8323ae9af0113f20df92fc5cf8c6c32e14c8f856d313e622bfc0f130a32ea25
  accessed_at: '2026-12-17T14:03:23.714189Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.biortech.2011.10.040
  locator: Results §3.1, Figure 2
  summary: In the activated-anode trial, voltage measured across the external resistor
    in the planted device rose as the seedlings developed. During days 11–17 the buried
    soil-cathode circuit exceeded the air-cathode circuit. The maxima in that phase
    were 201 and 191 mV, respectively. The soil-cathode signal declined after day
    17.
  snapshot_sha256: f8323ae9af0113f20df92fc5cf8c6c32e14c8f856d313e622bfc0f130a32ea25
  accessed_at: '2026-12-17T14:03:23.714189Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.biortech.2011.10.040
  locator: Results §3.3, Figure 3B
  summary: On day 20, addition of nutrient solution near the soil cathode produced
    a 167 mV peak. A deoxygenated addition later the same day briefly brought the
    measured voltage to −9 mV. These observations come from sequential additions.
  snapshot_sha256: f8323ae9af0113f20df92fc5cf8c6c32e14c8f856d313e622bfc0f130a32ea25
  accessed_at: '2026-12-17T14:03:23.714189Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.biortech.2011.10.040
  locator: Methods §2.5 and Results §3.3, Figure 4
  summary: Separate microelectrode measurements near rice roots in a low-oxygen solution
    showed oxygen uptake near the root tip and oxygen release farther along the root.
    Those measurements characterized root surfaces outside the fuel cells.
  snapshot_sha256: f8323ae9af0113f20df92fc5cf8c6c32e14c8f856d313e622bfc0f130a32ea25
  accessed_at: '2026-12-17T14:03:23.714189Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/microbial_fuel_cells_mfc.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdf0160423
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/rice-root-oxygen-and-sediment-fuel-cell-voltage/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdf0160423
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/rice-root-oxygen-and-sediment-fuel-cell-voltage/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/rice-root-oxygen-and-sediment-fuel-cell-voltage/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdf0160423
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Cathode position, soil-cathode solution changes and whole-device voltage
  outcome: supported
  summary: The authors ran planted and unplanted sediment microbial fuel cells containing
    fresh paddy soil from Jiaxing, China. A common buried anode could be paired with
    a cathode beside rice roots or with one at the air–water interface. In the activated-anode
    trial, voltage measured across the external resistor in the planted device rose
    as the seedlings developed. During days 11–17 the buried soil-cathode circuit
    exceeded the air-cathode circuit. The maxima in that phase were 201 and 191 mV,
    respectively. The soil-cathode signal declined after day 17. On day 20, addition
    of nutrient solution near the soil cathode produced a 167 mV peak. A deoxygenated
    addition later the same day briefly brought the measured voltage to −9 mV. These
    observations come from sequential additions. Separate microelectrode measurements
    near rice roots in a low-oxygen solution showed oxygen uptake near the root tip
    and oxygen release farther along the root. Those measurements characterized root
    surfaces outside the fuel cells.
  target_ids:
  - habitatmech:GOLD.cdf0160423
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: rice-root-oxygen-and-sediment-fuel-cell-voltage
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Jiaxing rice-soil fuel cells provide a measured comparison of two cathode
    positions
  description: The authors ran planted and unplanted sediment microbial fuel cells
    containing fresh paddy soil from Jiaxing, China. A common buried anode could be
    paired with a cathode beside rice roots or with one at the air–water interface.
    In the activated-anode trial, voltage measured across the external resistor in
    the planted device rose as the seedlings developed. During days 11–17 the buried
    soil-cathode circuit exceeded the air-cathode circuit. The maxima in that phase
    were 201 and 191 mV, respectively. The soil-cathode signal declined after day
    17. On day 20, addition of nutrient solution near the soil cathode produced a
    167 mV peak. A deoxygenated addition later the same day briefly brought the measured
    voltage to −9 mV. These observations come from sequential additions. Separate
    microelectrode measurements near rice roots in a low-oxygen solution showed oxygen
    uptake near the root tip and oxygen release farther along the root. Those measurements
    characterized root surfaces outside the fuel cells.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.cdf0160423
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/microbial_fuel_cells_mfc.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the source-scoped voltage comparison and distinguish it from the
    parallel root oxygen measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the whole-device operating mode, common anode and two cathode positions
    in Figure 1.
  - Read Figure 2 with its external load and sampling period, Figure 3B with its sequential
    additions and Figure 4 with its separate oxygen probe.
  target_ids:
  - habitatmech:GOLD.cdf0160423
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/microbial_fuel_cells_mfc.yaml
    role: Authoritative study graph
limitations:
- The reported maxima describe the displayed device series. The same device supplied
  both circuit comparisons. These are voltages under load.
- The day-20 additions occurred in a fixed order in the same apparatus. Each peak
  describes a short-term response.
- The root microelectrode measurements were made in a separate chamber. The authors
  calculated oxygen consumption inferred from device current under a cathode-reaction
  assumption. They did not profile microbial activity by taxon.
- GOLD records the whole-device path with three ecosystem nodes and no direct occurrence
  counts. This experiment does not identify a historical GOLD specimen.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261009T113629Z-microbial_fuel_cells_mfc
  relationship: follows_up
```
