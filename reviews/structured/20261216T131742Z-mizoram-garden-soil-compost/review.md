# Soil pH and available potassium after lemon-peel compost amendment in Mizoram garden soil

- Review: 20261216T131742Z-mizoram-garden-soil-compost
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:16:09.057828Z
- Finished UTC: 2026-12-16T13:17:42.097067Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the Mizoram polyhouse trial, garden soil mixed with lemon-peel compost had higher pH and more available potassium than the unamended control at day 270.

## Scope And Provenance

Soil pH and available potassium in the 0–15 cm garden soil and compost mixture under a polyhouse, compared with the unamended control.

Selection: Native ENVO:00002263, garden soil. Mizoram garden soil was the recipient of the compost amendment. The study reports measurements of the sampled soil in pits.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4805cde8a43c4c2b771f90ed96ad1885ac0a82a5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002263 | data/habitats/terrestrial/garden_soil.yaml | generated | garden soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002263 | The native validation passed. |
| overlay | passed | True | ENVO:00002263 | The native validation passed. |
| strict | passed | True | ENVO:00002263 | The native validation passed. |

## Scientific And Domain Assessments

### Soil chemistry after compost addition in the Mizoram polyhouse

evidence: supported. Targets: ENVO:00002263.

At Mizoram University, India, investigators removed garden soil, air-dried it, mixed it 1:1 by mass with lemon-peel compost and returned the mixture to 15-cm-deep pits inside a polyhouse. They compared the amended material with an unamended garden-soil plot through 270 days in 2019–2020. The Methods report three pits for each type of compost and describe one unamended control plot. All plots were watered as needed toward 30–35% moisture. Garden soil was sampled from 0–15 cm every 30 days. The three replicates reported per sample do not establish three independent control plots. The initial pH after mixing was 6.52 in the lemon-peel compost treatment and 5.45 in the control (Table 1). At day 270, pH was about 7.1 and 5.8, respectively (Figure 1). The pH measurements used a 1:2.5 suspension of fresh soil and water. At the initial assessment following mixing, available potassium was 203 mg/kg in the amended soil and 30 mg/kg in the unamended soil (Table 1). At day 270, the profiles read approximately 310 and 40 mg/kg, respectively (Figure 6). Table 2 reports a 703% excess over the same-day control. The authors measured available potassium by flame photometry.

## Findings

### F1: The Mizoram trial adds direct measurements of soil pH and available potassium after compost addition

minor / open / confirmed; issue key: mizoram-garden-soil-compost.

At Mizoram University, India, investigators removed garden soil, air-dried it, mixed it 1:1 by mass with lemon-peel compost and returned the mixture to 15-cm-deep pits inside a polyhouse. They compared the amended material with an unamended garden-soil plot through 270 days in 2019–2020. The Methods report three pits for each type of compost and describe one unamended control plot. All plots were watered as needed toward 30–35% moisture. Garden soil was sampled from 0–15 cm every 30 days. The three replicates reported per sample do not establish three independent control plots. The initial pH after mixing was 6.52 in the lemon-peel compost treatment and 5.45 in the control (Table 1). At day 270, pH was about 7.1 and 5.8, respectively (Figure 1). The pH measurements used a 1:2.5 suspension of fresh soil and water. At the initial assessment following mixing, available potassium was 203 mg/kg in the amended soil and 30 mg/kg in the unamended soil (Table 1). At day 270, the profiles read approximately 310 and 40 mg/kg, respectively (Figure 6). Table 2 reports a 703% excess over the same-day control. The authors measured available potassium by flame photometry.

## Recommended Actions And Acceptance Checks

### ACT1

Append the measured pH and available potassium comparison for Mizoram garden soil.

- Verify initial soil values against Table 1 and distinguish the baseline after mixing from unamended control material.
- Verify the day-270 pH and available potassium profiles and the denominator for the published potassium contrast.
- Retain the stated control-replication limitation, physical enclosure and sampling depth. Preserve both older graph and event blocks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/garden_soil.yaml; Native identity and source attestation | supports | Native ENVO:00002263, garden soil. Mizoram garden soil was the recipient of the compost amendment. The study reports measurements of the sampled soil in pits. |
| E2 | https://doi.org/10.32861/jac.84.293.298; Published article, pp. 293–294, §§2.1–2.2. Soil treatment, comparison, enclosure and sampling. | supports | At Mizoram University, India, investigators removed garden soil, air-dried it, mixed it 1:1 by mass with lemon-peel compost and returned the mixture to 15-cm-deep pits inside a polyhouse. They compared the amended material with an unamended garden-soil plot through 270 days in 2019–2020. The Methods report three pits for each type of compost and describe one unamended control plot. All plots were watered as needed toward 30–35% moisture. Garden soil was sampled from 0–15 cm every 30 days. The three replicates reported per sample do not establish three independent control plots. |
| E3 | https://doi.org/10.32861/jac.84.293.298; Table 1, initial soil characteristics after mixing; Table 2, day-270 K contrast; Figure 1, final pH. | supports | The initial pH after mixing was 6.52 in the lemon-peel compost treatment and 5.45 in the control (Table 1). At day 270, pH was about 7.1 and 5.8, respectively (Figure 1). The pH measurements used a 1:2.5 suspension of fresh soil and water. |
| E4 | https://doi.org/10.32861/jac.84.293.298; Figure 6, day-270 blue (LP) and purple (C) series; Table 1 and Table 2 on the preceding page. | supports | At the initial assessment following mixing, available potassium was 203 mg/kg in the amended soil and 30 mg/kg in the unamended soil (Table 1). At day 270, the profiles read approximately 310 and 40 mg/kg, respectively (Figure 6). Table 2 reports a 703% excess over the same-day control. The authors measured available potassium by flame photometry. |

