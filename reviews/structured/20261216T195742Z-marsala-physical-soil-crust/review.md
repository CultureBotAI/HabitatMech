# Rainfall-associated surface crusting and soil water entry in a Marsala vineyard

- Review: 20261216T195742Z-marsala-physical-soil-crust
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T19:55:38.472242Z
- Finished UTC: 2026-12-16T19:57:42.391378Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A physical crust developed between vine rows after September rainfall. Field ring tests showed that fitted saturated hydraulic conductivity fell between the rows on the crusted visit and increased by the next summer survey after tillage. Conductivity along the vine rows varied less across the three visits.

## Scope And Provenance

Natural soil crust and field-measured water entry in one Marsala vineyard.

Selection: The GOLD attestation gold.ecosystem:7687 names physical soil crust under Environmental &gt; Terrestrial &gt; Soil &gt; Soil crust &gt; Physical. A thin surface seal visible on bare vineyard soil after natural rainfall fits the native definition. The study concerns the physical soil surface and its hydraulics.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1bcfcb56b8720fa6419bdaa22aa8d52b1403a636.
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

### Water entry through a natural vineyard surface crust

evidence: supported. Targets: habitatmech:GOLD.e7812ea290.

At one Marsala vineyard in western Sicily, 55 mm of rain fell between the 3 and 25 September 2015 surveys while the soil remained untilled. On 25 September a weak surface crust about 4 mm thick was visible between the vine rows. Along the rows the investigators observed no such crust. The intervening total included 44.6 mm on 9 September. Seven single-ring infiltration tests were performed along rows and seven between rows on each visit to the same 100 m² vineyard area. For each test the investigators timed the entry of successive known water volumes into the soil. They fitted the BEST-slope model to field infiltration data to estimate hydraulic properties of each soil profile, including the surface layer. Between rows, geometric mean fitted saturated hydraulic conductivity was 229.5, 129.3 and 192.5 mm/h on 3 and 25 September 2015 and 7 July 2016, respectively. The middle value, when crust was present, differed from both others (Tukey P &lt; 0.05). Along-row means were 223.6, 212.4 and 199.2 mm/h and shared one Tukey group. The July measurements followed ordinary tillage. Mean fitted sorptivity between rows was 113.5, 84.3 and 91.2 mm h⁻¹ᐟ² across the same three visits. Along rows it was 114.3, 94.4 and 99.3 mm h⁻¹ᐟ². Both positions had lower values on the two later dates than on 3 September (Tukey P &lt; 0.05 within position). The between-row decline therefore does not isolate a crust effect.

## Findings

### F1: Measured water entry through a natural vineyard crust adds an independent field comparison

minor / open / confirmed; issue key: marsala-physical-soil-crust.

At one Marsala vineyard in western Sicily, 55 mm of rain fell between the 3 and 25 September 2015 surveys while the soil remained untilled. On 25 September a weak surface crust about 4 mm thick was visible between the vine rows. Along the rows the investigators observed no such crust. The intervening total included 44.6 mm on 9 September. Seven single-ring infiltration tests were performed along rows and seven between rows on each visit to the same 100 m² vineyard area. For each test the investigators timed the entry of successive known water volumes into the soil. They fitted the BEST-slope model to field infiltration data to estimate hydraulic properties of each soil profile, including the surface layer. Between rows, geometric mean fitted saturated hydraulic conductivity was 229.5, 129.3 and 192.5 mm/h on 3 and 25 September 2015 and 7 July 2016, respectively. The middle value, when crust was present, differed from both others (Tukey P &lt; 0.05). Along-row means were 223.6, 212.4 and 199.2 mm/h and shared one Tukey group. The July measurements followed ordinary tillage. Mean fitted sorptivity between rows was 113.5, 84.3 and 91.2 mm h⁻¹ᐟ² across the same three visits. Along rows it was 114.3, 94.4 and 99.3 mm h⁻¹ᐟ². Both positions had lower values on the two later dates than on 3 September (Tukey P &lt; 0.05 within position). The between-row decline therefore does not isolate a crust effect.

## Recommended Actions And Acceptance Checks

### ACT1

Append the natural Marsala vineyard crust observations and hydraulic estimates from in situ ring tests.

