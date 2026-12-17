# Freshwater marsh soil nutrients three decades after drawdown at Oostvaardersplassen

- Review: 20261217T021410Z-oostvaardersplassen-wetland-soil-drawdown
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T02:11:51.659354Z
- Finished UTC: 2026-12-17T02:14:10.510965Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In November 2021, marsh soils in the western sector of Oostvaardersplassen had lower extractable ammonium and potassium than soils in the eastern sector. Only the western area had undergone the managed 1987–1991 drawdown. The comparison spans two depths and one area per history. The nitrate comparison was inconclusive.

## Scope And Provenance

Soil nutrient extracts in the 0–10 and 20–30 cm intervals of two sectors of the Oostvaardersplassen freshwater marsh.

Selection: The native GOLD path identifies soil in freshwater wetlands. The original documents a rain-fed freshwater marsh and a distinct solid soil sample from each sampling location and depth.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ded56a41428c74c58c4fd0187cbb1776be8c0e38.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fc35741739 | data/habitats/aquatic/soil__b5a2e0b1.yaml | generated | freshwater wetland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.fc35741739 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.fc35741739 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.fc35741739 | The native validation passed. |

## Scientific And Domain Assessments

### Soil ammonium, potassium and nitrate in two sectors with contrasting histories of water-level management

evidence: supported. Targets: habitatmech:GOLD.fc35741739.

In the rain-fed Oostvaardersplassen freshwater marsh, a low dike separated the western area drawn down from 1987 to 1991 from the eastern comparison area. In November 2021, two transects per area each supplied five sampling positions in duplicate. The authors analyzed the 0–10 and 20–30 cm soil intervals. The two histories each occurred in one part of the same marsh. Soil-extractable ammonium averaged 1,560 ± 1,594 µmol/L fresh soil in the western area with a drawdown history and 3,467 ± 2,924 µmol/L fresh soil in the eastern area. Table S4 reports means ± SD across the sampled depths and locations and a mixed-model P &lt; 0.001. Potassium in the analyzed soil fraction averaged 7,648 ± 2,905 µmol/L fresh soil in the former drawdown area and 12,324 ± 6,028 µmol/L fresh soil in the comparison area (mean ± SD, Table S4, P = 0.002). Soil-extractable nitrate averaged 59.7 ± 110.6 µmol/L fresh soil in the former drawdown area and 63.8 ± 278.0 µmol/L fresh soil in the comparison area (mean ± SD). The reported drawdown-history comparison gave P = 0.131.

## Findings

### F1: Freshwater wetland soil lacks the field comparison of soil nutrients by historical drawdown at Oostvaardersplassen

minor / open / confirmed; issue key: oostvaardersplassen-wetland-soil-drawdown.

In the rain-fed Oostvaardersplassen freshwater marsh, a low dike separated the western area drawn down from 1987 to 1991 from the eastern comparison area. In November 2021, two transects per area each supplied five sampling positions in duplicate. The authors analyzed the 0–10 and 20–30 cm soil intervals. The two histories each occurred in one part of the same marsh. Soil-extractable ammonium averaged 1,560 ± 1,594 µmol/L fresh soil in the western area with a drawdown history and 3,467 ± 2,924 µmol/L fresh soil in the eastern area. Table S4 reports means ± SD across the sampled depths and locations and a mixed-model P &lt; 0.001. Potassium in the analyzed soil fraction averaged 7,648 ± 2,905 µmol/L fresh soil in the former drawdown area and 12,324 ± 6,028 µmol/L fresh soil in the comparison area (mean ± SD, Table S4, P = 0.002). Soil-extractable nitrate averaged 59.7 ± 110.6 µmol/L fresh soil in the former drawdown area and 63.8 ± 278.0 µmol/L fresh soil in the comparison area (mean ± SD). The reported drawdown-history comparison gave P = 0.131.

## Recommended Actions And Acceptance Checks

### ACT1

Append the November 2021 site comparison with both soil intervals, the two areas and the exact Table S4 measurements.

