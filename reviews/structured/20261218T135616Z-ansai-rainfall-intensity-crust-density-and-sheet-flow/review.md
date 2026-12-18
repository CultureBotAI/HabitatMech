# Review antecedent rainfall and the physical and hydraulic response of Ansai soil crusts

- Review: 20261218T135616Z-ansai-rainfall-intensity-crust-density-and-sheet-flow
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T13:54:49.598027Z
- Finished UTC: 2026-12-18T13:56:16.106917Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The experiments quantify crust thickness and density across five rain intensities. Subsequent storms link the different preparations to flow velocity and calculated stream power.

## Scope And Provenance

Properties of crusts on repacked cropland silt loam in rainfall flumes, and the subsequent sheet-flow comparison.

Selection: The physical soil crust record includes the Ansai experiment. The rainfall simulator produced a physical seal on the silt loam.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 901fae7c1a57f93051f3e2f850c9778bd87409ba.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e7812ea290 | data/habitats/terrestrial/physical.yaml | generated | physical soil crust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e7812ea290 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e7812ea290 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e7812ea290 | The native validation passed. |

## Scientific And Domain Assessments

### Physical crust properties and sheet-flow response to antecedent rain

graph: concern. Targets: habitatmech:GOLD.e7812ea290.

Simulated antecedent rain struck repacked Ansai silt loam at 0.5, 1.0, 1.5, 2.0 or 2.5 mm/min on a 5° slope. Rain stopped at runoff onset. A separate 0.5 mm/min treatment used a screen. Crust properties and subsequent runoff were measured on different plots. Table 1 reports bulk densities of 1.522, 1.528, 1.530, 1.532 and 1.540 g/cm³ in intensity order. All five carry the same pairwise significance letter. The fitted slope across those treatments was positive (Table 2, R² = 0.9207, P &lt; 0.05). The screened reference was 1.200 g/cm³. Crust thickness declined from 2.640 mm at 0.5 mm/min to 2.284 mm at 2.5 mm/min. The endpoint groups have different significance letters. The linear fit across all five treatments had R² = 0.8775 and P &lt; 0.05. Dye travel at two locations supplied the velocity measurements during the common storm. The authors report average flow velocities 8–29% above the screened reference for the five antecedent-crust treatments. Figure 4 gives R² = 0.7944 for the regression against the relative increase in crust bulk density. The authors calculated stream power from the specific weight of water, hydraulic radius, slope gradient and flow velocity. Figure 4 gives R² = 0.8276 for the relation between percentage increases in bulk density and average stream power. The text gives a 15–70% increase in stream power. The lowest plotted central estimate in Figure 4 is about 23% and the highest about 70%.

## Findings

### F1: The Ansai graph omits the five-intensity crust series and storm-average flow measurements

minor / open / confirmed; issue key: ansai-rainfall-intensity-crust-density-and-sheet-flow.

The earlier graph covers the screened and unscreened comparison at one antecedent intensity. Tables 1–2 and Figure 4 report physical and hydraulic measurements over the wider series.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the Ansai graph with the five-level rainfall series, its crust dimensions, measured velocity and calculated stream power.

- Preserve the original three edges and all other graphs.
- Distinguish the bulk density regression from the five pairwise significance letters.
- Distinguish dye-based flow velocity from calculated stream power and record the plotted and textual ranges.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.3389/fenvs.2022.905045; Methods, Figure 1 and Table 1 (pp. 3–4) | supports | Simulated antecedent rain struck repacked Ansai silt loam at 0.5, 1.0, 1.5, 2.0 or 2.5 mm/min on a 5° slope. Rain stopped at runoff onset. A separate 0.5 mm/min treatment used a screen. Crust properties and subsequent runoff were measured on different plots. |
| E2 | DOI:10.3389/fenvs.2022.905045; Tables 1 and 2, density and significance letters (p. 4) | supports | Table 1 reports bulk densities of 1.522, 1.528, 1.530, 1.532 and 1.540 g/cm³ in intensity order. All five carry the same pairwise significance letter. The fitted slope across those treatments was positive (Table 2, R² = 0.9207, P &lt; 0.05). The screened reference was 1.200 g/cm³. |
| E3 | DOI:10.3389/fenvs.2022.905045; Tables 1 and 2, thickness (p. 4) | supports | Crust thickness declined from 2.640 mm at 0.5 mm/min to 2.284 mm at 2.5 mm/min. The endpoint groups have different significance letters. The linear fit across all five treatments had R² = 0.8775 and P &lt; 0.05. |
| E4 | DOI:10.3389/fenvs.2022.905045; Methods and Figure 4 lower-left panel (pp. 4 and 6) | supports | Dye travel at two locations supplied the velocity measurements during the common storm. The authors report average flow velocities 8–29% above the screened reference for the five antecedent-crust treatments. Figure 4 gives R² = 0.7944 for the regression against the relative increase in crust bulk density. |
| E5 | DOI:10.3389/fenvs.2022.905045; Equation 1, Figure 4 lower-right panel and adjoining Results (pp. 4 and 6) | supports | The authors calculated stream power from the specific weight of water, hydraulic radius, slope gradient and flow velocity. Figure 4 gives R² = 0.8276 for the relation between percentage increases in bulk density and average stream power. The text gives a 15–70% increase in stream power. The lowest plotted central estimate in Figure 4 is about 23% and the highest about 70%. |

