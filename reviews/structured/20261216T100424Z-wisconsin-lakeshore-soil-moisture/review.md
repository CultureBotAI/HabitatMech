# Lawn and wooded lakeshore soil moisture at Lower Ninemile and Butternut lakes

- Review: 20261216T100424Z-wisconsin-lakeshore-soil-moisture
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T10:01:59.014668Z
- Finished UTC: 2026-12-16T10:04:24.412490Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Lower Ninemile Lake, lawn soil was generally drier than wooded soil. Around mid-May 2001 the 2-inch time series reads approximately 10% in the lawn and 16% in the woods. Some readings converged or reversed, especially at 12 inches. At Butternut Lake, lawn soil was generally wetter than wooded soil. Around the early-May 2001 tick the 2-inch traces read approximately 33% in the lawn and 16% in the woods. Lawn position at the foot of the slope covaried with land cover.

## Scope And Provenance

Graczyk et al. instrumented lawn and wooded catchments along two northern Wisconsin lakes. Stationary time-domain reflectometers recorded soil moisture hourly at 2 and 12 inches below ground in the unsaturated zone. Both Lower Ninemile profiles lay on slopes. At Butternut the woods profile lay on a slope and the lawn profile on the flat area at its foot.

Selection: The frozen terrestrial Soil &gt; Lakeshore path includes GOLD ecosystem nodes 7284 and 7285 and zero organism assertions. A separate inventory counts 12 BioSamples on this path. The native record defines soil along a lake shore and retains ENVO:00001998 as its soil parent. The Wisconsin sites provide independent examples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.64aa5bc441 | data/habitats/terrestrial/lakeshore_soil.yaml | generated | lakeshore soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |

## Scientific And Domain Assessments

### Measured soil water percentage along two Wisconsin lakeshores

evidence: supported. Targets: habitatmech:GOLD.64aa5bc441.

At Lower Ninemile Lake, lawn soil was generally drier than wooded soil. Around mid-May 2001 the 2-inch time series reads approximately 10% in the lawn and 16% in the woods. Some readings converged or reversed, especially at 12 inches. At Butternut Lake, lawn soil was generally wetter than wooded soil. Around the early-May 2001 tick the 2-inch traces read approximately 33% in the lawn and 16% in the woods. Lawn position at the foot of the slope covaried with land cover. The axes report water percentage. Each cover has one instrumented profile per lake, with repeated hourly measurements and gaps. The graphical examples are approximate readings. Differences vary with date and depth. The design does not isolate vegetation effects or directly measure infiltration, groundwater recharge or evapotranspiration in these profiles.

## Findings

### F1: Lakeshore soil lacks the observed two-lake field comparison of shoreline soil moisture

minor / open / confirmed; issue key: wisconsin-lakeshore-soil-moisture.

The native Daihai field experiment tested ammonium-nitrate addition and measured peak-season nitrous oxide flux. Its original graph and history remain intact. The later Geneva Lake watering experiment belongs to a separate lakeshore upland-zone record. These Wisconsin measurements are from other lakes and precede the Geneva experiment. Graczyk et al. instrumented lawn and wooded catchments along two northern Wisconsin lakes. Stationary time-domain reflectometers recorded soil moisture hourly at 2 and 12 inches below ground in the unsaturated zone. Both Lower Ninemile profiles lay on slopes. At Butternut the woods profile lay on a slope and the lawn profile on the flat area at its foot. At Lower Ninemile Lake, lawn soil was generally drier than wooded soil. Around mid-May 2001 the 2-inch time series reads approximately 10% in the lawn and 16% in the woods. Some readings converged or reversed, especially at 12 inches. At Butternut Lake, lawn soil was generally wetter than wooded soil. Around the early-May 2001 tick the 2-inch traces read approximately 33% in the lawn and 16% in the woods. Lawn position at the foot of the slope covaried with land cover.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two Wisconsin lakeshore soil-moisture observations with their site-specific cover and topographic comparisons.

