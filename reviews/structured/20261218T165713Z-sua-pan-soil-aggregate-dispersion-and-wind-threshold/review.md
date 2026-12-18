# Aggregate dispersion and field dust observations at Sua Pan

- Review: 20261218T165713Z-sua-pan-soil-aggregate-dispersion-and-wind-threshold
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T16:55:51.356146Z
- Finished UTC: 2026-12-18T16:57:13.053989Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Wet dispersion of field-collected pan sediment yielded larger clay- and silt-sized mass fractions and smaller coarse-sand-sized fractions than dry dispersion. The investigators separately estimated wind-driven sediment flux from field observations.

## Scope And Provenance

Laboratory particle-size distributions of field-collected saline-pan sediment and a separate field-derived flux comparison.

Selection: Haustein and colleagues examined surface sediment and wind conditions at eleven stations on the dry, salt-crusted bed of Sua Pan, Botswana, from July to October 2011.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3b5999b701af695df91e20687147cabd39831463.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000279 | data/habitats/terrestrial/saline_pan.yaml | generated | saline pan |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000279 | The native validation passed. |
| overlay | passed | True | ENVO:00000279 | The native validation passed. |
| strict | passed | True | ENVO:00000279 | The native validation passed. |

## Scientific And Domain Assessments

### Aggregate dispersion and field dust observations at Sua Pan

evidence: supported. Targets: ENVO:00000279.

At eleven stations on the dry bed of Sua Pan, the authors sampled the salt crust where present (0–0.5 cm thick), loose material often found underneath (1–3 cm thick) and the underlying clay soil. For site distributions in Table 1 they substituted a non-emissive crust sample when loose material was unavailable at J11 or L5. All stations were on one pan. Laser sizing of minimally dispersed dry sediment retained aggregates. Wet, fully dispersed sizing increased the mass fraction in the 2–50 µm silt class from 8.8% to 72.7% at B7 and from 4.6% to 74.3% at D2. The 0–2 µm fraction at those sites changed from 0.0% to 10.1% and 13.9%, respectively. The published ALL row gives 12.8% dry and 67.8% wet for silt. Equal weighting of the eleven displayed station rows gives 12.23% and 69.32%. These operational size classes describe the sampled sediment. The same dry and wet measurements gave coarse-sand-sized fractions (500–1000 µm) of 54.5% and 0.1% by mass at B7 and 70.7% and 0.1% at D2. The published ALL row gives 39.1% dry and 0.4% wet. Equal weighting of the eleven displayed station rows gives 41.69% and 0.27%. The two preparations characterize aggregates and dispersed particles. The study did not identify clay mineral species from particle size. On 25 September 2011 (day 268), aerosol concentration and wind observations at J11 gave a positive estimate of vertical dust flux while the MB95 baseline model gave none. The estimate used fluctuations in shear velocity and the concentration difference between total particulate matter and the fraction below 2.5 µm. In a separate series, the authors estimated horizontal flux from particle impacts calibrated with sediment traps. The particle-size assays and the 98 field wind-tunnel tests did not directly measure either atmospheric mass flux.

## Findings

### F1: Saline pan lacks measured changes in sediment particle-size distribution under dispersion

minor / open / confirmed; issue key: sua-pan-soil-aggregate-dispersion-and-wind-threshold.

Wet dispersion of field-collected pan sediment yielded larger clay- and silt-sized mass fractions and smaller coarse-sand-sized fractions than dry dispersion. The investigators separately estimated wind-driven sediment flux from field observations.

## Recommended Actions And Acceptance Checks

### ACT1

Add the dry and wet sediment-size measurements and identify the separately estimated wind-driven dust flux.