## Limits And Additional Notes

- Rain stopped at runoff onset. Treatment duration varied from 30.44 to 5.30 minutes. Density, duration and other crust properties varied together.
- The plotted increases are treatment averages relative to the screened reference. Property measurements and runoff observations came from separate plots.
- The Figure 3 velocity curves generally rise early in the trial, while the Results describe an early decrease. The graph represents storm-average differences.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T135616Z-ansai-rainfall-intensity-crust-density-and-sheet-flow
kind: record
repository: CultureBotAI/HabitatMech
title: Review antecedent rainfall and the physical and hydraulic response of Ansai
  soil crusts
started_at: '2026-12-18T13:54:49.598027Z'
finished_at: '2026-12-18T13:56:16.106917Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the original tables, the treatment diagram and the
    plotted regression panels against the current graph and the earlier review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The experiments quantify crust thickness and density across five rain intensities.
  Subsequent storms link the different preparations to flow velocity and calculated
  stream power.
source:
  git_revision: 901fae7c1a57f93051f3e2f850c9778bd87409ba
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/physical.yaml
    sha256: 9c026b4ef9108f3a69ecad0e1ead3912733ee5fac5355f25e7c6ad7be98fb098
    role: target
  - path: reviews/structured/20261216T050457Z-ansai-physical-soil-crust-rainfall/review.yaml
    sha256: a7b5e4f28232fb10369acf112f4babc7d753cdebb12d24b35a034ed78460f3a6
    role: context
  - path: reviews/structured/20261217T210819Z-incheh-borun-physical-crust-soil-enzyme-activities/review.yaml
    sha256: 5ca6ebce9f8e4d38d81bde7445ff724f6ef65d513d7722faf6ecc40889bcac2f
    role: context
targets:
- target_id: habitatmech:GOLD.e7812ea290
  label: physical soil crust
  path: data/habitats/terrestrial/physical.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative study graph
