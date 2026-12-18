# Mineral horizons, soil pH and modelled acidification in the Salmon Gums vadose zone

- Review: 20261218T040022Z-salmon-gums-vadose-zone-soil-chemistry
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T03:58:57.565814Z
- Finished UTC: 2026-12-18T04:00:22.633756Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Salmon Gums, field profiles exposed calcareous upper B horizons and colour changes near roots. Five historical soil profiles showed alkaline upper horizons and acidic conditions at depth. A separate geochemical model explored how specified calcium oxalate and iron reactions could produce an acidic solution.

## Scope And Provenance

The Salmon Gums unsaturated soil profiles, their historical regional comparison and a geochemical model for the soil solution.

Selection: The native record describes the unsaturated layer between the land surface and the saturated zone. Lillicrap described a vadose-zone field profile, distinguished soil measurements from well water and reported separate simulation results.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e817e4a069b23acd29ed3215a50b879a470514ee.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000328 | data/habitats/terrestrial/vadose_zone.yaml | generated | vadose zone |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000328 | The native validation passed. |
| overlay | passed | True | ENVO:00000328 | The native validation passed. |
| strict | passed | True | ENVO:00000328 | The native validation passed. |

## Scientific And Domain Assessments

### Soil chemistry and modelled acidification in the Salmon Gums vadose zone

evidence: supported. Targets: ENVO:00000328.

Lillicrap examined unsaturated profiles in the Salmon Gums area of Western Australia. The modern field sites stood approximately 3–6 m above the water table. Profiles described at sites with acidic groundwater had a calcareous upper B horizon. Some contained calcite nodules with red, orange or brown coatings interpreted in the field as ferric minerals. Along some roots, red and orange soil colours graded into gley colours. The author interpreted the colours as evidence consistent with locally reducing conditions. No direct redox potential or flow velocity is given for these roots. The author compared five historical Salmon Gums profiles from the 1930s. In Figure 4.12, the mean soil pH rises to about 8.5 within the first metre and is about 4 at 4 m. Individual profiles end at different depths. The uncalibrated PHREEQC model coupled calcium oxalate and iron reactions with subsequent oxidation. In Appendix A3, initial calcium oxalate additions greater than 0.5 mmol/L yielded final solution pH values of 3.8 or less.

## Findings

### F1: Field observations and a model constrain vadose-zone soil chemistry in the Western Australian Wheatbelt

minor / open / confirmed; issue key: salmon-gums-vadose-zone-soil-chemistry.

Lillicrap examined unsaturated profiles in the Salmon Gums area of Western Australia. The modern field sites stood approximately 3–6 m above the water table. Profiles described at sites with acidic groundwater had a calcareous upper B horizon. Some contained calcite nodules with red, orange or brown coatings interpreted in the field as ferric minerals. Along some roots, red and orange soil colours graded into gley colours. The author interpreted the colours as evidence consistent with locally reducing conditions. No direct redox potential or flow velocity is given for these roots. The author compared five historical Salmon Gums profiles from the 1930s. In Figure 4.12, the mean soil pH rises to about 8.5 within the first metre and is about 4 at 4 m. Individual profiles end at different depths. The uncalibrated PHREEQC model coupled calcium oxalate and iron reactions with subsequent oxidation. In Appendix A3, initial calcium oxalate additions greater than 0.5 mmol/L yielded final solution pH values of 3.8 or less.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Salmon Gums field evidence, the five historical pH profiles and the explicitly modelled pH response to the vadose-zone overlay.

- Identify the modern field observations and the five historical Burvill profiles.
- Inspect Figure 4.12 and Appendix A3 to distinguish soil measurements from simulated solution pH.
- Preserve the existing vadose-zone graphs and verify the regenerated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/vadose_zone.yaml; Native identity and source attestation | supports | The native record describes the unsaturated layer between the land surface and the saturated zone. Lillicrap described a vadose-zone field profile, distinguished soil measurements from well water and reported separate simulation results. |
| E2 | https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/8984996/Lillicrap_Adam_2016_.pdf; §§4.4.3 and 4.6.3, field setting and depth to the water table | supports | Lillicrap examined unsaturated profiles in the Salmon Gums area of Western Australia. The modern field sites stood approximately 3–6 m above the water table. |
| E3 | https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/8984996/Lillicrap_Adam_2016_.pdf; §4.5.2 and Figure 4.8, modern field observations | supports | Profiles described at sites with acidic groundwater had a calcareous upper B horizon. Some contained calcite nodules with red, orange or brown coatings interpreted in the field as ferric minerals. |
| E4 | https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/8984996/Lillicrap_Adam_2016_.pdf; §4.5.2 and Figure 4.9, colours around roots | supports | Along some roots, red and orange soil colours graded into gley colours. The author interpreted the colours as evidence consistent with locally reducing conditions. No direct redox potential or flow velocity is given for these roots. |
| E5 | https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/8984996/Lillicrap_Adam_2016_.pdf; §§4.4.3 and 4.5.3 and Figure 4.12, five Burvill profiles and their mean | supports | The author compared five historical Salmon Gums profiles from the 1930s. In Figure 4.12, the mean soil pH rises to about 8.5 within the first metre and is about 4 at 4 m. Individual profiles end at different depths. |
| E6 | https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/8984996/Lillicrap_Adam_2016_.pdf; §4.6.7 and Appendix A3, PHREEQC assumptions and sensitivity | supports | The uncalibrated PHREEQC model coupled calcium oxalate and iron reactions with subsequent oxidation. In Appendix A3, initial calcium oxalate additions greater than 0.5 mmol/L yielded final solution pH values of 3.8 or less. |