- Confirm pan identity, site count and scope of crust substitutions.
- Reproduce the B7, D2 and grid-wide measured fractions for the two preparations.
- Separate the estimated atmospheric fluxes and box-model result from the particle-size measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/saline_pan.yaml; Saline pan native record, three exact source paths and two earlier study graphs | supports | Haustein and colleagues examined surface sediment and wind conditions at eleven stations on the dry, salt-crusted bed of Sua Pan, Botswana, from July to October 2011. |
| E2 | https://doi.org/10.5194/gmd-8-341-2015; Field campaign, section 2, Fig. 1 and Table 1 station footnote, pp. 342–344 | supports | At eleven stations on the dry bed of Sua Pan, the authors sampled the salt crust where present (0–0.5 cm thick), loose material often found underneath (1–3 cm thick) and the underlying clay soil. For site distributions in Table 1 they substituted a non-emissive crust sample when loose material was unavailable at J11 or L5. All stations were on one pan. |
| E3 | https://doi.org/10.5194/gmd-8-341-2015; Table 1, B7, D2 and ALL rows, clay and silt classes and wet and dry granulometry in section 2 | supports | Laser sizing of minimally dispersed dry sediment retained aggregates. Wet, fully dispersed sizing increased the mass fraction in the 2–50 µm silt class from 8.8% to 72.7% at B7 and from 4.6% to 74.3% at D2. The 0–2 µm fraction at those sites changed from 0.0% to 10.1% and 13.9%, respectively. The published ALL row gives 12.8% dry and 67.8% wet for silt. Equal weighting of the eleven displayed station rows gives 12.23% and 69.32%. These operational size classes describe the sampled sediment. |
| E4 | https://doi.org/10.5194/gmd-8-341-2015; Table 1, coarse sand columns, B7, D2 and ALL, with size bin limits in section 3 | supports | The same dry and wet measurements gave coarse-sand-sized fractions (500–1000 µm) of 54.5% and 0.1% by mass at B7 and 70.7% and 0.1% at D2. The published ALL row gives 39.1% dry and 0.4% wet. Equal weighting of the eleven displayed station rows gives 41.69% and 0.27%. The two preparations characterize aggregates and dispersed particles. The study did not identify clay mineral species from particle size. |
| E5 | https://doi.org/10.5194/gmd-8-341-2015; Figure 2i–j (station J11), section 4.1 and the field flux calculations in section 2, pp. 343–344, 348–349 | supports | On 25 September 2011 (day 268), aerosol concentration and wind observations at J11 gave a positive estimate of vertical dust flux while the MB95 baseline model gave none. The estimate used fluctuations in shear velocity and the concentration difference between total particulate matter and the fraction below 2.5 µm. In a separate series, the authors estimated horizontal flux from particle impacts calibrated with sediment traps. The particle-size assays and the 98 field wind-tunnel tests did not directly measure either atmospheric mass flux. |

## Limits And Additional Notes

- The eleven sites lie within one pan. The article does not explain why the ALL particle-size fractions differ from the equal-weight average of the printed station values. No treatment-specific variance or site-pair significance test accompanies Table 1.
- The salt crust and loose sediment are separate field materials. Table 1 identifies two sites where crust substituted for unavailable loose material. Differences between wet and dry dispersion include both the measurement medium and disruption of aggregates.
- The authors derived field fluxes from trap, particle counter, concentration and wind observations. The separate wind-tunnel threshold survey and box-model predictions have their own measurement bases.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T165713Z-sua-pan-soil-aggregate-dispersion-and-wind-threshold
kind: record
repository: CultureBotAI/HabitatMech
title: Aggregate dispersion and field dust observations at Sua Pan
started_at: '2026-12-18T16:55:51.356146Z'
finished_at: '2026-12-18T16:57:13.053989Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published original, examined Table 1 and the J11 observations
    in Figure 2 and verified the field and laboratory material with a second reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Wet dispersion of field-collected pan sediment yielded larger clay- and silt-sized
  mass fractions and smaller coarse-sand-sized fractions than dry dispersion. The
  investigators separately estimated wind-driven sediment flux from field observations.
source:
  git_revision: 3b5999b701af695df91e20687147cabd39831463
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/saline_pan.yaml
    sha256: fe5f3cf95ea21fd2174ea9d1eb9c1aeea62c4c0c90760fb9f355a59d45407173
    role: target
  - path: reviews/structured/20261216T155801Z-owens-lake-salt-pan-crust/review.yaml
    sha256: 36ab6b562aa69775ee61598801ff1dea7f7c4c7b1009121525467372876930b6
    role: context