- Verify both field layouts, hourly sensor depths, study dates, water percentage scale and directions against the original study.
- Preserve the Daihai graph, its event history, native shoreline soil definition and frozen source identity.
- Match a fresh forced canary to the native projection, then validate the overlay, strict record and append-only history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/lakeshore_soil.yaml; Owner, terrestrial soil definition, sole parent, attestation and Daihai graph | supports | The frozen terrestrial Soil &gt; Lakeshore path includes GOLD ecosystem nodes 7284 and 7285 and zero organism assertions. A separate inventory counts 12 BioSamples on this path. The native record defines soil along a lake shore and retains ENVO:00001998 as its soil parent. The Wisconsin sites provide independent examples. |
| E2 | GOLD ecosystems 7284 and 7285; Frozen exact source path and separate BioSample counts, owner-keyed inputs | supports | The frozen terrestrial Soil &gt; Lakeshore path includes GOLD ecosystem nodes 7284 and 7285 and zero organism assertions. A separate inventory counts 12 BioSamples on this path. The native record defines soil along a lake shore and retains ENVO:00001998 as its soil parent. The Wisconsin sites provide independent examples. |
| E3 | reviews/structured/20261211T183512Z-lakeshore-soil-peak-season-n2o/review.yaml; Daihai lake N addition and peak-season nitrous oxide comparison | supports | The native Daihai field experiment tested ammonium-nitrate addition and measured peak-season nitrous oxide flux. Its original graph and history remain intact. The later Geneva Lake watering experiment belongs to a separate lakeshore upland-zone record. These Wisconsin measurements are from other lakes and precede the Geneva experiment. |
| E4 | https://doi.org/10.3133/wri034144; Study sites, Figures 2 and 3, Methods p. 12 and Results p. 18 | supports | Graczyk et al. instrumented lawn and wooded catchments along two northern Wisconsin lakes. Stationary time-domain reflectometers recorded soil moisture hourly at 2 and 12 inches below ground in the unsaturated zone. Both Lower Ninemile profiles lay on slopes. At Butternut the woods profile lay on a slope and the lawn profile on the flat area at its foot. |
| E5 | https://doi.org/10.3133/wri034144; Figure 11 on printed p. 21, original USGS graph, 2-inch and 12-inch panels | supports | At Lower Ninemile Lake, lawn soil was generally drier than wooded soil. Around mid-May 2001 the 2-inch time series reads approximately 10% in the lawn and 16% in the woods. Some readings converged or reversed, especially at 12 inches. |
| E6 | https://doi.org/10.3133/wri034144; Figure 12 on printed p. 22, original USGS graph, 2-inch and 12-inch panels | supports | At Butternut Lake, lawn soil was generally wetter than wooded soil. Around the early-May 2001 tick the 2-inch traces read approximately 33% in the lawn and 16% in the woods. Lawn position at the foot of the slope covaried with land cover. |

## Limits And Additional Notes

- The axes report water percentage. Each cover has one instrumented profile per lake, with repeated hourly measurements and gaps. The graphical examples are approximate readings. Differences vary with date and depth. The design does not isolate vegetation effects or directly measure infiltration, groundwater recharge or evapotranspiration in these profiles.
- The frozen terrestrial Soil &gt; Lakeshore path includes GOLD ecosystem nodes 7284 and 7285 and zero organism assertions. A separate inventory counts 12 BioSamples on this path. The native record defines soil along a lake shore and retains ENVO:00001998 as its soil parent. The Wisconsin sites provide independent examples.
- The native Daihai field experiment tested ammonium-nitrate addition and measured peak-season nitrous oxide flux. Its original graph and history remain intact. The later Geneva Lake watering experiment belongs to a separate lakeshore upland-zone record. These Wisconsin measurements are from other lakes and precede the Geneva experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T100424Z-wisconsin-lakeshore-soil-moisture
kind: record
repository: CultureBotAI/HabitatMech
title: Lawn and wooded lakeshore soil moisture at Lower Ninemile and Butternut lakes
started_at: '2026-12-16T10:01:59.014668Z'
finished_at: '2026-12-16T10:04:24.412490Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original USGS report, inspected both published
    original figures, compared source path and owner-specific finding lineage and
    reviewed the already curated Daihai and Geneva studies. A second reader independently
    verified the sensor depths, both directions and the Lower Ninemile graphical example.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Lower Ninemile Lake, lawn soil was generally drier than wooded soil. Around
  mid-May 2001 the 2-inch time series reads approximately 10% in the lawn and 16%
  in the woods. Some readings converged or reversed, especially at 12 inches. At Butternut
  Lake, lawn soil was generally wetter than wooded soil. Around the early-May 2001
  tick the 2-inch traces read approximately 33% in the lawn and 16% in the woods.
  Lawn position at the foot of the slope covaried with land cover.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/lakeshore_soil.yaml
    sha256: 61e565fb674f670853415eae163b6dbc88a8d6319fbd24e662a6fe40d2cea983
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
targets:
- target_id: habitatmech:GOLD.64aa5bc441
  label: lakeshore soil
  path: data/habitats/terrestrial/lakeshore_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