## Limits And Additional Notes

- The historical Burvill profiles and modern field descriptions use different observations. Sampling depth varies by profile. The author gives no paired groundwater chemistry for every historical soil measurement.
- Soil colour is a field indicator. The PHREEQC calculation was a plausibility test without field calibration. The calculation does not identify the unique cause of acidity in regional groundwater.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T040022Z-salmon-gums-vadose-zone-soil-chemistry
kind: record
repository: CultureBotAI/HabitatMech
title: Mineral horizons, soil pH and modelled acidification in the Salmon Gums vadose
  zone
started_at: '2026-12-18T03:58:57.565814Z'
finished_at: '2026-12-18T04:00:22.633756Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the UWA dissertation’s field observations, historical
    soil pH plot and geochemical model assumptions against the native vadose-zone
    record and its earlier studies.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Salmon Gums, field profiles exposed calcareous upper B horizons and colour
  changes near roots. Five historical soil profiles showed alkaline upper horizons
  and acidic conditions at depth. A separate geochemical model explored how specified
  calcium oxalate and iron reactions could produce an acidic solution.
source:
  git_revision: e817e4a069b23acd29ed3215a50b879a470514ee
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/vadose_zone.yaml
    sha256: 1461e1b6f4d9600619e09106ab875297008655a3dbe10ad344f3961e1d255177
    role: target
  - path: reviews/structured/20261216T013526Z-hanford-vadose-zone-infiltration/review.yaml
    sha256: 0cbdf3fd677ed2d84f2a88568be918795ea498ea1af7e391686750c5590eb072
    role: context
targets:
- target_id: ENVO:00000328
  label: vadose zone
  path: data/habitats/terrestrial/vadose_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative study graph