targets:
- target_id: ENVO:00000279
  label: saline pan
  path: data/habitats/terrestrial/saline_pan.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
scope:
  description: Laboratory particle-size distributions of field-collected saline-pan
    sediment and a separate field-derived flux comparison.
  selection: Haustein and colleagues examined surface sediment and wind conditions
    at eleven stations on the dry, salt-crusted bed of Sua Pan, Botswana, from July
    to October 2011.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000279
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/saline_pan.yaml
  locator: Saline pan native record, three exact source paths and two earlier study
    graphs
  summary: Haustein and colleagues examined surface sediment and wind conditions at
    eleven stations on the dry, salt-crusted bed of Sua Pan, Botswana, from July to
    October 2011.
  snapshot_sha256: fe5f3cf95ea21fd2174ea9d1eb9c1aeea62c4c0c90760fb9f355a59d45407173
  accessed_at: '2026-12-18T16:57:13.053989Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/gmd-8-341-2015
  locator: Field campaign, section 2, Fig. 1 and Table 1 station footnote, pp. 342–344
  summary: At eleven stations on the dry bed of Sua Pan, the authors sampled the salt
    crust where present (0–0.5 cm thick), loose material often found underneath (1–3
    cm thick) and the underlying clay soil. For site distributions in Table 1 they
    substituted a non-emissive crust sample when loose material was unavailable at
    J11 or L5. All stations were on one pan.
  snapshot_sha256: 0679d45e1b09155c8f43306d510c461840fee41d6c64ed574eccf203b6697a3d
  accessed_at: '2026-12-18T16:57:13.053989Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/gmd-8-341-2015
  locator: Table 1, B7, D2 and ALL rows, clay and silt classes and wet and dry granulometry
    in section 2
  summary: Laser sizing of minimally dispersed dry sediment retained aggregates. Wet,
    fully dispersed sizing increased the mass fraction in the 2–50 µm silt class from
    8.8% to 72.7% at B7 and from 4.6% to 74.3% at D2. The 0–2 µm fraction at those
    sites changed from 0.0% to 10.1% and 13.9%, respectively. The published ALL row
    gives 12.8% dry and 67.8% wet for silt. Equal weighting of the eleven displayed
    station rows gives 12.23% and 69.32%. These operational size classes describe
    the sampled sediment.
  snapshot_sha256: 0679d45e1b09155c8f43306d510c461840fee41d6c64ed574eccf203b6697a3d
  accessed_at: '2026-12-18T16:57:13.053989Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/gmd-8-341-2015
  locator: Table 1, coarse sand columns, B7, D2 and ALL, with size bin limits in section
    3
  summary: The same dry and wet measurements gave coarse-sand-sized fractions (500–1000
    µm) of 54.5% and 0.1% by mass at B7 and 70.7% and 0.1% at D2. The published ALL
    row gives 39.1% dry and 0.4% wet. Equal weighting of the eleven displayed station
    rows gives 41.69% and 0.27%. The two preparations characterize aggregates and
    dispersed particles. The study did not identify clay mineral species from particle
    size.
  snapshot_sha256: 0679d45e1b09155c8f43306d510c461840fee41d6c64ed574eccf203b6697a3d
  accessed_at: '2026-12-18T16:57:13.053989Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5194/gmd-8-341-2015
  locator: Figure 2i–j (station J11), section 4.1 and the field flux calculations
    in section 2, pp. 343–344, 348–349
  summary: On 25 September 2011 (day 268), aerosol concentration and wind observations
    at J11 gave a positive estimate of vertical dust flux while the MB95 baseline
    model gave none. The estimate used fluctuations in shear velocity and the concentration
    difference between total particulate matter and the fraction below 2.5 µm. In
    a separate series, the authors estimated horizontal flux from particle impacts
    calibrated with sediment traps. The particle-size assays and the 98 field wind-tunnel
    tests did not directly measure either atmospheric mass flux.
  snapshot_sha256: 0679d45e1b09155c8f43306d510c461840fee41d6c64ed574eccf203b6697a3d
  accessed_at: '2026-12-18T16:57:13.053989Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/saline_pan.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/sua-pan-soil-aggregate-dispersion-and-wind-threshold/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/sua-pan-soil-aggregate-dispersion-and-wind-threshold/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/sua-pan-soil-aggregate-dispersion-and-wind-threshold/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Aggregate dispersion and field dust observations at Sua Pan
  outcome: supported
  summary: At eleven stations on the dry bed of Sua Pan, the authors sampled the salt
    crust where present (0–0.5 cm thick), loose material often found underneath (1–3
    cm thick) and the underlying clay soil. For site distributions in Table 1 they
    substituted a non-emissive crust sample when loose material was unavailable at
    J11 or L5. All stations were on one pan. Laser sizing of minimally dispersed dry
    sediment retained aggregates. Wet, fully dispersed sizing increased the mass fraction
    in the 2–50 µm silt class from 8.8% to 72.7% at B7 and from 4.6% to 74.3% at D2.
    The 0–2 µm fraction at those sites changed from 0.0% to 10.1% and 13.9%, respectively.
    The published ALL row gives 12.8% dry and 67.8% wet for silt. Equal weighting
    of the eleven displayed station rows gives 12.23% and 69.32%. These operational
    size classes describe the sampled sediment. The same dry and wet measurements
    gave coarse-sand-sized fractions (500–1000 µm) of 54.5% and 0.1% by mass at B7
    and 70.7% and 0.1% at D2. The published ALL row gives 39.1% dry and 0.4% wet.
    Equal weighting of the eleven displayed station rows gives 41.69% and 0.27%. The
    two preparations characterize aggregates and dispersed particles. The study did
    not identify clay mineral species from particle size. On 25 September 2011 (day
    268), aerosol concentration and wind observations at J11 gave a positive estimate
    of vertical dust flux while the MB95 baseline model gave none. The estimate used
    fluctuations in shear velocity and the concentration difference between total
    particulate matter and the fraction below 2.5 µm. In a separate series, the authors
    estimated horizontal flux from particle impacts calibrated with sediment traps.
    The particle-size assays and the 98 field wind-tunnel tests did not directly measure
    either atmospheric mass flux.
  target_ids:
  - ENVO:00000279
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: sua-pan-soil-aggregate-dispersion-and-wind-threshold
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Saline pan lacks measured changes in sediment particle-size distribution
    under dispersion
  description: Wet dispersion of field-collected pan sediment yielded larger clay-
    and silt-sized mass fractions and smaller coarse-sand-sized fractions than dry
    dispersion. The investigators separately estimated wind-driven sediment flux from
    field observations.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00000279
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the dry and wet sediment-size measurements and identify the separately
    estimated wind-driven dust flux.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm pan identity, site count and scope of crust substitutions.
  - Reproduce the B7, D2 and grid-wide measured fractions for the two preparations.
  - Separate the estimated atmospheric fluxes and box-model result from the particle-size
    measurements.
  target_ids:
  - ENVO:00000279
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
limitations:
- The eleven sites lie within one pan. The article does not explain why the ALL particle-size
  fractions differ from the equal-weight average of the printed station values. No
  treatment-specific variance or site-pair significance test accompanies Table 1.
- The salt crust and loose sediment are separate field materials. Table 1 identifies
  two sites where crust substituted for unavailable loose material. Differences between
  wet and dry dispersion include both the measurement medium and disruption of aggregates.
- The authors derived field fluxes from trap, particle counter, concentration and
  wind observations. The separate wind-tunnel threshold survey and box-model predictions
  have their own measurement bases.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T155801Z-owens-lake-salt-pan-crust
  relationship: Owens Lake documented ridge regrowth. The independent Sua Pan field
    study compared sediment particle sizes after dispersion and estimated aeolian
    transport.
```
