# Frozen tundra soil temperature and ice-wedge terrain change at Green Cabin

- Review: 20261216T154456Z-green-cabin-tundra-permafrost
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:32:38.694882Z
- Finished UTC: 2026-12-16T15:44:56.091477Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Green Cabin on Banks Island, Northwest Territories, Canada, had sandy-silt tundra soil and a polygon network with shallow wedge ice. The researchers located the initial wedge tops in soil pits and monitored ground temperatures in adjacent boreholes. Their 2003 and 2016 photographs and repeat field surveys document terrain change near the station. GTN-P identifies the tundra station as CA 190 and archives daily soil temperatures for the frost-boil borehole. At 1.5 and 3.0 m below ground, respectively, the observed daily minima and maxima were −21.2 to −1.1 and −18.1 to −3.7 °C in 2011, and −25.6 to −1.2 and −21.7 to −3.9 °C in 2012. The annual temperature range was smaller at 3.0 m in both years. The warmest observed dates were 15 September and 22 October in 2011, and 12 September and 21 October in 2012, at 1.5 and 3.0 m respectively. There were 363 observed days per depth in 2011 and 365 in 2012. These are repeated daily observations within one borehole. All available deep readings in both calendar years were below freezing. The 2003 survey showed low-relief ground. Surveys and photographs by 2016 documented troughs over thawing ice wedges. The authors report approximately 60 cm of maximum surface subsidence at Green Cabin, while Figure 1c labels one pictured trough 67 cm. These are measures of local surface relief and settlement over the observation interval. They do not give an annual melt rate or a loss of ice volume.

## Scope And Provenance

Assess the Green Cabin permafrost borehole and polygonal terrain on Banks Island.

Selection: GOLD ecosystem 7802 identifies permafrost under tundra, with one organism assertion and 106 biosample assertions in the separately indexed source path. Green Cabin is an independent study of frozen mineral soil beneath Arctic tundra. The native permafrost parent and the applied December hierarchy finding remain as reviewed.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.83818dd6ed | data/habitats/terrestrial/permafrost__db55a8c6.yaml | generated | tundra permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.83818dd6ed | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.83818dd6ed | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.83818dd6ed | The native validation passed. |

## Scientific And Domain Assessments

### Measured seasonal temperature ranges within frozen soil and local field evidence of subsidence

evidence: supported. Targets: habitatmech:GOLD.83818dd6ed.

At 1.5 and 3.0 m below ground, respectively, the observed daily minima and maxima were −21.2 to −1.1 and −18.1 to −3.7 °C in 2011, and −25.6 to −1.2 and −21.7 to −3.9 °C in 2012. The annual temperature range was smaller at 3.0 m in both years. The warmest observed dates were 15 September and 22 October in 2011, and 12 September and 21 October in 2012, at 1.5 and 3.0 m respectively. There were 363 observed days per depth in 2011 and 365 in 2012. These are repeated daily observations within one borehole. All available deep readings in both calendar years were below freezing. The 2003 survey showed low-relief ground. Surveys and photographs by 2016 documented troughs over thawing ice wedges. The authors report approximately 60 cm of maximum surface subsidence at Green Cabin, while Figure 1c labels one pictured trough 67 cm. These are measures of local surface relief and settlement over the observation interval. They do not give an annual melt rate or a loss of ice volume. The permafrost temperature comparison uses deep sensors installed in 2010. The authors report average maximum seasonal thaw of 85 cm in mineral soil beside the wedges. Their thaw-front crossings use thermal profiles and a separately measured initial wedge-top depth. Subsidence and thermal observations are from one monitored site; the deep sensors did not measure wedge-ice melt directly. Warm summers coincided with thaw and settlement, without an assigned warming treatment. Surface relief was assessed by repeat surveys, photographs and photogrammetry. The study does not provide a common benchmark time series for every trough.

## Findings

### F1: Tundra permafrost lacks a measured in-place thermal and ice-wedge field comparison