scope:
  description: The Salmon Gums unsaturated soil profiles, their historical regional
    comparison and a geochemical model for the soil solution.
  selection: The native record describes the unsaturated layer between the land surface
    and the saturated zone. Lillicrap described a vadose-zone field profile, distinguished
    soil measurements from well water and reported separate simulation results.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000328
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vadose_zone.yaml
  locator: Native identity and source attestation
  summary: The native record describes the unsaturated layer between the land surface
    and the saturated zone. Lillicrap described a vadose-zone field profile, distinguished
    soil measurements from well water and reported separate simulation results.
  snapshot_sha256: 1461e1b6f4d9600619e09106ab875297008655a3dbe10ad344f3961e1d255177
  accessed_at: '2026-12-18T04:00:22.633756Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/8984996/Lillicrap_Adam_2016_.pdf
  locator: §§4.4.3 and 4.6.3, field setting and depth to the water table
  summary: Lillicrap examined unsaturated profiles in the Salmon Gums area of Western
    Australia. The modern field sites stood approximately 3–6 m above the water table.
  snapshot_sha256: 7ad8a40a6e1534fa541e3f31e3284ed5b819affaa14e620549fee614e3f0e432
  accessed_at: '2026-12-18T04:00:22.633756Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/8984996/Lillicrap_Adam_2016_.pdf
  locator: §4.5.2 and Figure 4.8, modern field observations
  summary: Profiles described at sites with acidic groundwater had a calcareous upper
    B horizon. Some contained calcite nodules with red, orange or brown coatings interpreted
    in the field as ferric minerals.
  snapshot_sha256: 7ad8a40a6e1534fa541e3f31e3284ed5b819affaa14e620549fee614e3f0e432
  accessed_at: '2026-12-18T04:00:22.633756Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/8984996/Lillicrap_Adam_2016_.pdf
  locator: §4.5.2 and Figure 4.9, colours around roots
  summary: Along some roots, red and orange soil colours graded into gley colours.
    The author interpreted the colours as evidence consistent with locally reducing
    conditions. No direct redox potential or flow velocity is given for these roots.
  snapshot_sha256: 7ad8a40a6e1534fa541e3f31e3284ed5b819affaa14e620549fee614e3f0e432
  accessed_at: '2026-12-18T04:00:22.633756Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/8984996/Lillicrap_Adam_2016_.pdf
  locator: §§4.4.3 and 4.5.3 and Figure 4.12, five Burvill profiles and their mean
  summary: The author compared five historical Salmon Gums profiles from the 1930s.
    In Figure 4.12, the mean soil pH rises to about 8.5 within the first metre and
    is about 4 at 4 m. Individual profiles end at different depths.
  snapshot_sha256: 7ad8a40a6e1534fa541e3f31e3284ed5b819affaa14e620549fee614e3f0e432
  accessed_at: '2026-12-18T04:00:22.633756Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/8984996/Lillicrap_Adam_2016_.pdf
  locator: §4.6.7 and Appendix A3, PHREEQC assumptions and sensitivity
  summary: The uncalibrated PHREEQC model coupled calcium oxalate and iron reactions
    with subsequent oxidation. In Appendix A3, initial calcium oxalate additions greater
    than 0.5 mmol/L yielded final solution pH values of 3.8 or less.
  snapshot_sha256: 7ad8a40a6e1534fa541e3f31e3284ed5b819affaa14e620549fee614e3f0e432
  accessed_at: '2026-12-18T04:00:22.633756Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/vadose_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/salmon-gums-vadose-zone-soil-chemistry/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/salmon-gums-vadose-zone-soil-chemistry/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/salmon-gums-vadose-zone-soil-chemistry/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil chemistry and modelled acidification in the Salmon Gums vadose zone
  outcome: supported
  summary: Lillicrap examined unsaturated profiles in the Salmon Gums area of Western
    Australia. The modern field sites stood approximately 3–6 m above the water table.
    Profiles described at sites with acidic groundwater had a calcareous upper B horizon.
    Some contained calcite nodules with red, orange or brown coatings interpreted
    in the field as ferric minerals. Along some roots, red and orange soil colours
    graded into gley colours. The author interpreted the colours as evidence consistent
    with locally reducing conditions. No direct redox potential or flow velocity is
    given for these roots. The author compared five historical Salmon Gums profiles
    from the 1930s. In Figure 4.12, the mean soil pH rises to about 8.5 within the
    first metre and is about 4 at 4 m. Individual profiles end at different depths.
    The uncalibrated PHREEQC model coupled calcium oxalate and iron reactions with
    subsequent oxidation. In Appendix A3, initial calcium oxalate additions greater
    than 0.5 mmol/L yielded final solution pH values of 3.8 or less.
  target_ids:
  - ENVO:00000328
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: salmon-gums-vadose-zone-soil-chemistry
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field observations and a model constrain vadose-zone soil chemistry in the
    Western Australian Wheatbelt
  description: Lillicrap examined unsaturated profiles in the Salmon Gums area of
    Western Australia. The modern field sites stood approximately 3–6 m above the
    water table. Profiles described at sites with acidic groundwater had a calcareous
    upper B horizon. Some contained calcite nodules with red, orange or brown coatings
    interpreted in the field as ferric minerals. Along some roots, red and orange
    soil colours graded into gley colours. The author interpreted the colours as evidence
    consistent with locally reducing conditions. No direct redox potential or flow
    velocity is given for these roots. The author compared five historical Salmon
    Gums profiles from the 1930s. In Figure 4.12, the mean soil pH rises to about
    8.5 within the first metre and is about 4 at 4 m. Individual profiles end at different
    depths. The uncalibrated PHREEQC model coupled calcium oxalate and iron reactions
    with subsequent oxidation. In Appendix A3, initial calcium oxalate additions greater
    than 0.5 mmol/L yielded final solution pH values of 3.8 or less.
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
  - ENVO:00000328
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Salmon Gums field evidence, the five historical pH profiles
    and the explicitly modelled pH response to the vadose-zone overlay.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the modern field observations and the five historical Burvill profiles.
  - Inspect Figure 4.12 and Appendix A3 to distinguish soil measurements from simulated
    solution pH.
  - Preserve the existing vadose-zone graphs and verify the regenerated record.
  target_ids:
  - ENVO:00000328
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative study graph
limitations:
- The historical Burvill profiles and modern field descriptions use different observations.
  Sampling depth varies by profile. The author gives no paired groundwater chemistry
  for every historical soil measurement.
- Soil colour is a field indicator. The PHREEQC calculation was a plausibility test
  without field calibration. The calculation does not identify the unique cause of
  acidity in regional groundwater.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T013526Z-hanford-vadose-zone-infiltration
  relationship: The earlier review documents a separate vadose-zone infiltration study
    at Hanford.
```