- Keep the two previous native graphs, history, identity, mapping and the one GOLD organism assertion intact.
- Check fresh-soil units, sampling dates, depths, area versus within-area replication, variability and all three mixed-model results.
- Regenerate the native owner, compare it with the projected record and run closed-schema, graph, evidence and history validation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/soil__b5a2e0b1.yaml; Native identity and source attestation | supports | The native GOLD path identifies soil in freshwater wetlands. The original documents a rain-fed freshwater marsh and a distinct solid soil sample from each sampling location and depth. |
| E2 | https://doi.org/10.1016/j.scitotenv.2024.172531; §§2.1, 2.2.2.2 and 2.3.1.2; Fig. 1D; field chemistry transects | supports | In the rain-fed Oostvaardersplassen freshwater marsh, a low dike separated the western area drawn down from 1987 to 1991 from the eastern comparison area. In November 2021, two transects per area each supplied five sampling positions in duplicate. The authors analyzed the 0–10 and 20–30 cm soil intervals. The two histories each occurred in one part of the same marsh. |
| E3 | https://doi.org/10.1016/j.scitotenv.2024.172531; Supplementary Table S4, Ammonium; original §3.1.2 | supports | Soil-extractable ammonium averaged 1,560 ± 1,594 µmol/L fresh soil in the western area with a drawdown history and 3,467 ± 2,924 µmol/L fresh soil in the eastern area. Table S4 reports means ± SD across the sampled depths and locations and a mixed-model P &lt; 0.001. |
| E4 | https://doi.org/10.1016/j.scitotenv.2024.172531; Supplementary Table S4, Potassium; original §3.1.2 | supports | Potassium in the analyzed soil fraction averaged 7,648 ± 2,905 µmol/L fresh soil in the former drawdown area and 12,324 ± 6,028 µmol/L fresh soil in the comparison area (mean ± SD, Table S4, P = 0.002). |
| E5 | https://doi.org/10.1016/j.scitotenv.2024.172531; Supplementary Table S4, Nitrate; original §3.1.2 | supports | Soil-extractable nitrate averaged 59.7 ± 110.6 µmol/L fresh soil in the former drawdown area and 63.8 ± 278.0 µmol/L fresh soil in the comparison area (mean ± SD). The reported drawdown-history comparison gave P = 0.131. |
| E6 | https://doi.org/10.5061/dryad.z08kprrnc; Methods, study site and field soil sampling for Part 2.2 | supports | Rainwater supplied the freshwater marsh. Two of the four transects were in each historical management area. Samples were collected for soil chemistry separately from porewater. |

## Limits And Additional Notes

- Each historical water regime belonged to one area in the same marsh. Repeated positions and soil depths characterize spatial variation within areas. This cross-sectional survey cannot separate the previous drawdown from other differences between the western and eastern marsh areas.
- The values are per litre of fresh soil and combine sampled depths. Extractable ammonium and nitrate were measured after a sodium chloride extraction of fresh soil. Soil potassium is reported for the analyzed soil fraction. The study also measured porewater solutes using separate cores.
- The nutrition transects were sampled in November 2021. The November 2020 core manipulation and the June 2021 seed-bank sampling have different designs and sample sizes. No extra field replication is inferred from either.
- The rainfall-fed marsh developed on former marine sediments in the polder after the freshwater IJsselmeer formed. The historical GOLD organism assertion supplies an independent source context.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T021410Z-oostvaardersplassen-wetland-soil-drawdown
kind: record
repository: CultureBotAI/HabitatMech
title: Freshwater marsh soil nutrients three decades after drawdown at Oostvaardersplassen
started_at: '2026-12-17T02:11:51.659354Z'
finished_at: '2026-12-17T02:14:10.510965Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original field design and outcomes, verified exact
    means, SD, units and statistical comparisons against three cells in the publisher’s
    supplementary Table S4, and checked the deposited archive’s field methods and
    file inventory. A second curator independently reviewed dates, units, sample design
    and rounded original outcomes.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In November 2021, marsh soils in the western sector of Oostvaardersplassen
  had lower extractable ammonium and potassium than soils in the eastern sector. Only
  the western area had undergone the managed 1987–1991 drawdown. The comparison spans
  two depths and one area per history. The nitrate comparison was inconclusive.
source:
  git_revision: ded56a41428c74c58c4fd0187cbb1776be8c0e38
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/soil__b5a2e0b1.yaml
    sha256: 659c665e3e3901964cb2d388e44f9db4a64ebf7f098d8d2004f8cfd311343c69
    role: target
  - path: reviews/structured/20261216T005519Z-everglades-wetland-soil-phosphorus/review.yaml
    sha256: b88a03f1e994f08983693709c1e156d75288b2b1f2cd48f16d4edbae984275d9
    role: context
