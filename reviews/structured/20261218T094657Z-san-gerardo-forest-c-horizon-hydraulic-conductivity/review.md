# Review field hydraulic conductivity and water storage in the San Gerardo forest C horizon

- Review: 20261218T094657Z-san-gerardo-forest-c-horizon-hydraulic-conductivity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T09:44:22.869136Z
- Finished UTC: 2026-12-18T09:46:57.208343Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The gravelly C horizon had higher saturated hydraulic conductivity than either adjacent layer. Changes in its water storage tracked peak stream discharge at the outlet of the monitored forest catchment.

## Scope And Provenance

Verify the natural water storage, conductivity and hydrologic association of this explicitly identified tropical forest C horizon.

Selection: Tobón and Bruijnzeel followed natural soil moisture in the San Gerardo cloud-forest catchment from July 2003 to June 2004. Daily readings came from one soil pit at each of three positions on a hillslope. A separate midslope pit supplied half-hourly records. One sensor at 25 cm in each pit represented the sandy, gravelly C layer between the Bw and buried Ab horizons.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base aa9ef93e3a810e1ff93849e06e9ca3529033134b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c1dd680dc7 | data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml | generated | tropical forest soil C horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |

## Scientific And Domain Assessments

### Field measurements within the gravelly forest C layer

graph: concern. Targets: habitatmech:GOLD.c1dd680dc7.

Table 52.2 of the original field study lists five Guelph permeameter measurements in each forest horizon. Geometric means in the Bw, C and buried 2Ab were 18.1, 1204 and 37.6 cm/day. The C values ranged from 658.1 to 2563 cm/day. Conversion reproduces the later published means. The tabulated field sample count differs between reports. The original table also reports a separate set of 12 C-horizon core measurements. Table 2 gives mean volumetric water contents at 25 cm of 0.53 ± 0.03, 0.50 ± 0.02 and 0.53 ± 0.01 cm³/cm³ at the upper, middle and lower manual positions. Their respective temporal ranges were 0.49–0.61, 0.41–0.53 and 0.51–0.58. The automated midslope series gave 0.57 ± 0.03 (0.51–0.61). The SDs describe variation across readings of the same sensors. Figure 7c reports a Spearman rank correlation of 0.66 between temporal change in C-horizon water storage at 25 cm and peak stream discharge rate. Discharge was calculated from water level at the catchment outlet. The authors inferred lateral redistribution through the coarse layer from moisture, conductivity and stream response. They did not quantify its separate contribution at the outlet.

## Findings

### F1: The existing disc infiltration graph omits independent measurements of natural soil moisture and field hydraulic conductivity

minor / open / confirmed; issue key: san-gerardo-forest-c-horizon-hydraulic-conductivity.

The gravelly C horizon had higher saturated hydraulic conductivity than either adjacent layer. Changes in its water storage tracked peak stream discharge at the outlet of the monitored forest catchment.

## Recommended Actions And Acceptance Checks

### ACT1

Retain both disc-infiltration observations and incorporate the independently monitored soil-water series, field conductivity profile and catchment-level association.

- Check the converted conductivity units and retain the source publications’ different sample counts.
- Associate temporal SDs with individual sensors and keep stream discharge at catchment scale.
- Preserve both prior San Gerardo edges and the Cuevas and Limón studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1002/hyp.14426; Tobón and Bruijnzeel, Table 1 and Methods | supports | Table 1 reports geometric mean saturated hydraulic conductivity of 502 ± 176 mm/h in the C horizon (23–30 cm), 7.5 ± 0.5 in the overlying Bw (15–22 cm) and 15.7 ± 2.2 in the buried Ab (31–40 cm). The table attributes the measurements to Tobón and colleagues (2010) and its caption gives SD and n = 7. |
| E2 | https://doi.org/10.1017/CBO9780511778384.054; Tobón et al., Table 52.2, forest horizons, field versus soil-core columns | supports | Table 52.2 of the original field study lists five Guelph permeameter measurements in each forest horizon. Geometric means in the Bw, C and buried 2Ab were 18.1, 1204 and 37.6 cm/day. The C values ranged from 658.1 to 2563 cm/day. Conversion reproduces the later published means. The tabulated field sample count differs between reports. The original table also reports a separate set of 12 C-horizon core measurements. |
| E3 | https://doi.org/10.1002/hyp.14426; Annual natural soil-moisture measurements in Table 2 | supports | Tobón and Bruijnzeel followed natural soil moisture in the San Gerardo cloud-forest catchment from July 2003 to June 2004. Daily readings came from one soil pit at each of three positions on a hillslope. A separate midslope pit supplied half-hourly records. One sensor at 25 cm in each pit represented the sandy, gravelly C layer between the Bw and buried Ab horizons. Table 2 gives mean volumetric water contents at 25 cm of 0.53 ± 0.03, 0.50 ± 0.02 and 0.53 ± 0.01 cm³/cm³ at the upper, middle and lower manual positions. Their respective temporal ranges were 0.49–0.61, 0.41–0.53 and 0.51–0.58. The automated midslope series gave 0.57 ± 0.03 (0.51–0.61). The SDs describe variation across readings of the same sensors. |
| E4 | https://doi.org/10.1002/hyp.14426; Figure 7c, 25-cm series and outlet peak discharge | supports | Figure 7c reports a Spearman rank correlation of 0.66 between temporal change in C-horizon water storage at 25 cm and peak stream discharge rate. Discharge was calculated from water level at the catchment outlet. The authors inferred lateral redistribution through the coarse layer from moisture, conductivity and stream response. They did not quantify its separate contribution at the outlet. |

