# Review imposed wetting and depth-resolved pressure transmission in saprolite

- Review: 20261218T114806Z-watkinsville-saprolite-irrigation-and-pressure-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T11:46:04.419084Z
- Finished UTC: 2026-12-18T11:48:06.734679Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A surface water pulse raised matric pressure throughout an intact unsaturated saprolite column. The pressure rise diminished and peaked later with depth. In two other columns, bulk water content remained steady during individual pulses and chloride breakthrough took days.

## Scope And Provenance

The frozen GOLD saprolite material maps exactly to ENVO:03600016. This study describes three intact saprolite columns from one Georgia pit. Its pressure, water-content and tracer observations apply to the experimental columns. The frozen source path identifies a saprolite–bedrock interface setting and gives no Georgia site identity.

Selection: The frozen GOLD saprolite material maps exactly to ENVO:03600016. This study describes three intact saprolite columns from one Georgia pit. Its pressure, water-content and tracer observations apply to the experimental columns. The frozen source path identifies a saprolite–bedrock interface setting and gives no Georgia site identity.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7fc76f6d40f2e4552d35d40244c32bb3f1371304.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03600016 | data/habitats/terrestrial/saprolite.yaml | generated | saprolite |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:03600016 | The native validation passed. |
| overlay | passed | True | ENVO:03600016 | The native validation passed. |
| strict | passed | True | ENVO:03600016 | The native validation passed. |

## Scientific And Domain Assessments

### Observed pressure response and chloride transport under surface water pulses

graph: concern. Targets: ENVO:03600016.

Rasmussen and colleagues applied repeated surface water pulses to three intact sandy-loam saprolite columns from a single pit near Watkinsville, Georgia. The material came from weathered Athens Gneiss at 1.6–2.0 m beneath Cecil soil. The columns were unsaturated during the experiment. The authors did not report the field water-table depth. In column 3, a surface irrigation pulse during cycle B5 raised water pressure head by a maximum of 15.28, 9.91, 5.94 and 2.35 cm of water at 7, 17, 24 and 34 cm depth, respectively (Figure 5 and Table 6). The four depths are positions within one intact column. After the cycle B5 pulse in column 3, pressure peaks at 7, 17, 24 and 34 cm occurred at 5.08, 6.75, 9.42 and 18.17 min, respectively (Figure 5 and Table 6). These are elapsed times of maximum pressure response. The authors separately calculated wave velocity from depth divided by that time. In columns 1 and 2, time-domain reflectometry showed a steady volumetric water content of 0.44 ± 0.01 cm³/cm³ during periodic irrigation. The investigators reported no substantial change after individual pulses (Table 2 and Results, pp. 80–81). The paper gives no significance test for this observation or definition of the reported spread. In the two columns that received a chloride tracer, half the observed chloride mass passed 13 and 25 cm after 2.17 and 7.99 days in column 1 and after 3.50 and 9.89 days in column 2. At 38 cm the corresponding time was 18.64 days in column 2 (Figure 2 and Table 5). The denominator is the chloride mass observed at each depth. Column 3 supplied the separate pressure-peak series.

## Findings

### F1: Saprolite lacks the experimentally observed pressure response to a surface water pulse

minor / open / confirmed; issue key: watkinsville-saprolite-irrigation-and-pressure-response.

The two field-profile graphs describe weathering and spatial associations. The existing incubation tests chemical amendments. None gives a measured matric pressure response to imposed wetting.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured depth-dependent pressure rise and delay under imposed wetting, with the separate water-content and chloride observations.