## Limits And Additional Notes

- The paper calls the experiment a completely randomized block design, describes three pits for each compost, and describes the control in the singular. The number of independent control plots and allocation of blocks are unclear. Triplicates per sample and repeated monthly measurements are separate from experimental units.
- Initial tabulated soil values concern material after mixing. The final values are approximate readings from Figures 1 and 6. The figures do not define their error bars, and Table 2 does not identify a separate day-270 pairwise test.
- The response applies to garden soil mixed with compost at 1:1 by mass under a polyhouse. Soil pH and available potassium were observed directly. Cation release, nutrient mineralization, changes in carbon stocks, crop uptake and open-field application rates were not measured by this comparison.
- The 2022 three-author article studies amended garden soil. Its reference 9, DOI 10.1016/j.biteb.2021.100727, examines the production of compost from the feedstocks. The preprint and published article describe the same soil trial. Figures and tables here are from the journal version.
- The earlier Wisley trial studied garden-waste compost, phosphorus and bulk density. The Ntembeni graphs concern soil water under mulch. Both retain their own field settings and source evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T131742Z-mizoram-garden-soil-compost
kind: record
repository: CultureBotAI/HabitatMech
title: Soil pH and available potassium after lemon-peel compost amendment in Mizoram
  garden soil
started_at: '2026-12-16T13:16:09.057828Z'
finished_at: '2026-12-16T13:17:42.097067Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Inspected the original journal tables, plotted profiles and
    methods, checked native ownership and the two prior field graphs; kept the prior
    compost production paper separate.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the Mizoram polyhouse trial, garden soil mixed with lemon-peel compost
  had higher pH and more available potassium than the unamended control at day 270.
source:
  git_revision: 4805cde8a43c4c2b771f90ed96ad1885ac0a82a5
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/garden_soil.yaml
    sha256: 4bbf992ddc597b2c45f7deb8a558bbb26cf59ef791c44cca9cdd0620d1265fc6
    role: target
  - path: reviews/structured/20261216T041414Z-ntembeni-community-garden-soil-water/review.yaml
    sha256: 021a80948302dbecc2df3bc194c1d148a44b9566e78ec491aef5cdd8358d95fd
    role: context
targets:
- target_id: ENVO:00002263
  label: garden soil
  path: data/habitats/terrestrial/garden_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