## Limits And Additional Notes

- One forest catchment supplied the hillslope and outlet measurements. Repeated readings within a soil pit describe temporal variability.
- The two publications report overlapping conductivity data. The separate lateral flow beneath the outlet was not directly measured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T094657Z-san-gerardo-forest-c-horizon-hydraulic-conductivity
kind: record
repository: CultureBotAI/HabitatMech
title: Review field hydraulic conductivity and water storage in the San Gerardo forest
  C horizon
started_at: '2026-12-18T09:44:22.869136Z'
finished_at: '2026-12-18T09:46:57.208343Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent readings of the annual sensor, horizon and outlet
    data were compared with the original chapter’s separate conductivity tabulation
    and the native record.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The gravelly C horizon had higher saturated hydraulic conductivity than either
  adjacent layer. Changes in its water storage tracked peak stream discharge at the
  outlet of the monitored forest catchment.
source:
  git_revision: aa9ef93e3a810e1ff93849e06e9ca3529033134b
  state: git_commit
  inputs:
  - path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    sha256: 5c93574268d922e9a7c85aefadc66a37c7a2126298e338d15c63802be08d7f23
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: be919befb2045d83e8397d5cfdcd9e46a881f30ef5a7801650ef700ec2ad4913
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
    sha256: cb90242d32cc041a9845faa4608fe5a8cca83d389805f05698fa56f9f725ff9c
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261217T175348Z-limon-forest-c-horizon-cementation/review.yaml
    sha256: 16b6503d435f633c429f97bf90273d3233202a09586ac5fe55a743008cd3fac8
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.c1dd680dc7
  label: tropical forest soil C horizon
  path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