- Match the physical surface seal in Fig. 2 and field methods to the native definition.
- Verify Table 3 position-specific estimates, units, dates, tests, and sampling units against the original.
- Compare both earlier graph IDs and history bytes before and after isolated regeneration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/physical.yaml; Native identity and source attestation | supports | The GOLD attestation gold.ecosystem:7687 names physical soil crust under Environmental &gt; Terrestrial &gt; Soil &gt; Soil crust &gt; Physical. A thin surface seal visible on bare vineyard soil after natural rainfall fits the native definition. The study concerns the physical soil surface and its hydraulics. |
| E2 | https://doi.org/10.2478/johh-2018-0023; Methods, Soil sampling, pp. 192–193 and Fig. 2. September field observations. | supports | At one Marsala vineyard in western Sicily, 55 mm of rain fell between the 3 and 25 September 2015 surveys while the soil remained untilled. On 25 September a weak surface crust about 4 mm thick was visible between the vine rows. Along the rows the investigators observed no such crust. The intervening total included 44.6 mm on 9 September. |
| E3 | https://doi.org/10.2478/johh-2018-0023; Methods, Water infiltration experiments and Estimating soil hydraulic properties, pp. 193–194. Fig. 4b,c distinguishes the observed curve. | supports | Seven single-ring infiltration tests were performed along rows and seven between rows on each visit to the same 100 m² vineyard area. For each test the investigators timed the entry of successive known water volumes into the soil. They fitted the BEST-slope model to field infiltration data to estimate hydraulic properties of each soil profile, including the surface layer. |
| E4 | https://doi.org/10.2478/johh-2018-0023; Table 3, pp. 195–196. Geometric mean fitted saturated hydraulic conductivity, seven runs per position and date. | supports | Between rows, geometric mean fitted saturated hydraulic conductivity was 229.5, 129.3 and 192.5 mm/h on 3 and 25 September 2015 and 7 July 2016, respectively. The middle value, when crust was present, differed from both others (Tukey P &lt; 0.05). Along-row means were 223.6, 212.4 and 199.2 mm/h and shared one Tukey group. The July measurements followed ordinary tillage. |
| E5 | https://doi.org/10.2478/johh-2018-0023; Table 3. Soil sorptivity means and within-position Tukey groups across the three visits. | supports | Mean fitted sorptivity between rows was 113.5, 84.3 and 91.2 mm h⁻¹ᐟ² across the same three visits. Along rows it was 114.3, 94.4 and 99.3 mm h⁻¹ᐟ². Both positions had lower values on the two later dates than on 3 September (Tukey P &lt; 0.05 within position). The between-row decline therefore does not isolate a crust effect. |

## Limits And Additional Notes

- Seven ring runs per position per date were spatial subsamples of one vineyard. Rows and inter-rows were existing locations. Rainfall, initial soil moisture, canopy shelter and tillage history varied with date or position. No independently assigned crust or rainfall treatments were reported.
- The 55 mm is cumulative rain between the first two field campaigns, with 44.6 mm on 9 September including a 29 mm morning event. The observed field seal was restricted to the inter-row surface in the second campaign.
- Table 3 reports fitted profile parameters from the in situ timed infiltration measurements. Figure 4 compares experimental cumulative infiltration with numerical simulations, including a crust-only conductivity parameter near 133.2 mm/h. Crust-only flow and whole-field runoff were not measured separately.
- Table 3 uppercase Tukey letters compare dates within position, while lowercase letters compare positions on a date with a two-tailed t test. The ratio 212.4/129.3 (1.64) is a simultaneous row/inter-row comparison on 25 September. The across-date inter-row ratio is 229.5/129.3 (1.77).
- The two prior graphs remain intact. The December applied Cantón record resolved the source-citation finding. The later aggregate review 20261216T064045Z-eight-soil-study-outcomes reports the Ansai action resolved on the principal. This new study does not re-open those findings.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T195742Z-marsala-physical-soil-crust
kind: record
repository: CultureBotAI/HabitatMech
title: Rainfall-associated surface crusting and soil water entry in a Marsala vineyard
started_at: '2026-12-16T19:55:38.472242Z'
finished_at: '2026-12-16T19:57:42.391378Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary field observations, statistical tests, model
    and numerical validation. Checked an independent Table 3 readback and audited
    both existing studies for their actual compartments and measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A physical crust developed between vine rows after September rainfall. Field
  ring tests showed that fitted saturated hydraulic conductivity fell between the
  rows on the crusted visit and increased by the next summer survey after tillage.
  Conductivity along the vine rows varied less across the three visits.