scope:
  description: Soil pH and available potassium in the 0–15 cm garden soil and compost
    mixture under a polyhouse, compared with the unamended control.
  selection: Native ENVO:00002263, garden soil. Mizoram garden soil was the recipient
    of the compost amendment. The study reports measurements of the sampled soil in
    pits.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002263
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/garden_soil.yaml
  locator: Native identity and source attestation
  summary: Native ENVO:00002263, garden soil. Mizoram garden soil was the recipient
    of the compost amendment. The study reports measurements of the sampled soil in
    pits.
  snapshot_sha256: 4bbf992ddc597b2c45f7deb8a558bbb26cf59ef791c44cca9cdd0620d1265fc6
  accessed_at: '2026-12-16T13:17:42.097067Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.32861/jac.84.293.298
  locator: Published article, pp. 293–294, §§2.1–2.2. Soil treatment, comparison,
    enclosure and sampling.
  summary: At Mizoram University, India, investigators removed garden soil, air-dried
    it, mixed it 1:1 by mass with lemon-peel compost and returned the mixture to 15-cm-deep
    pits inside a polyhouse. They compared the amended material with an unamended
    garden-soil plot through 270 days in 2019–2020. The Methods report three pits
    for each type of compost and describe one unamended control plot. All plots were
    watered as needed toward 30–35% moisture. Garden soil was sampled from 0–15 cm
    every 30 days. The three replicates reported per sample do not establish three
    independent control plots.
  snapshot_sha256: 5b0441007aaa9d7d71f6315e5ee517c4bd9bbe55604eba6c4760beb5134f897b
  accessed_at: '2026-12-16T13:17:42.097067Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.32861/jac.84.293.298
  locator: Table 1, initial soil characteristics after mixing; Table 2, day-270 K
    contrast; Figure 1, final pH.
  summary: The initial pH after mixing was 6.52 in the lemon-peel compost treatment
    and 5.45 in the control (Table 1). At day 270, pH was about 7.1 and 5.8, respectively
    (Figure 1). The pH measurements used a 1:2.5 suspension of fresh soil and water.
  snapshot_sha256: ca03f145bd81a8c6eb5915b562cbfa0b6651321c34a30c23ae8e4a23b5085018
  accessed_at: '2026-12-16T13:17:42.097067Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.32861/jac.84.293.298
  locator: Figure 6, day-270 blue (LP) and purple (C) series; Table 1 and Table 2
    on the preceding page.
  summary: At the initial assessment following mixing, available potassium was 203
    mg/kg in the amended soil and 30 mg/kg in the unamended soil (Table 1). At day
    270, the profiles read approximately 310 and 40 mg/kg, respectively (Figure 6).
    Table 2 reports a 703% excess over the same-day control. The authors measured
    available potassium by flame photometry.
  snapshot_sha256: 973f90240b8842dde8416ebfdb6444d307b88351b0c1f67ca9955f36d60e0c37
  accessed_at: '2026-12-16T13:17:42.097067Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/mizoram-garden-soil-compost/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/mizoram-garden-soil-compost/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/mizoram-garden-soil-compost/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil chemistry after compost addition in the Mizoram polyhouse
  outcome: supported
  summary: At Mizoram University, India, investigators removed garden soil, air-dried
    it, mixed it 1:1 by mass with lemon-peel compost and returned the mixture to 15-cm-deep
    pits inside a polyhouse. They compared the amended material with an unamended
    garden-soil plot through 270 days in 2019–2020. The Methods report three pits
    for each type of compost and describe one unamended control plot. All plots were
    watered as needed toward 30–35% moisture. Garden soil was sampled from 0–15 cm
    every 30 days. The three replicates reported per sample do not establish three
    independent control plots. The initial pH after mixing was 6.52 in the lemon-peel
    compost treatment and 5.45 in the control (Table 1). At day 270, pH was about
    7.1 and 5.8, respectively (Figure 1). The pH measurements used a 1:2.5 suspension
    of fresh soil and water. At the initial assessment following mixing, available
    potassium was 203 mg/kg in the amended soil and 30 mg/kg in the unamended soil
    (Table 1). At day 270, the profiles read approximately 310 and 40 mg/kg, respectively
    (Figure 6). Table 2 reports a 703% excess over the same-day control. The authors
    measured available potassium by flame photometry.
  target_ids:
  - ENVO:00002263
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: mizoram-garden-soil-compost
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Mizoram trial adds direct measurements of soil pH and available potassium
    after compost addition
  description: At Mizoram University, India, investigators removed garden soil, air-dried
    it, mixed it 1:1 by mass with lemon-peel compost and returned the mixture to 15-cm-deep
    pits inside a polyhouse. They compared the amended material with an unamended
    garden-soil plot through 270 days in 2019–2020. The Methods report three pits
    for each type of compost and describe one unamended control plot. All plots were
    watered as needed toward 30–35% moisture. Garden soil was sampled from 0–15 cm
    every 30 days. The three replicates reported per sample do not establish three
    independent control plots. The initial pH after mixing was 6.52 in the lemon-peel
    compost treatment and 5.45 in the control (Table 1). At day 270, pH was about
    7.1 and 5.8, respectively (Figure 1). The pH measurements used a 1:2.5 suspension
    of fresh soil and water. At the initial assessment following mixing, available
    potassium was 203 mg/kg in the amended soil and 30 mg/kg in the unamended soil
    (Table 1). At day 270, the profiles read approximately 310 and 40 mg/kg, respectively
    (Figure 6). Table 2 reports a 703% excess over the same-day control. The authors
    measured available potassium by flame photometry.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002263
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the measured pH and available potassium comparison for Mizoram
    garden soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify initial soil values against Table 1 and distinguish the baseline after
    mixing from unamended control material.
  - Verify the day-270 pH and available potassium profiles and the denominator for
    the published potassium contrast.
  - Retain the stated control-replication limitation, physical enclosure and sampling
    depth. Preserve both older graph and event blocks.
  target_ids:
  - ENVO:00002263
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
limitations:
- The paper calls the experiment a completely randomized block design, describes three
  pits for each compost, and describes the control in the singular. The number of
  independent control plots and allocation of blocks are unclear. Triplicates per
  sample and repeated monthly measurements are separate from experimental units.
- Initial tabulated soil values concern material after mixing. The final values are
  approximate readings from Figures 1 and 6. The figures do not define their error
  bars, and Table 2 does not identify a separate day-270 pairwise test.
- The response applies to garden soil mixed with compost at 1:1 by mass under a polyhouse.
  Soil pH and available potassium were observed directly. Cation release, nutrient
  mineralization, changes in carbon stocks, crop uptake and open-field application
  rates were not measured by this comparison.
- The 2022 three-author article studies amended garden soil. Its reference 9, DOI
  10.1016/j.biteb.2021.100727, examines the production of compost from the feedstocks.
  The preprint and published article describe the same soil trial. Figures and tables
  here are from the journal version.
- The earlier Wisley trial studied garden-waste compost, phosphorus and bulk density.
  The Ntembeni graphs concern soil water under mulch. Both retain their own field
  settings and source evidence.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T041414Z-ntembeni-community-garden-soil-water
  relationship: The Ntembeni scientific review concerns mulch and soil water. The
    new soil chemistry comparison is a separate polyhouse experiment.
```