minor / open / confirmed; issue key: green-cabin-tundra-permafrost.

The retained Barrow study measures CO2 production by thawed, homogenized permafrost-horizon material during laboratory incubation. It contains no direct field measurements of the deep frozen soil temperature or changing ice-wedge trough relief.

## Recommended Actions And Acceptance Checks

### ACT1

Append the separately sourced frozen-ground temperature and ice-wedge terrain observations at Green Cabin.

- Retain the Barrow incubation graph, its historical events and the native soil and permafrost identity.
- Read back the 1.5- and 3.0-m daily extrema, observation counts, and the two published descriptions of local settlement.
- Verify the native canary, direct field evidence, unchanged earlier graph and source records.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/permafrost__db55a8c6.yaml; Native tundra soil permafrost and source occurrence | supports | GOLD ecosystem 7802 identifies permafrost under tundra, with one organism assertion and 106 biosample assertions in the separately indexed source path. Green Cabin is an independent study of frozen mineral soil beneath Arctic tundra. The native permafrost parent and the applied December hierarchy finding remain as reviewed. |
| E2 | curation/causal_graphs/permafrost__db55a8c6.yaml; Existing Barrow permafrost incubation | supports | The retained Barrow study measures CO2 production by thawed, homogenized permafrost-horizon material during laboratory incubation. It contains no direct field measurements of the deep frozen soil temperature or changing ice-wedge trough relief. |
| E3 | reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml; December applied permafrost identity review | supports | GOLD ecosystem 7802 identifies permafrost under tundra, with one organism assertion and 106 biosample assertions in the separately indexed source path. Green Cabin is an independent study of frozen mineral soil beneath Arctic tundra. The native permafrost parent and the applied December hierarchy finding remain as reviewed. |
| E4 | DOI:10.1029/2019GL082187; Sections 2, 3.1 and 3.2, Figures 1 and 3c, Green Cabin | supports | Green Cabin on Banks Island, Northwest Territories, Canada, had sandy-silt tundra soil and a polygon network with shallow wedge ice. The researchers located the initial wedge tops in soil pits and monitored ground temperatures in adjacent boreholes. Their 2003 and 2016 photographs and repeat field surveys document terrain change near the station. GTN-P identifies the tundra station as CA 190 and archives daily soil temperatures for the frost-boil borehole. The 2003 survey showed low-relief ground. Surveys and photographs by 2016 documented troughs over thawing ice wedges. The authors report approximately 60 cm of maximum surface subsidence at Green Cabin, while Figure 1c labels one pictured trough 67 cm. These are measures of local surface relief and settlement over the observation interval. They do not give an annual melt rate or a loss of ice volume. |
| E5 | https://data.gtn-p.org/view/pt/1107; Investigator workbooks at permafrost.gi.alaska.edu/site/bis compared with GTN-P dataset 1348 | supports | Both original workbooks contain daily deep-soil temperatures for the Banks Island frost-boil site. The readings match all 1,456 nonempty 2011 and 2012 GTN-P entries at 1.5 and 3 m. |
| E6 | https://data.gtn-p.org/view/pt/1107; Borehole 1107, dataset 1348; frost-boil daily Ground Temperature, 1.5 and 3.0 m, calendar years 2011 and 2012 | supports | At 1.5 and 3.0 m below ground, respectively, the observed daily minima and maxima were −21.2 to −1.1 and −18.1 to −3.7 °C in 2011, and −25.6 to −1.2 and −21.7 to −3.9 °C in 2012. The annual temperature range was smaller at 3.0 m in both years. The warmest observed dates were 15 September and 22 October in 2011, and 12 September and 21 October in 2012, at 1.5 and 3.0 m respectively. There were 363 observed days per depth in 2011 and 365 in 2012. These are repeated daily observations within one borehole. All available deep readings in both calendar years were below freezing. |

## Limits And Additional Notes

