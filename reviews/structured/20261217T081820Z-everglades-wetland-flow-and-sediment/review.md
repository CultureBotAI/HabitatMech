# Managed flow and organic sediment transport in an Everglades wetland

- Review: 20261217T081820Z-everglades-wetland-flow-and-sediment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:16:46.752405Z
- Finished UTC: 2026-12-17T08:18:20.483415Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Controlled releases increased water velocity and produced an early concentration pulse. Traps collected sediment with a slough-like organic signature. A model fitted to 2015 field measurements estimated higher deposition on ridges than in sloughs.

## Scope And Provenance

The freshwater ridge-and-slough wetland in the central Everglades field experiment.

Selection: The investigators identified the vegetated wetland and measured its ridges and sloughs during managed releases.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000043 | data/habitats/aquatic/wetland_area.yaml | generated | wetland area |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000043 | The native validation passed. |
| overlay | passed | True | ENVO:00000043 | The native validation passed. |
| strict | passed | True | ENVO:00000043 | The native validation passed. |

## Scientific And Domain Assessments

### Water movement and sediment transport in an experimental wetland

evidence: supported. Targets: ENVO:00000043.

USGS reported water velocities approximately two to ten times higher during high flow within one kilometre of the culverts. The multiplier varied with location. During the first six hours, suspended sediment or total phosphorus concentrations rose sharply. Concentrations generally subsided while flow remained high. Over four years, Regier and colleagues compared organic markers in benthic floc and transported sediments. Material in marsh traps resembled slough material more closely than ridge material, supporting slough contributions to transported sediment. A transport model fitted to 2015 field data estimated sediment deposition during the first pulse at 0.00070 g m⁻² s⁻¹ on ridges and 0.00025 in sloughs. Respective estimates during steady high flow were 0.00060 and 0.00010 g m⁻² s⁻¹.

## Findings

### F1: An Everglades field experiment identifies a wetland sediment transport response

minor / open / confirmed; issue key: everglades-wetland-flow-and-sediment.

USGS reported water velocities approximately two to ten times higher during high flow within one kilometre of the culverts. The multiplier varied with location. During the first six hours, suspended sediment or total phosphorus concentrations rose sharply. Concentrations generally subsided while flow remained high. Over four years, Regier and colleagues compared organic markers in benthic floc and transported sediments. Material in marsh traps resembled slough material more closely than ridge material, supporting slough contributions to transported sediment. A transport model fitted to 2015 field data estimated sediment deposition during the first pulse at 0.00070 g m⁻² s⁻¹ on ridges and 0.00025 in sloughs. Respective estimates during steady high flow were 0.00060 and 0.00010 g m⁻² s⁻¹.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed flow and sediment responses and distinguish field measurements from fitted deposition rates.

- Check the sampling area and timing of release, velocity and chemistry measurements.
- Verify the trap-source comparison against Regier et al. and the model rates against USGS Table 16.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/wetland_area.yaml; Native identity and source attestation | supports | The investigators identified the vegetated wetland and measured its ridges and sloughs during managed releases. |
| E2 | https://doi.org/10.3133/ofr20241063; Study area, pages 3–4, Figure 1 and Table 5 | supports | USGS measured a vegetated freshwater wetland between central Everglades conservation areas 3A and 3B. Investigators sampled sloughs and sawgrass ridges before, during and after managed releases. |
| E3 | https://doi.org/10.3133/ofr20241063; Sediment redistribution, pages 42–43 | supports | USGS reported water velocities approximately two to ten times higher during high flow within one kilometre of the culverts. The multiplier varied with location. |
| E4 | https://doi.org/10.3133/ofr20241063; Results and Discussion, page 45 | supports | During the first six hours, suspended sediment or total phosphorus concentrations rose sharply. Concentrations generally subsided while flow remained high. |
| E5 | https://doi.org/10.1029/2018JG004648; Author abstract and the original article’s comparison of floc and trapped sediment | supports | Over four years, Regier and colleagues compared organic markers in benthic floc and transported sediments. Material in marsh traps resembled slough material more closely than ridge material, supporting slough contributions to transported sediment. |
| E6 | https://doi.org/10.3133/ofr20241063; Transport model, pages 43–46 and Table 16, instantaneous deposition rates | supports | A transport model fitted to 2015 field data estimated sediment deposition during the first pulse at 0.00070 g m⁻² s⁻¹ on ridges and 0.00025 in sloughs. Respective estimates during steady high flow were 0.00060 and 0.00010 g m⁻² s⁻¹. |
| E7 | https://doi.org/10.5066/P9SP0HM1; Investigators’ data release, version 2.0 | supports | The field program recorded water velocities, suspended sediment and dissolved and particulate phosphorus during controlled flow releases. |