scope:
  description: Verify the natural water storage, conductivity and hydrologic association
    of this explicitly identified tropical forest C horizon.
  selection: Tobón and Bruijnzeel followed natural soil moisture in the San Gerardo
    cloud-forest catchment from July 2003 to June 2004. Daily readings came from one
    soil pit at each of three positions on a hillslope. A separate midslope pit supplied
    half-hourly records. One sensor at 25 cm in each pit represented the sandy, gravelly
    C layer between the Bw and buried Ab horizons.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c1dd680dc7
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1002/hyp.14426
  locator: Tobón and Bruijnzeel, Table 1 and Methods
  summary: Table 1 reports geometric mean saturated hydraulic conductivity of 502
    ± 176 mm/h in the C horizon (23–30 cm), 7.5 ± 0.5 in the overlying Bw (15–22 cm)
    and 15.7 ± 2.2 in the buried Ab (31–40 cm). The table attributes the measurements
    to Tobón and colleagues (2010) and its caption gives SD and n = 7.
  snapshot_sha256: cccb145f7cc4e7de85c22052794425a1a17ba5b4da205b2953438cb6a2c5ccc8
  accessed_at: '2026-12-18T09:46:57.208343Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1017/CBO9780511778384.054
  locator: Tobón et al., Table 52.2, forest horizons, field versus soil-core columns
  summary: Table 52.2 of the original field study lists five Guelph permeameter measurements
    in each forest horizon. Geometric means in the Bw, C and buried 2Ab were 18.1,
    1204 and 37.6 cm/day. The C values ranged from 658.1 to 2563 cm/day. Conversion
    reproduces the later published means. The tabulated field sample count differs
    between reports. The original table also reports a separate set of 12 C-horizon
    core measurements.
  snapshot_sha256: 3bac910c197619d77ca8c64312c2c15d1f7f4047e2e3cff79a8ff0f3a0a790c7
  accessed_at: '2026-12-18T09:46:57.208343Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/hyp.14426
  locator: Annual natural soil-moisture measurements in Table 2
  summary: Tobón and Bruijnzeel followed natural soil moisture in the San Gerardo
    cloud-forest catchment from July 2003 to June 2004. Daily readings came from one
    soil pit at each of three positions on a hillslope. A separate midslope pit supplied
    half-hourly records. One sensor at 25 cm in each pit represented the sandy, gravelly
    C layer between the Bw and buried Ab horizons. Table 2 gives mean volumetric water
    contents at 25 cm of 0.53 ± 0.03, 0.50 ± 0.02 and 0.53 ± 0.01 cm³/cm³ at the upper,
    middle and lower manual positions. Their respective temporal ranges were 0.49–0.61,
    0.41–0.53 and 0.51–0.58. The automated midslope series gave 0.57 ± 0.03 (0.51–0.61).
    The SDs describe variation across readings of the same sensors.
  snapshot_sha256: fc4b59845fc56552a88b371d8a927f5a7d9cf3480e70b9b6eb78d774f4517b5e
  accessed_at: '2026-12-18T09:46:57.208343Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/hyp.14426
  locator: Figure 7c, 25-cm series and outlet peak discharge
  summary: Figure 7c reports a Spearman rank correlation of 0.66 between temporal
    change in C-horizon water storage at 25 cm and peak stream discharge rate. Discharge
    was calculated from water level at the catchment outlet. The authors inferred
    lateral redistribution through the coarse layer from moisture, conductivity and
    stream response. They did not quantify its separate contribution at the outlet.
  snapshot_sha256: be890dad32f03433750667d6bcb028475a238803006b9904d65ebfe41712c132
  accessed_at: '2026-12-18T09:46:57.208343Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-gerardo-forest-c-horizon-hydraulic-conductivity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-gerardo-forest-c-horizon-hydraulic-conductivity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-gerardo-forest-c-horizon-hydraulic-conductivity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Field measurements within the gravelly forest C layer
  outcome: concern
  summary: Table 52.2 of the original field study lists five Guelph permeameter measurements
    in each forest horizon. Geometric means in the Bw, C and buried 2Ab were 18.1,
    1204 and 37.6 cm/day. The C values ranged from 658.1 to 2563 cm/day. Conversion
    reproduces the later published means. The tabulated field sample count differs
    between reports. The original table also reports a separate set of 12 C-horizon
    core measurements. Table 2 gives mean volumetric water contents at 25 cm of 0.53
    ± 0.03, 0.50 ± 0.02 and 0.53 ± 0.01 cm³/cm³ at the upper, middle and lower manual
    positions. Their respective temporal ranges were 0.49–0.61, 0.41–0.53 and 0.51–0.58.
    The automated midslope series gave 0.57 ± 0.03 (0.51–0.61). The SDs describe variation
    across readings of the same sensors. Figure 7c reports a Spearman rank correlation
    of 0.66 between temporal change in C-horizon water storage at 25 cm and peak stream
    discharge rate. Discharge was calculated from water level at the catchment outlet.
    The authors inferred lateral redistribution through the coarse layer from moisture,
    conductivity and stream response. They did not quantify its separate contribution
    at the outlet.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: san-gerardo-forest-c-horizon-hydraulic-conductivity
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The existing disc infiltration graph omits independent measurements of natural
    soil moisture and field hydraulic conductivity
  description: The gravelly C horizon had higher saturated hydraulic conductivity
    than either adjacent layer. Changes in its water storage tracked peak stream discharge
    at the outlet of the monitored forest catchment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Retain both disc-infiltration observations and incorporate the independently
    monitored soil-water series, field conductivity profile and catchment-level association.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the converted conductivity units and retain the source publications’ different
    sample counts.
  - Associate temporal SDs with individual sensors and keep stream discharge at catchment
    scale.
  - Preserve both prior San Gerardo edges and the Cuevas and Limón studies.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
limitations:
- One forest catchment supplied the hillslope and outlet measurements. Repeated readings
  within a soil pit describe temporal variability.
- The two publications report overlapping conductivity data. The separate lateral
  flow beneath the outlet was not directly measured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T175348Z-limon-forest-c-horizon-cementation
  relationship: Preserves the previous Costa Rican cementation and Ecuadorian profiles,
    extending the original San Gerardo graph with direct field measurements.
```