- GOLD ecosystem 7802 identifies permafrost under tundra, with one organism assertion and 106 biosample assertions in the separately indexed source path. Green Cabin is an independent study of frozen mineral soil beneath Arctic tundra. The native permafrost parent and the applied December hierarchy finding remain as reviewed.
- The permafrost temperature comparison uses deep sensors installed in 2010. The authors report average maximum seasonal thaw of 85 cm in mineral soil beside the wedges. Their thaw-front crossings use thermal profiles and a separately measured initial wedge-top depth. Subsidence and thermal observations are from one monitored site; the deep sensors did not measure wedge-ice melt directly. Warm summers coincided with thaw and settlement, without an assigned warming treatment. Surface relief was assessed by repeat surveys, photographs and photogrammetry. The study does not provide a common benchmark time series for every trough.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T154456Z-green-cabin-tundra-permafrost
kind: record
repository: CultureBotAI/HabitatMech
title: Frozen tundra soil temperature and ice-wedge terrain change at Green Cabin
started_at: '2026-12-16T15:32:38.694882Z'
finished_at: '2026-12-16T15:44:56.091477Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: An independent reader verified the Green Cabin 2003 and 2016
    comparison, the figure and Results settlement values, the adjacent thermal measurements
    and their relation to seasonal thaw. A separate calculation from the 1348 CSV
    reproduced both annual extrema at each depth and all four dates of the highest
    observed temperatures.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Green Cabin on Banks Island, Northwest Territories, Canada, had sandy-silt
  tundra soil and a polygon network with shallow wedge ice. The researchers located
  the initial wedge tops in soil pits and monitored ground temperatures in adjacent
  boreholes. Their 2003 and 2016 photographs and repeat field surveys document terrain
  change near the station. GTN-P identifies the tundra station as CA 190 and archives
  daily soil temperatures for the frost-boil borehole. At 1.5 and 3.0 m below ground,
  respectively, the observed daily minima and maxima were −21.2 to −1.1 and −18.1
  to −3.7 °C in 2011, and −25.6 to −1.2 and −21.7 to −3.9 °C in 2012. The annual temperature
  range was smaller at 3.0 m in both years. The warmest observed dates were 15 September
  and 22 October in 2011, and 12 September and 21 October in 2012, at 1.5 and 3.0
  m respectively. There were 363 observed days per depth in 2011 and 365 in 2012.
  These are repeated daily observations within one borehole. All available deep readings
  in both calendar years were below freezing. The 2003 survey showed low-relief ground.
  Surveys and photographs by 2016 documented troughs over thawing ice wedges. The
  authors report approximately 60 cm of maximum surface subsidence at Green Cabin,
  while Figure 1c labels one pictured trough 67 cm. These are measures of local surface
  relief and settlement over the observation interval. They do not give an annual
  melt rate or a loss of ice volume.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/permafrost__db55a8c6.yaml
    sha256: 011a73296a00f14d4525d1a8418615525dd01e69f29ec977f9416ec2369a21ed
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml
    sha256: 6f217e0d84d2f6df37369d9ae924b685010056dd5651a833def2be23ef560f07
    role: context
targets:
- target_id: habitatmech:GOLD.83818dd6ed
  label: tundra permafrost
  path: data/habitats/terrestrial/permafrost__db55a8c6.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__db55a8c6.yaml
    role: Authoritative study graph