- Match the native saprolite material and confirm the three predecessor graphs.
- Check peak amplitude and timing against the four depths of the same pressure core.
- Separate the two tracer columns, the field source and derived velocities from the observed pressure response.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.2136/sssaj2000.64175x; Methods and Tables 2–3, pp. 78–81 | supports | Rasmussen and colleagues applied repeated surface water pulses to three intact sandy-loam saprolite columns from a single pit near Watkinsville, Georgia. The material came from weathered Athens Gneiss at 1.6–2.0 m beneath Cecil soil. The columns were unsaturated during the experiment. The authors did not report the field water-table depth. In columns 1 and 2, time-domain reflectometry showed a steady volumetric water content of 0.44 ± 0.01 cm³/cm³ during periodic irrigation. The investigators reported no substantial change after individual pulses (Table 2 and Results, pp. 80–81). The paper gives no significance test for this observation or definition of the reported spread. |
| E2 | https://doi.org/10.2136/sssaj2000.64175x; Figures 4–5 and Table 6, pp. 82–83, cycle B5 | supports | In column 3, a surface irrigation pulse during cycle B5 raised water pressure head by a maximum of 15.28, 9.91, 5.94 and 2.35 cm of water at 7, 17, 24 and 34 cm depth, respectively (Figure 5 and Table 6). The four depths are positions within one intact column. After the cycle B5 pulse in column 3, pressure peaks at 7, 17, 24 and 34 cm occurred at 5.08, 6.75, 9.42 and 18.17 min, respectively (Figure 5 and Table 6). These are elapsed times of maximum pressure response. The authors separately calculated wave velocity from depth divided by that time. |
| E3 | https://doi.org/10.2136/sssaj2000.64175x; Figure 2 and Table 5, pp. 81 and 83 | supports | In the two columns that received a chloride tracer, half the observed chloride mass passed 13 and 25 cm after 2.17 and 7.99 days in column 1 and after 3.50 and 9.89 days in column 2. At 38 cm the corresponding time was 18.64 days in column 2 (Figure 2 and Table 5). The denominator is the chloride mass observed at each depth. Column 3 supplied the separate pressure-peak series. |

## Limits And Additional Notes

- The study drew three intact columns from one pit. The four-depth pressure response was recorded in one column. The paper supplied no field water-table level.
- Chloride breakthrough times use the observed tracer mass at each depth in two other columns.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T114806Z-watkinsville-saprolite-irrigation-and-pressure-response
kind: record
repository: CultureBotAI/HabitatMech
title: Review imposed wetting and depth-resolved pressure transmission in saprolite
started_at: '2026-12-18T11:46:04.419084Z'
finished_at: '2026-12-18T11:48:06.734679Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked Table 6 against Figure 5 and
    distinguished the directly observed peak times from chloride travel in separate
    columns.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A surface water pulse raised matric pressure throughout an intact unsaturated
  saprolite column. The pressure rise diminished and peaked later with depth. In two
  other columns, bulk water content remained steady during individual pulses and chloride
  breakthrough took days.
source:
  git_revision: 7fc76f6d40f2e4552d35d40244c32bb3f1371304
  state: git_commit
  inputs:
  - path: curation/causal_graphs/saprolite.yaml
    sha256: 1b83672c7fa41fee59fc3401efa57a3ae0b88011d5a427355c221fd3b823a67e
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/saprolite.yaml
    sha256: 164ee95afcc3444edae94d07ba852a43fffa1ffffb87092113ce84e855732ef8
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261218T095313Z-lich-saprolite-alteration-and-clay-illuviation/review.yaml
    sha256: ae3b57ee25b272e22759063aa10251e8d01d7eec5c0a1eb9d2acf71613755a25
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:03600016
  label: saprolite
  path: data/habitats/terrestrial/saprolite.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite.yaml
    role: Authoritative study graph