scope:
  description: Graczyk et al. instrumented lawn and wooded catchments along two northern
    Wisconsin lakes. Stationary time-domain reflectometers recorded soil moisture
    hourly at 2 and 12 inches below ground in the unsaturated zone. Both Lower Ninemile
    profiles lay on slopes. At Butternut the woods profile lay on a slope and the
    lawn profile on the flat area at its foot.
  selection: The frozen terrestrial Soil > Lakeshore path includes GOLD ecosystem
    nodes 7284 and 7285 and zero organism assertions. A separate inventory counts
    12 BioSamples on this path. The native record defines soil along a lake shore
    and retains ENVO:00001998 as its soil parent. The Wisconsin sites provide independent
    examples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.64aa5bc441
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/lakeshore_soil.yaml
  locator: Owner, terrestrial soil definition, sole parent, attestation and Daihai
    graph
  summary: The frozen terrestrial Soil > Lakeshore path includes GOLD ecosystem nodes
    7284 and 7285 and zero organism assertions. A separate inventory counts 12 BioSamples
    on this path. The native record defines soil along a lake shore and retains ENVO:00001998
    as its soil parent. The Wisconsin sites provide independent examples.
  snapshot_sha256: 61e565fb674f670853415eae163b6dbc88a8d6319fbd24e662a6fe40d2cea983
  accessed_at: '2026-12-16T10:04:24.412490Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: GOLD ecosystems 7284 and 7285
  locator: Frozen exact source path and separate BioSample counts, owner-keyed inputs
  summary: The frozen terrestrial Soil > Lakeshore path includes GOLD ecosystem nodes
    7284 and 7285 and zero organism assertions. A separate inventory counts 12 BioSamples
    on this path. The native record defines soil along a lake shore and retains ENVO:00001998
    as its soil parent. The Wisconsin sites provide independent examples.
  snapshot_sha256: b6ca998da4c20c013467fa1ee78b7df2f0022a33b13795489e7b19832af224dc
  accessed_at: '2026-12-16T10:04:24.412490Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261211T183512Z-lakeshore-soil-peak-season-n2o/review.yaml
  locator: Daihai lake N addition and peak-season nitrous oxide comparison
  summary: The native Daihai field experiment tested ammonium-nitrate addition and
    measured peak-season nitrous oxide flux. Its original graph and history remain
    intact. The later Geneva Lake watering experiment belongs to a separate lakeshore
    upland-zone record. These Wisconsin measurements are from other lakes and precede
    the Geneva experiment.
  snapshot_sha256: a7c067ef1b8720d5465c714bc37cf03bc72882068c3dbbe537a41527962c06a9
  accessed_at: '2026-12-16T10:04:24.412490Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3133/wri034144
  locator: Study sites, Figures 2 and 3, Methods p. 12 and Results p. 18
  summary: Graczyk et al. instrumented lawn and wooded catchments along two northern
    Wisconsin lakes. Stationary time-domain reflectometers recorded soil moisture
    hourly at 2 and 12 inches below ground in the unsaturated zone. Both Lower Ninemile
    profiles lay on slopes. At Butternut the woods profile lay on a slope and the
    lawn profile on the flat area at its foot.
  snapshot_sha256: ce747e954ef659e7267d86ea91cb04e6505ac93e662d18daa431e65141f57165
  accessed_at: '2026-12-16T10:04:24.412490Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3133/wri034144
  locator: Figure 11 on printed p. 21, original USGS graph, 2-inch and 12-inch panels
  summary: At Lower Ninemile Lake, lawn soil was generally drier than wooded soil.
    Around mid-May 2001 the 2-inch time series reads approximately 10% in the lawn
    and 16% in the woods. Some readings converged or reversed, especially at 12 inches.
  snapshot_sha256: e9168961dd82dd5694680ab5943a69c131b48466b120c377f891be6046232e44
  accessed_at: '2026-12-16T10:04:24.412490Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3133/wri034144
  locator: Figure 12 on printed p. 22, original USGS graph, 2-inch and 12-inch panels
  summary: At Butternut Lake, lawn soil was generally wetter than wooded soil. Around
    the early-May 2001 tick the 2-inch traces read approximately 33% in the lawn and
    16% in the woods. Lawn position at the foot of the slope covaried with land cover.
  snapshot_sha256: c89ec48bf31974ed90fdc43f920ae5c5a57c07d5a3c2dd95992a8afa6277394a
  accessed_at: '2026-12-16T10:04:24.412490Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/lakeshore_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/wisconsin-lakeshore-soil-moisture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/wisconsin-lakeshore-soil-moisture/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/wisconsin-lakeshore-soil-moisture/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured soil water percentage along two Wisconsin lakeshores
  outcome: supported
  summary: At Lower Ninemile Lake, lawn soil was generally drier than wooded soil.
    Around mid-May 2001 the 2-inch time series reads approximately 10% in the lawn
    and 16% in the woods. Some readings converged or reversed, especially at 12 inches.
    At Butternut Lake, lawn soil was generally wetter than wooded soil. Around the
    early-May 2001 tick the 2-inch traces read approximately 33% in the lawn and 16%
    in the woods. Lawn position at the foot of the slope covaried with land cover.
    The axes report water percentage. Each cover has one instrumented profile per
    lake, with repeated hourly measurements and gaps. The graphical examples are approximate
    readings. Differences vary with date and depth. The design does not isolate vegetation
    effects or directly measure infiltration, groundwater recharge or evapotranspiration
    in these profiles.
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: wisconsin-lakeshore-soil-moisture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Lakeshore soil lacks the observed two-lake field comparison of shoreline
    soil moisture
  description: The native Daihai field experiment tested ammonium-nitrate addition
    and measured peak-season nitrous oxide flux. Its original graph and history remain
    intact. The later Geneva Lake watering experiment belongs to a separate lakeshore
    upland-zone record. These Wisconsin measurements are from other lakes and precede
    the Geneva experiment. Graczyk et al. instrumented lawn and wooded catchments
    along two northern Wisconsin lakes. Stationary time-domain reflectometers recorded
    soil moisture hourly at 2 and 12 inches below ground in the unsaturated zone.
    Both Lower Ninemile profiles lay on slopes. At Butternut the woods profile lay
    on a slope and the lawn profile on the flat area at its foot. At Lower Ninemile
    Lake, lawn soil was generally drier than wooded soil. Around mid-May 2001 the
    2-inch time series reads approximately 10% in the lawn and 16% in the woods. Some
    readings converged or reversed, especially at 12 inches. At Butternut Lake, lawn
    soil was generally wetter than wooded soil. Around the early-May 2001 tick the
    2-inch traces read approximately 33% in the lawn and 16% in the woods. Lawn position
    at the foot of the slope covaried with land cover.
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
  - habitatmech:GOLD.64aa5bc441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two Wisconsin lakeshore soil-moisture observations with their
    site-specific cover and topographic comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify both field layouts, hourly sensor depths, study dates, water percentage
    scale and directions against the original study.
  - Preserve the Daihai graph, its event history, native shoreline soil definition
    and frozen source identity.
  - Match a fresh forced canary to the native projection, then validate the overlay,
    strict record and append-only history.
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
limitations:
- The axes report water percentage. Each cover has one instrumented profile per lake,
  with repeated hourly measurements and gaps. The graphical examples are approximate
  readings. Differences vary with date and depth. The design does not isolate vegetation
  effects or directly measure infiltration, groundwater recharge or evapotranspiration
  in these profiles.
- The frozen terrestrial Soil > Lakeshore path includes GOLD ecosystem nodes 7284
  and 7285 and zero organism assertions. A separate inventory counts 12 BioSamples
  on this path. The native record defines soil along a lake shore and retains ENVO:00001998
  as its soil parent. The Wisconsin sites provide independent examples.
- The native Daihai field experiment tested ammonium-nitrate addition and measured
  peak-season nitrous oxide flux. Its original graph and history remain intact. The
  later Geneva Lake watering experiment belongs to a separate lakeshore upland-zone
  record. These Wisconsin measurements are from other lakes and precede the Geneva
  experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T183512Z-lakeshore-soil-peak-season-n2o
  relationship: The Daihai assessment concerns a separate nitrogen-addition experiment
    in lakeshore soil.
```