## Limits And Additional Notes

- Near-field velocities describe the first kilometre from the release point in this wetland.
- The marker data indicate probable sediment sources. Deposition rates depend on the fitted model. Long-term changes in ridge elevation were outside these measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T081820Z-everglades-wetland-flow-and-sediment
kind: record
repository: CultureBotAI/HabitatMech
title: Managed flow and organic sediment transport in an Everglades wetland
started_at: '2026-12-17T08:16:46.752405Z'
finished_at: '2026-12-17T08:18:20.483415Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the investigators’ discharge history, field sampling,
    fitted rates in Table 16 and sediment-trap marker comparisons.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Controlled releases increased water velocity and produced an early concentration
  pulse. Traps collected sediment with a slough-like organic signature. A model fitted
  to 2015 field measurements estimated higher deposition on ridges than in sloughs.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/wetland_area.yaml
    sha256: bfa02947e3007793c8a43f45f4cf731dcbd6b184014ac638c6d0dcce688db584
    role: target
  - path: reviews/structured/20261211T210540Z-wetland-area-edge-soil-responses/review.yaml
    sha256: b7f721298cedc055b86443c1bc4b95832d698f71a897f8618ab6659c1ebef394
    role: context
targets:
- target_id: ENVO:00000043
  label: wetland area
  path: data/habitats/aquatic/wetland_area.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_area.yaml
    role: Authoritative study graph