scope:
  description: Properties of crusts on repacked cropland silt loam in rainfall flumes,
    and the subsequent sheet-flow comparison.
  selection: The physical soil crust record includes the Ansai experiment. The rainfall
    simulator produced a physical seal on the silt loam.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e7812ea290
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.3389/fenvs.2022.905045
  locator: Methods, Figure 1 and Table 1 (pp. 3–4)
  summary: Simulated antecedent rain struck repacked Ansai silt loam at 0.5, 1.0,
    1.5, 2.0 or 2.5 mm/min on a 5° slope. Rain stopped at runoff onset. A separate
    0.5 mm/min treatment used a screen. Crust properties and subsequent runoff were
    measured on different plots.
  snapshot_sha256: a1f2017b23667d4478d419eb64d3cf951e58d3e78b6a4d081c0bc21e8499cf98
  accessed_at: '2026-12-18T13:56:16.106917Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3389/fenvs.2022.905045
  locator: Tables 1 and 2, density and significance letters (p. 4)
  summary: Table 1 reports bulk densities of 1.522, 1.528, 1.530, 1.532 and 1.540
    g/cm³ in intensity order. All five carry the same pairwise significance letter.
    The fitted slope across those treatments was positive (Table 2, R² = 0.9207, P
    < 0.05). The screened reference was 1.200 g/cm³.
  snapshot_sha256: a1f2017b23667d4478d419eb64d3cf951e58d3e78b6a4d081c0bc21e8499cf98
  accessed_at: '2026-12-18T13:56:16.106917Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3389/fenvs.2022.905045
  locator: Tables 1 and 2, thickness (p. 4)
  summary: Crust thickness declined from 2.640 mm at 0.5 mm/min to 2.284 mm at 2.5
    mm/min. The endpoint groups have different significance letters. The linear fit
    across all five treatments had R² = 0.8775 and P < 0.05.
  snapshot_sha256: a1f2017b23667d4478d419eb64d3cf951e58d3e78b6a4d081c0bc21e8499cf98
  accessed_at: '2026-12-18T13:56:16.106917Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.3389/fenvs.2022.905045
  locator: Methods and Figure 4 lower-left panel (pp. 4 and 6)
  summary: Dye travel at two locations supplied the velocity measurements during the
    common storm. The authors report average flow velocities 8–29% above the screened
    reference for the five antecedent-crust treatments. Figure 4 gives R² = 0.7944
    for the regression against the relative increase in crust bulk density.
  snapshot_sha256: a1f2017b23667d4478d419eb64d3cf951e58d3e78b6a4d081c0bc21e8499cf98
  accessed_at: '2026-12-18T13:56:16.106917Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.3389/fenvs.2022.905045
  locator: Equation 1, Figure 4 lower-right panel and adjoining Results (pp. 4 and
    6)
  summary: The authors calculated stream power from the specific weight of water,
    hydraulic radius, slope gradient and flow velocity. Figure 4 gives R² = 0.8276
    for the relation between percentage increases in bulk density and average stream
    power. The text gives a 15–70% increase in stream power. The lowest plotted central
    estimate in Figure 4 is about 23% and the highest about 70%.
  snapshot_sha256: a1f2017b23667d4478d419eb64d3cf951e58d3e78b6a4d081c0bc21e8499cf98
  accessed_at: '2026-12-18T13:56:16.106917Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/physical.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/ansai-rainfall-intensity-crust-density-and-sheet-flow/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/ansai-rainfall-intensity-crust-density-and-sheet-flow/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/ansai-rainfall-intensity-crust-density-and-sheet-flow/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Physical crust properties and sheet-flow response to antecedent rain
  outcome: concern
  summary: Simulated antecedent rain struck repacked Ansai silt loam at 0.5, 1.0,
    1.5, 2.0 or 2.5 mm/min on a 5° slope. Rain stopped at runoff onset. A separate
    0.5 mm/min treatment used a screen. Crust properties and subsequent runoff were
    measured on different plots. Table 1 reports bulk densities of 1.522, 1.528, 1.530,
    1.532 and 1.540 g/cm³ in intensity order. All five carry the same pairwise significance
    letter. The fitted slope across those treatments was positive (Table 2, R² = 0.9207,
    P < 0.05). The screened reference was 1.200 g/cm³. Crust thickness declined from
    2.640 mm at 0.5 mm/min to 2.284 mm at 2.5 mm/min. The endpoint groups have different
    significance letters. The linear fit across all five treatments had R² = 0.8775
    and P < 0.05. Dye travel at two locations supplied the velocity measurements during
    the common storm. The authors report average flow velocities 8–29% above the screened
    reference for the five antecedent-crust treatments. Figure 4 gives R² = 0.7944
    for the regression against the relative increase in crust bulk density. The authors
    calculated stream power from the specific weight of water, hydraulic radius, slope
    gradient and flow velocity. Figure 4 gives R² = 0.8276 for the relation between
    percentage increases in bulk density and average stream power. The text gives
    a 15–70% increase in stream power. The lowest plotted central estimate in Figure
    4 is about 23% and the highest about 70%.
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: ansai-rainfall-intensity-crust-density-and-sheet-flow
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The Ansai graph omits the five-intensity crust series and storm-average flow
    measurements
  description: The earlier graph covers the screened and unscreened comparison at
    one antecedent intensity. Tables 1–2 and Figure 4 report physical and hydraulic
    measurements over the wider series.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.e7812ea290
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the Ansai graph with the five-level rainfall series, its crust
    dimensions, measured velocity and calculated stream power.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the original three edges and all other graphs.
  - Distinguish the bulk density regression from the five pairwise significance letters.
  - Distinguish dye-based flow velocity from calculated stream power and record the
    plotted and textual ranges.
  target_ids:
  - habitatmech:GOLD.e7812ea290
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative study graph
limitations:
- Rain stopped at runoff onset. Treatment duration varied from 30.44 to 5.30 minutes.
  Density, duration and other crust properties varied together.
- The plotted increases are treatment averages relative to the screened reference.
  Property measurements and runoff observations came from separate plots.
- The Figure 3 velocity curves generally rise early in the trial, while the Results
  describe an early decrease. The graph represents storm-average differences.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T050457Z-ansai-physical-soil-crust-rainfall
  relationship: follows_up
```