targets:
- target_id: habitatmech:GOLD.fc35741739
  label: freshwater wetland soil
  path: data/habitats/aquatic/soil__b5a2e0b1.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
    role: Authoritative study graph
scope:
  description: Soil nutrient extracts in the 0–10 and 20–30 cm intervals of two sectors
    of the Oostvaardersplassen freshwater marsh.
  selection: The native GOLD path identifies soil in freshwater wetlands. The original
    documents a rain-fed freshwater marsh and a distinct solid soil sample from each
    sampling location and depth.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fc35741739
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/soil__b5a2e0b1.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path identifies soil in freshwater wetlands. The original
    documents a rain-fed freshwater marsh and a distinct solid soil sample from each
    sampling location and depth.
  snapshot_sha256: 659c665e3e3901964cb2d388e44f9db4a64ebf7f098d8d2004f8cfd311343c69
  accessed_at: '2026-12-17T02:14:10.510965Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2024.172531
  locator: §§2.1, 2.2.2.2 and 2.3.1.2; Fig. 1D; field chemistry transects
  summary: In the rain-fed Oostvaardersplassen freshwater marsh, a low dike separated
    the western area drawn down from 1987 to 1991 from the eastern comparison area.
    In November 2021, two transects per area each supplied five sampling positions
    in duplicate. The authors analyzed the 0–10 and 20–30 cm soil intervals. The two
    histories each occurred in one part of the same marsh.
  snapshot_sha256: 3e063bc844b6fafac27906a5737abbc13acbb24a71deb02886ffc8670b37e8d8
  accessed_at: '2026-12-17T02:14:10.510965Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2024.172531
  locator: Supplementary Table S4, Ammonium; original §3.1.2
  summary: Soil-extractable ammonium averaged 1,560 ± 1,594 µmol/L fresh soil in the
    western area with a drawdown history and 3,467 ± 2,924 µmol/L fresh soil in the
    eastern area. Table S4 reports means ± SD across the sampled depths and locations
    and a mixed-model P < 0.001.
  snapshot_sha256: 64f440c269f87f381e2f9cef30ce611f67f261f626758d17d56cde010748f5bb
  accessed_at: '2026-12-17T02:14:10.510965Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2024.172531
  locator: Supplementary Table S4, Potassium; original §3.1.2
  summary: Potassium in the analyzed soil fraction averaged 7,648 ± 2,905 µmol/L fresh
    soil in the former drawdown area and 12,324 ± 6,028 µmol/L fresh soil in the comparison
    area (mean ± SD, Table S4, P = 0.002).
  snapshot_sha256: 64f440c269f87f381e2f9cef30ce611f67f261f626758d17d56cde010748f5bb
  accessed_at: '2026-12-17T02:14:10.510965Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2024.172531
  locator: Supplementary Table S4, Nitrate; original §3.1.2
  summary: Soil-extractable nitrate averaged 59.7 ± 110.6 µmol/L fresh soil in the
    former drawdown area and 63.8 ± 278.0 µmol/L fresh soil in the comparison area
    (mean ± SD). The reported drawdown-history comparison gave P = 0.131.
  snapshot_sha256: 64f440c269f87f381e2f9cef30ce611f67f261f626758d17d56cde010748f5bb
  accessed_at: '2026-12-17T02:14:10.510965Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.5061/dryad.z08kprrnc
  locator: Methods, study site and field soil sampling for Part 2.2
  summary: Rainwater supplied the freshwater marsh. Two of the four transects were
    in each historical management area. Samples were collected for soil chemistry
    separately from porewater.
  snapshot_sha256: 2fb0d574f9ed899aa2b193e5afd678236422c51aec0f52e2899fc93c8d1b03ba
  accessed_at: '2026-12-17T02:14:10.510965Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/soil__b5a2e0b1.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fc35741739
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/oostvaardersplassen-wetland-soil-drawdown/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fc35741739
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/oostvaardersplassen-wetland-soil-drawdown/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/oostvaardersplassen-wetland-soil-drawdown/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fc35741739
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil ammonium, potassium and nitrate in two sectors with contrasting histories
    of water-level management
  outcome: supported
  summary: In the rain-fed Oostvaardersplassen freshwater marsh, a low dike separated
    the western area drawn down from 1987 to 1991 from the eastern comparison area.
    In November 2021, two transects per area each supplied five sampling positions
    in duplicate. The authors analyzed the 0–10 and 20–30 cm soil intervals. The two
    histories each occurred in one part of the same marsh. Soil-extractable ammonium
    averaged 1,560 ± 1,594 µmol/L fresh soil in the western area with a drawdown history
    and 3,467 ± 2,924 µmol/L fresh soil in the eastern area. Table S4 reports means
    ± SD across the sampled depths and locations and a mixed-model P < 0.001. Potassium
    in the analyzed soil fraction averaged 7,648 ± 2,905 µmol/L fresh soil in the
    former drawdown area and 12,324 ± 6,028 µmol/L fresh soil in the comparison area
    (mean ± SD, Table S4, P = 0.002). Soil-extractable nitrate averaged 59.7 ± 110.6
    µmol/L fresh soil in the former drawdown area and 63.8 ± 278.0 µmol/L fresh soil
    in the comparison area (mean ± SD). The reported drawdown-history comparison gave
    P = 0.131.
  target_ids:
  - habitatmech:GOLD.fc35741739
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: oostvaardersplassen-wetland-soil-drawdown
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Freshwater wetland soil lacks the field comparison of soil nutrients by historical
    drawdown at Oostvaardersplassen
  description: In the rain-fed Oostvaardersplassen freshwater marsh, a low dike separated
    the western area drawn down from 1987 to 1991 from the eastern comparison area.
    In November 2021, two transects per area each supplied five sampling positions
    in duplicate. The authors analyzed the 0–10 and 20–30 cm soil intervals. The two
    histories each occurred in one part of the same marsh. Soil-extractable ammonium
    averaged 1,560 ± 1,594 µmol/L fresh soil in the western area with a drawdown history
    and 3,467 ± 2,924 µmol/L fresh soil in the eastern area. Table S4 reports means
    ± SD across the sampled depths and locations and a mixed-model P < 0.001. Potassium
    in the analyzed soil fraction averaged 7,648 ± 2,905 µmol/L fresh soil in the
    former drawdown area and 12,324 ± 6,028 µmol/L fresh soil in the comparison area
    (mean ± SD, Table S4, P = 0.002). Soil-extractable nitrate averaged 59.7 ± 110.6
    µmol/L fresh soil in the former drawdown area and 63.8 ± 278.0 µmol/L fresh soil
    in the comparison area (mean ± SD). The reported drawdown-history comparison gave
    P = 0.131.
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
  - habitatmech:GOLD.fc35741739
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the November 2021 site comparison with both soil intervals,
    the two areas and the exact Table S4 measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the two previous native graphs, history, identity, mapping and the one GOLD
    organism assertion intact.
  - Check fresh-soil units, sampling dates, depths, area versus within-area replication,
    variability and all three mixed-model results.
  - Regenerate the native owner, compare it with the projected record and run closed-schema,
    graph, evidence and history validation.
  target_ids:
  - habitatmech:GOLD.fc35741739
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
    role: Authoritative study graph
limitations:
- Each historical water regime belonged to one area in the same marsh. Repeated positions
  and soil depths characterize spatial variation within areas. This cross-sectional
  survey cannot separate the previous drawdown from other differences between the
  western and eastern marsh areas.
- The values are per litre of fresh soil and combine sampled depths. Extractable ammonium
  and nitrate were measured after a sodium chloride extraction of fresh soil. Soil
  potassium is reported for the analyzed soil fraction. The study also measured porewater
  solutes using separate cores.
- The nutrition transects were sampled in November 2021. The November 2020 core manipulation
  and the June 2021 seed-bank sampling have different designs and sample sizes. No
  extra field replication is inferred from either.
- The rainfall-fed marsh developed on former marine sediments in the polder after
  the freshwater IJsselmeer formed. The historical GOLD organism assertion supplies
  an independent source context.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T005519Z-everglades-wetland-soil-phosphorus
  relationship: The two previous native graphs cover an Ohio vernal-pool incubation
    and an Everglades soil-phosphorus addition. Bouma et al. measured extractable
    nutrients in a distinct Dutch freshwater marsh with a documented history of water-level
    drawdown.
```