scope:
  description: The freshwater ridge-and-slough wetland in the central Everglades field
    experiment.
  selection: The investigators identified the vegetated wetland and measured its ridges
    and sloughs during managed releases.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000043
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/wetland_area.yaml
  locator: Native identity and source attestation
  summary: The investigators identified the vegetated wetland and measured its ridges
    and sloughs during managed releases.
  snapshot_sha256: bfa02947e3007793c8a43f45f4cf731dcbd6b184014ac638c6d0dcce688db584
  accessed_at: '2026-12-17T08:18:20.483415Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3133/ofr20241063
  locator: Study area, pages 3–4, Figure 1 and Table 5
  summary: USGS measured a vegetated freshwater wetland between central Everglades
    conservation areas 3A and 3B. Investigators sampled sloughs and sawgrass ridges
    before, during and after managed releases.
  snapshot_sha256: 661e7266e5d8a51986560791dbe38ed43c8a36a38b0a3aa45a2efe884e8814da
  accessed_at: '2026-12-17T08:18:20.483415Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3133/ofr20241063
  locator: Sediment redistribution, pages 42–43
  summary: USGS reported water velocities approximately two to ten times higher during
    high flow within one kilometre of the culverts. The multiplier varied with location.
  snapshot_sha256: 661e7266e5d8a51986560791dbe38ed43c8a36a38b0a3aa45a2efe884e8814da
  accessed_at: '2026-12-17T08:18:20.483415Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3133/ofr20241063
  locator: Results and Discussion, page 45
  summary: During the first six hours, suspended sediment or total phosphorus concentrations
    rose sharply. Concentrations generally subsided while flow remained high.
  snapshot_sha256: 661e7266e5d8a51986560791dbe38ed43c8a36a38b0a3aa45a2efe884e8814da
  accessed_at: '2026-12-17T08:18:20.483415Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1029/2018JG004648
  locator: Author abstract and the original article’s comparison of floc and trapped
    sediment
  summary: Over four years, Regier and colleagues compared organic markers in benthic
    floc and transported sediments. Material in marsh traps resembled slough material
    more closely than ridge material, supporting slough contributions to transported
    sediment.
  snapshot_sha256: e8d7a4608aa8e2258f6d302e7a54b44ac1dcd3a34282e3c0819f4a92ffa77037
  accessed_at: '2026-12-17T08:18:20.483415Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3133/ofr20241063
  locator: Transport model, pages 43–46 and Table 16, instantaneous deposition rates
  summary: A transport model fitted to 2015 field data estimated sediment deposition
    during the first pulse at 0.00070 g m⁻² s⁻¹ on ridges and 0.00025 in sloughs.
    Respective estimates during steady high flow were 0.00060 and 0.00010 g m⁻² s⁻¹.
  snapshot_sha256: 661e7266e5d8a51986560791dbe38ed43c8a36a38b0a3aa45a2efe884e8814da
  accessed_at: '2026-12-17T08:18:20.483415Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.5066/P9SP0HM1
  locator: Investigators’ data release, version 2.0
  summary: The field program recorded water velocities, suspended sediment and dissolved
    and particulate phosphorus during controlled flow releases.
  snapshot_sha256: dc77cfba76dcc215413cdb10f639880972fe00b8b1d5955a3208d926d3c6c836
  accessed_at: '2026-12-17T08:18:20.483415Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/wetland_area.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000043
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/everglades-wetland-flow-and-sediment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000043
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/everglades-wetland-flow-and-sediment/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/everglades-wetland-flow-and-sediment/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000043
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water movement and sediment transport in an experimental wetland
  outcome: supported
  summary: USGS reported water velocities approximately two to ten times higher during
    high flow within one kilometre of the culverts. The multiplier varied with location.
    During the first six hours, suspended sediment or total phosphorus concentrations
    rose sharply. Concentrations generally subsided while flow remained high. Over
    four years, Regier and colleagues compared organic markers in benthic floc and
    transported sediments. Material in marsh traps resembled slough material more
    closely than ridge material, supporting slough contributions to transported sediment.
    A transport model fitted to 2015 field data estimated sediment deposition during
    the first pulse at 0.00070 g m⁻² s⁻¹ on ridges and 0.00025 in sloughs. Respective
    estimates during steady high flow were 0.00060 and 0.00010 g m⁻² s⁻¹.
  target_ids:
  - ENVO:00000043
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: everglades-wetland-flow-and-sediment
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: An Everglades field experiment identifies a wetland sediment transport response
  description: USGS reported water velocities approximately two to ten times higher
    during high flow within one kilometre of the culverts. The multiplier varied with
    location. During the first six hours, suspended sediment or total phosphorus concentrations
    rose sharply. Concentrations generally subsided while flow remained high. Over
    four years, Regier and colleagues compared organic markers in benthic floc and
    transported sediments. Material in marsh traps resembled slough material more
    closely than ridge material, supporting slough contributions to transported sediment.
    A transport model fitted to 2015 field data estimated sediment deposition during
    the first pulse at 0.00070 g m⁻² s⁻¹ on ridges and 0.00025 in sloughs. Respective
    estimates during steady high flow were 0.00060 and 0.00010 g m⁻² s⁻¹.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - ENVO:00000043
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_area.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed flow and sediment responses and distinguish field
    measurements from fitted deposition rates.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the sampling area and timing of release, velocity and chemistry measurements.
  - Verify the trap-source comparison against Regier et al. and the model rates against
    USGS Table 16.
  target_ids:
  - ENVO:00000043
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_area.yaml
    role: Authoritative study graph
limitations:
- Near-field velocities describe the first kilometre from the release point in this
  wetland.
- The marker data indicate probable sediment sources. Deposition rates depend on the
  fitted model. Long-term changes in ridge elevation were outside these measurements.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T210540Z-wetland-area-edge-soil-responses
  relationship: The earlier study documents nitrogen addition to wetland-edge soil
    in China. The Everglades study manipulated surface flow.
```