source:
  git_revision: 1bcfcb56b8720fa6419bdaa22aa8d52b1403a636
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/physical.yaml
    sha256: d720644db2f229917e740d196b47f466c8a67b3a95e8c89f7f7a7111cda4fac7
    role: target
  - path: reviews/structured/20261211T015637Z-physical-soil-crust-removal-audit/review.yaml
    sha256: 589d89edbed4b96ca7f70f105088f23144e6705c90906d5904058072d5421dab
    role: context
  - path: reviews/structured/20261211T022405Z-physical-soil-crust-applied-removal/review.yaml
    sha256: 60edeca3576e794c7cfb872b8b88a5d013539f55ccc5af7687ae9a05298007a9
    role: context
  - path: reviews/structured/20261216T050457Z-ansai-physical-soil-crust-rainfall/review.yaml
    sha256: a7b5e4f28232fb10369acf112f4babc7d753cdebb12d24b35a034ed78460f3a6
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
  description: Natural soil crust and field-measured water entry in one Marsala vineyard.
  selection: The GOLD attestation gold.ecosystem:7687 names physical soil crust under
    Environmental > Terrestrial > Soil > Soil crust > Physical. A thin surface seal
    visible on bare vineyard soil after natural rainfall fits the native definition.
    The study concerns the physical soil surface and its hydraulics.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e7812ea290
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/physical.yaml
  locator: Native identity and source attestation
  summary: The GOLD attestation gold.ecosystem:7687 names physical soil crust under
    Environmental > Terrestrial > Soil > Soil crust > Physical. A thin surface seal
    visible on bare vineyard soil after natural rainfall fits the native definition.
    The study concerns the physical soil surface and its hydraulics.
  snapshot_sha256: d720644db2f229917e740d196b47f466c8a67b3a95e8c89f7f7a7111cda4fac7
  accessed_at: '2026-12-16T19:57:42.391378Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2478/johh-2018-0023
  locator: Methods, Soil sampling, pp. 192–193 and Fig. 2. September field observations.
  summary: At one Marsala vineyard in western Sicily, 55 mm of rain fell between the
    3 and 25 September 2015 surveys while the soil remained untilled. On 25 September
    a weak surface crust about 4 mm thick was visible between the vine rows. Along
    the rows the investigators observed no such crust. The intervening total included
    44.6 mm on 9 September.
  snapshot_sha256: f47f985ba3e713c6b7555e8640120e9e3944424ce73deca99b075e39d96134a2
  accessed_at: '2026-12-16T19:57:42.391378Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2478/johh-2018-0023
  locator: Methods, Water infiltration experiments and Estimating soil hydraulic properties,
    pp. 193–194. Fig. 4b,c distinguishes the observed curve.
  summary: Seven single-ring infiltration tests were performed along rows and seven
    between rows on each visit to the same 100 m² vineyard area. For each test the
    investigators timed the entry of successive known water volumes into the soil.
    They fitted the BEST-slope model to field infiltration data to estimate hydraulic
    properties of each soil profile, including the surface layer.
  snapshot_sha256: f47f985ba3e713c6b7555e8640120e9e3944424ce73deca99b075e39d96134a2
  accessed_at: '2026-12-16T19:57:42.391378Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2478/johh-2018-0023
  locator: Table 3, pp. 195–196. Geometric mean fitted saturated hydraulic conductivity,
    seven runs per position and date.
  summary: Between rows, geometric mean fitted saturated hydraulic conductivity was
    229.5, 129.3 and 192.5 mm/h on 3 and 25 September 2015 and 7 July 2016, respectively.
    The middle value, when crust was present, differed from both others (Tukey P <
    0.05). Along-row means were 223.6, 212.4 and 199.2 mm/h and shared one Tukey group.
    The July measurements followed ordinary tillage.
  snapshot_sha256: f47f985ba3e713c6b7555e8640120e9e3944424ce73deca99b075e39d96134a2
  accessed_at: '2026-12-16T19:57:42.391378Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2478/johh-2018-0023
  locator: Table 3. Soil sorptivity means and within-position Tukey groups across
    the three visits.
  summary: Mean fitted sorptivity between rows was 113.5, 84.3 and 91.2 mm h⁻¹ᐟ² across
    the same three visits. Along rows it was 114.3, 94.4 and 99.3 mm h⁻¹ᐟ². Both positions
    had lower values on the two later dates than on 3 September (Tukey P < 0.05 within
    position). The between-row decline therefore does not isolate a crust effect.
  snapshot_sha256: f47f985ba3e713c6b7555e8640120e9e3944424ce73deca99b075e39d96134a2
  accessed_at: '2026-12-16T19:57:42.391378Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/marsala-physical-soil-crust/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/marsala-physical-soil-crust/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/marsala-physical-soil-crust/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water entry through a natural vineyard surface crust
  outcome: supported
  summary: At one Marsala vineyard in western Sicily, 55 mm of rain fell between the
    3 and 25 September 2015 surveys while the soil remained untilled. On 25 September
    a weak surface crust about 4 mm thick was visible between the vine rows. Along
    the rows the investigators observed no such crust. The intervening total included
    44.6 mm on 9 September. Seven single-ring infiltration tests were performed along
    rows and seven between rows on each visit to the same 100 m² vineyard area. For
    each test the investigators timed the entry of successive known water volumes
    into the soil. They fitted the BEST-slope model to field infiltration data to
    estimate hydraulic properties of each soil profile, including the surface layer.
    Between rows, geometric mean fitted saturated hydraulic conductivity was 229.5,
    129.3 and 192.5 mm/h on 3 and 25 September 2015 and 7 July 2016, respectively.
    The middle value, when crust was present, differed from both others (Tukey P <
    0.05). Along-row means were 223.6, 212.4 and 199.2 mm/h and shared one Tukey group.
    The July measurements followed ordinary tillage. Mean fitted sorptivity between
    rows was 113.5, 84.3 and 91.2 mm h⁻¹ᐟ² across the same three visits. Along rows
    it was 114.3, 94.4 and 99.3 mm h⁻¹ᐟ². Both positions had lower values on the two
    later dates than on 3 September (Tukey P < 0.05 within position). The between-row
    decline therefore does not isolate a crust effect.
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
  issue_key: marsala-physical-soil-crust
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Measured water entry through a natural vineyard crust adds an independent
    field comparison
  description: At one Marsala vineyard in western Sicily, 55 mm of rain fell between
    the 3 and 25 September 2015 surveys while the soil remained untilled. On 25 September
    a weak surface crust about 4 mm thick was visible between the vine rows. Along
    the rows the investigators observed no such crust. The intervening total included
    44.6 mm on 9 September. Seven single-ring infiltration tests were performed along
    rows and seven between rows on each visit to the same 100 m² vineyard area. For
    each test the investigators timed the entry of successive known water volumes
    into the soil. They fitted the BEST-slope model to field infiltration data to
    estimate hydraulic properties of each soil profile, including the surface layer.
    Between rows, geometric mean fitted saturated hydraulic conductivity was 229.5,
    129.3 and 192.5 mm/h on 3 and 25 September 2015 and 7 July 2016, respectively.
    The middle value, when crust was present, differed from both others (Tukey P <
    0.05). Along-row means were 223.6, 212.4 and 199.2 mm/h and shared one Tukey group.
    The July measurements followed ordinary tillage. Mean fitted sorptivity between
    rows was 113.5, 84.3 and 91.2 mm h⁻¹ᐟ² across the same three visits. Along rows
    it was 114.3, 94.4 and 99.3 mm h⁻¹ᐟ². Both positions had lower values on the two
    later dates than on 3 September (Tukey P < 0.05 within position). The between-row
    decline therefore does not isolate a crust effect.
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
  description: Append the natural Marsala vineyard crust observations and hydraulic
    estimates from in situ ring tests.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the physical surface seal in Fig. 2 and field methods to the native definition.
  - Verify Table 3 position-specific estimates, units, dates, tests, and sampling
    units against the original.
  - Compare both earlier graph IDs and history bytes before and after isolated regeneration.
  target_ids:
  - habitatmech:GOLD.e7812ea290
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative study graph
limitations:
- Seven ring runs per position per date were spatial subsamples of one vineyard. Rows
  and inter-rows were existing locations. Rainfall, initial soil moisture, canopy
  shelter and tillage history varied with date or position. No independently assigned
  crust or rainfall treatments were reported.
- The 55 mm is cumulative rain between the first two field campaigns, with 44.6 mm
  on 9 September including a 29 mm morning event. The observed field seal was restricted
  to the inter-row surface in the second campaign.
- Table 3 reports fitted profile parameters from the in situ timed infiltration measurements.
  Figure 4 compares experimental cumulative infiltration with numerical simulations,
  including a crust-only conductivity parameter near 133.2 mm/h. Crust-only flow and
  whole-field runoff were not measured separately.
- Table 3 uppercase Tukey letters compare dates within position, while lowercase letters
  compare positions on a date with a two-tailed t test. The ratio 212.4/129.3 (1.64)
  is a simultaneous row/inter-row comparison on 25 September. The across-date inter-row
  ratio is 229.5/129.3 (1.77).
- The two prior graphs remain intact. The December applied Cantón record resolved
  the source-citation finding. The later aggregate review 20261216T064045Z-eight-soil-study-outcomes
  reports the Ansai action resolved on the principal. This new study does not re-open
  those findings.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T050457Z-ansai-physical-soil-crust-rainfall
  relationship: The earlier Ansai study addresses an experimental rainfall simulation.
    The new Marsala study concerns natural field crusting in a different setting.
```