scope:
  description: Assess the Green Cabin permafrost borehole and polygonal terrain on
    Banks Island.
  selection: GOLD ecosystem 7802 identifies permafrost under tundra, with one organism
    assertion and 106 biosample assertions in the separately indexed source path.
    Green Cabin is an independent study of frozen mineral soil beneath Arctic tundra.
    The native permafrost parent and the applied December hierarchy finding remain
    as reviewed.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.83818dd6ed
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/permafrost__db55a8c6.yaml
  locator: Native tundra soil permafrost and source occurrence
  summary: GOLD ecosystem 7802 identifies permafrost under tundra, with one organism
    assertion and 106 biosample assertions in the separately indexed source path.
    Green Cabin is an independent study of frozen mineral soil beneath Arctic tundra.
    The native permafrost parent and the applied December hierarchy finding remain
    as reviewed.
  snapshot_sha256: 011a73296a00f14d4525d1a8418615525dd01e69f29ec977f9416ec2369a21ed
  accessed_at: '2026-12-16T15:44:56.091477Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/permafrost__db55a8c6.yaml
  locator: Existing Barrow permafrost incubation
  summary: The retained Barrow study measures CO2 production by thawed, homogenized
    permafrost-horizon material during laboratory incubation. It contains no direct
    field measurements of the deep frozen soil temperature or changing ice-wedge trough
    relief.
  snapshot_sha256: 647ac20ff773855f03ef4e689d0a8909e326cb45eb7a0b52cdb8de35b1e1b765
  accessed_at: '2026-12-16T15:44:56.091477Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml
  locator: December applied permafrost identity review
  summary: GOLD ecosystem 7802 identifies permafrost under tundra, with one organism
    assertion and 106 biosample assertions in the separately indexed source path.
    Green Cabin is an independent study of frozen mineral soil beneath Arctic tundra.
    The native permafrost parent and the applied December hierarchy finding remain
    as reviewed.
  snapshot_sha256: 6f217e0d84d2f6df37369d9ae924b685010056dd5651a833def2be23ef560f07
  accessed_at: '2026-12-16T15:44:56.091477Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1029/2019GL082187
  locator: Sections 2, 3.1 and 3.2, Figures 1 and 3c, Green Cabin
  summary: Green Cabin on Banks Island, Northwest Territories, Canada, had sandy-silt
    tundra soil and a polygon network with shallow wedge ice. The researchers located
    the initial wedge tops in soil pits and monitored ground temperatures in adjacent
    boreholes. Their 2003 and 2016 photographs and repeat field surveys document terrain
    change near the station. GTN-P identifies the tundra station as CA 190 and archives
    daily soil temperatures for the frost-boil borehole. The 2003 survey showed low-relief
    ground. Surveys and photographs by 2016 documented troughs over thawing ice wedges.
    The authors report approximately 60 cm of maximum surface subsidence at Green
    Cabin, while Figure 1c labels one pictured trough 67 cm. These are measures of
    local surface relief and settlement over the observation interval. They do not
    give an annual melt rate or a loss of ice volume.
  snapshot_sha256: 936c8dbea1ab64386a0d7d1e04c8426ea4eb7062b1a565793a3b4c202bdffc2e
  accessed_at: '2026-12-16T15:44:56.091477Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://data.gtn-p.org/view/pt/1107
  locator: Investigator workbooks at permafrost.gi.alaska.edu/site/bis compared with
    GTN-P dataset 1348
  summary: Both original workbooks contain daily deep-soil temperatures for the Banks
    Island frost-boil site. The readings match all 1,456 nonempty 2011 and 2012 GTN-P
    entries at 1.5 and 3 m.
  snapshot_sha256: 8c022c937c6278d87fe46ac48eedf1922fedf9e470a5b1d20cdcacd1e36473ab
  accessed_at: '2026-12-16T15:44:56.091477Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://data.gtn-p.org/view/pt/1107
  locator: Borehole 1107, dataset 1348; frost-boil daily Ground Temperature, 1.5 and
    3.0 m, calendar years 2011 and 2012
  summary: At 1.5 and 3.0 m below ground, respectively, the observed daily minima
    and maxima were −21.2 to −1.1 and −18.1 to −3.7 °C in 2011, and −25.6 to −1.2
    and −21.7 to −3.9 °C in 2012. The annual temperature range was smaller at 3.0
    m in both years. The warmest observed dates were 15 September and 22 October in
    2011, and 12 September and 21 October in 2012, at 1.5 and 3.0 m respectively.
    There were 363 observed days per depth in 2011 and 365 in 2012. These are repeated
    daily observations within one borehole. All available deep readings in both calendar
    years were below freezing.
  snapshot_sha256: 952f4c70dfde1393d46f1728495350a743a18faa4938779d9b69b29e1a271010
  accessed_at: '2026-12-16T15:44:56.091477Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/permafrost__db55a8c6.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/green-cabin-tundra-permafrost/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/green-cabin-tundra-permafrost/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/green-cabin-tundra-permafrost/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured seasonal temperature ranges within frozen soil and local field evidence
    of subsidence
  outcome: supported
  summary: At 1.5 and 3.0 m below ground, respectively, the observed daily minima
    and maxima were −21.2 to −1.1 and −18.1 to −3.7 °C in 2011, and −25.6 to −1.2
    and −21.7 to −3.9 °C in 2012. The annual temperature range was smaller at 3.0
    m in both years. The warmest observed dates were 15 September and 22 October in
    2011, and 12 September and 21 October in 2012, at 1.5 and 3.0 m respectively.
    There were 363 observed days per depth in 2011 and 365 in 2012. These are repeated
    daily observations within one borehole. All available deep readings in both calendar
    years were below freezing. The 2003 survey showed low-relief ground. Surveys and
    photographs by 2016 documented troughs over thawing ice wedges. The authors report
    approximately 60 cm of maximum surface subsidence at Green Cabin, while Figure
    1c labels one pictured trough 67 cm. These are measures of local surface relief
    and settlement over the observation interval. They do not give an annual melt
    rate or a loss of ice volume. The permafrost temperature comparison uses deep
    sensors installed in 2010. The authors report average maximum seasonal thaw of
    85 cm in mineral soil beside the wedges. Their thaw-front crossings use thermal
    profiles and a separately measured initial wedge-top depth. Subsidence and thermal
    observations are from one monitored site; the deep sensors did not measure wedge-ice
    melt directly. Warm summers coincided with thaw and settlement, without an assigned
    warming treatment. Surface relief was assessed by repeat surveys, photographs
    and photogrammetry. The study does not provide a common benchmark time series
    for every trough.
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: green-cabin-tundra-permafrost
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Tundra permafrost lacks a measured in-place thermal and ice-wedge field comparison
  description: The retained Barrow study measures CO2 production by thawed, homogenized
    permafrost-horizon material during laboratory incubation. It contains no direct
    field measurements of the deep frozen soil temperature or changing ice-wedge trough
    relief.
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
  - habitatmech:GOLD.83818dd6ed
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__db55a8c6.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the separately sourced frozen-ground temperature and ice-wedge
    terrain observations at Green Cabin.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the Barrow incubation graph, its historical events and the native soil
    and permafrost identity.
  - Read back the 1.5- and 3.0-m daily extrema, observation counts, and the two published
    descriptions of local settlement.
  - Verify the native canary, direct field evidence, unchanged earlier graph and source
    records.
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__db55a8c6.yaml
    role: Authoritative study graph
limitations:
- GOLD ecosystem 7802 identifies permafrost under tundra, with one organism assertion
  and 106 biosample assertions in the separately indexed source path. Green Cabin
  is an independent study of frozen mineral soil beneath Arctic tundra. The native
  permafrost parent and the applied December hierarchy finding remain as reviewed.
- The permafrost temperature comparison uses deep sensors installed in 2010. The authors
  report average maximum seasonal thaw of 85 cm in mineral soil beside the wedges.
  Their thaw-front crossings use thermal profiles and a separately measured initial
  wedge-top depth. Subsidence and thermal observations are from one monitored site;
  the deep sensors did not measure wedge-ice melt directly. Warm summers coincided
  with thaw and settlement, without an assigned warming treatment. Surface relief
  was assessed by repeat surveys, photographs and photogrammetry. The study does not
  provide a common benchmark time series for every trough.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T115342Z-permafrost-variants-current-applied-followup
  relationship: The applied December review verified source-qualified permafrost identity
    and incubation scope. This study compares field measurements at a different site.
```