scope:
  description: The frozen GOLD saprolite material maps exactly to ENVO:03600016. This
    study describes three intact saprolite columns from one Georgia pit. Its pressure,
    water-content and tracer observations apply to the experimental columns. The frozen
    source path identifies a saprolite–bedrock interface setting and gives no Georgia
    site identity.
  selection: The frozen GOLD saprolite material maps exactly to ENVO:03600016. This
    study describes three intact saprolite columns from one Georgia pit. Its pressure,
    water-content and tracer observations apply to the experimental columns. The frozen
    source path identifies a saprolite–bedrock interface setting and gives no Georgia
    site identity.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:03600016
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2000.64175x
  locator: Methods and Tables 2–3, pp. 78–81
  summary: Rasmussen and colleagues applied repeated surface water pulses to three
    intact sandy-loam saprolite columns from a single pit near Watkinsville, Georgia.
    The material came from weathered Athens Gneiss at 1.6–2.0 m beneath Cecil soil.
    The columns were unsaturated during the experiment. The authors did not report
    the field water-table depth. In columns 1 and 2, time-domain reflectometry showed
    a steady volumetric water content of 0.44 ± 0.01 cm³/cm³ during periodic irrigation.
    The investigators reported no substantial change after individual pulses (Table
    2 and Results, pp. 80–81). The paper gives no significance test for this observation
    or definition of the reported spread.
  snapshot_sha256: e0531654bf5e8dc1b82fc45480d0cbd4637db8e8490685262f22b1c65fba0ce8
  accessed_at: '2026-12-18T11:48:06.734679Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2000.64175x
  locator: Figures 4–5 and Table 6, pp. 82–83, cycle B5
  summary: In column 3, a surface irrigation pulse during cycle B5 raised water pressure
    head by a maximum of 15.28, 9.91, 5.94 and 2.35 cm of water at 7, 17, 24 and 34
    cm depth, respectively (Figure 5 and Table 6). The four depths are positions within
    one intact column. After the cycle B5 pulse in column 3, pressure peaks at 7,
    17, 24 and 34 cm occurred at 5.08, 6.75, 9.42 and 18.17 min, respectively (Figure
    5 and Table 6). These are elapsed times of maximum pressure response. The authors
    separately calculated wave velocity from depth divided by that time.
  snapshot_sha256: e0531654bf5e8dc1b82fc45480d0cbd4637db8e8490685262f22b1c65fba0ce8
  accessed_at: '2026-12-18T11:48:06.734679Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2000.64175x
  locator: Figure 2 and Table 5, pp. 81 and 83
  summary: In the two columns that received a chloride tracer, half the observed chloride
    mass passed 13 and 25 cm after 2.17 and 7.99 days in column 1 and after 3.50 and
    9.89 days in column 2. At 38 cm the corresponding time was 18.64 days in column
    2 (Figure 2 and Table 5). The denominator is the chloride mass observed at each
    depth. Column 3 supplied the separate pressure-peak series.
  snapshot_sha256: e0531654bf5e8dc1b82fc45480d0cbd4637db8e8490685262f22b1c65fba0ce8
  accessed_at: '2026-12-18T11:48:06.734679Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/saprolite.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600016
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/watkinsville-saprolite-irrigation-and-pressure-response/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600016
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/watkinsville-saprolite-irrigation-and-pressure-response/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/watkinsville-saprolite-irrigation-and-pressure-response/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600016
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Observed pressure response and chloride transport under surface water pulses
  outcome: concern
  summary: Rasmussen and colleagues applied repeated surface water pulses to three
    intact sandy-loam saprolite columns from a single pit near Watkinsville, Georgia.
    The material came from weathered Athens Gneiss at 1.6–2.0 m beneath Cecil soil.
    The columns were unsaturated during the experiment. The authors did not report
    the field water-table depth. In column 3, a surface irrigation pulse during cycle
    B5 raised water pressure head by a maximum of 15.28, 9.91, 5.94 and 2.35 cm of
    water at 7, 17, 24 and 34 cm depth, respectively (Figure 5 and Table 6). The four
    depths are positions within one intact column. After the cycle B5 pulse in column
    3, pressure peaks at 7, 17, 24 and 34 cm occurred at 5.08, 6.75, 9.42 and 18.17
    min, respectively (Figure 5 and Table 6). These are elapsed times of maximum pressure
    response. The authors separately calculated wave velocity from depth divided by
    that time. In columns 1 and 2, time-domain reflectometry showed a steady volumetric
    water content of 0.44 ± 0.01 cm³/cm³ during periodic irrigation. The investigators
    reported no substantial change after individual pulses (Table 2 and Results, pp.
    80–81). The paper gives no significance test for this observation or definition
    of the reported spread. In the two columns that received a chloride tracer, half
    the observed chloride mass passed 13 and 25 cm after 2.17 and 7.99 days in column
    1 and after 3.50 and 9.89 days in column 2. At 38 cm the corresponding time was
    18.64 days in column 2 (Figure 2 and Table 5). The denominator is the chloride
    mass observed at each depth. Column 3 supplied the separate pressure-peak series.
  target_ids:
  - ENVO:03600016
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: watkinsville-saprolite-irrigation-and-pressure-response
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Saprolite lacks the experimentally observed pressure response to a surface
    water pulse
  description: The two field-profile graphs describe weathering and spatial associations.
    The existing incubation tests chemical amendments. None gives a measured matric
    pressure response to imposed wetting.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:03600016
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured depth-dependent pressure rise and delay under imposed
    wetting, with the separate water-content and chloride observations.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the native saprolite material and confirm the three predecessor graphs.
  - Check peak amplitude and timing against the four depths of the same pressure core.
  - Separate the two tracer columns, the field source and derived velocities from
    the observed pressure response.
  target_ids:
  - ENVO:03600016
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite.yaml
    role: Authoritative study graph
limitations:
- The study drew three intact columns from one pit. The four-depth pressure response
  was recorded in one column. The paper supplied no field water-table level.
- Chloride breakthrough times use the observed tracer mass at each depth in two other
  columns.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T095313Z-lich-saprolite-alteration-and-clay-illuviation
  relationship: follows_up
```
