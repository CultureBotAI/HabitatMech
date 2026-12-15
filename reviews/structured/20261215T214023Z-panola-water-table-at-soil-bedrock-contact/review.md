# Transient groundwater at the soil–bedrock contact on the Panola hillslope

- Review: 20261215T214023Z-panola-water-table-at-soil-bedrock-contact
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:38:33.649048Z
- Finished UTC: 2026-12-15T21:40:23.362976Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the Panola site in Georgia, a crest gauge four metres upslope of a research trench recorded no rise during 17–21 March 2002 and a maximum height above 20 and at most 40 cm during 27 March–8 April. A recording well at the same grid point detected water after the 30 March evening storm and fell below its registering range by 1 April.

## Scope And Provenance

The near-trench contact at grid position 14.4 in the 2002 Panola field campaign.

Selection: At this grid position the study measured the water table above the bedrock contact and documented the geology of the monitored hillslope.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ae667ac490aab4ed66ac63b2cf45bf8745919f6e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1d9982b7bf | data/habitats/terrestrial/soil_bedrock_interface.yaml | generated | soil-bedrock interface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | habitatmech:GOLD.1d9982b7bf | The existing record passed validation. |
| Candidate overlay | passed | True | habitatmech:GOLD.1d9982b7bf | The proposed overlay passed validation. |
| Projected record | passed | True | habitatmech:GOLD.1d9982b7bf | The projected record passed strict validation. |
| Complete native projection | passed | True | habitatmech:GOLD.1d9982b7bf | Only the target owner changed among 3,218 records. The prior assay, history and all paths were preserved. |
| Original field records | passed | True | habitatmech:GOLD.1d9982b7bf | The selected coordinate pair, dates, two crest-gauge bins and three co-located recording-well detections were checked in the original workbooks. |

## Scientific And Domain Assessments

### The near-trench contact

identity: supported. Targets: habitatmech:GOLD.1d9982b7bf.

The site material fits the independent interface example. Saprolite was encountered in an upslope section. The source describes competent rock at the trench. The original GOLD node IDs do not identify a Panola station.

### Two instruments resolve the field response

graph: supported. Targets: habitatmech:GOLD.1d9982b7bf.

The crest gauge constrains the maximum height for a reading interval. The well record supplies event timing. Only the crest reading is used for numerical height. The March storm was a natural event.

### Separate field and laboratory studies

completeness: supported. Targets: habitatmech:GOLD.1d9982b7bf.

The March observations add a field hydrology study to a record with an existing laboratory experiment. The accompanying data publication and geology report describe the same field site.

## Findings

### F1: Transient water at the monitored soil–bedrock contact is unrepresented

minor / open / confirmed; issue key: gold-1d9982b7bf-panola-interface-water-table.

The existing assay concerns an interface-derived isolate. Separate Panola field instruments measured the water table at the soil–bedrock contact before and after the March 2002 storm.

## Recommended Actions And Acceptance Checks

### ACT1

Append the measured Panola contact response to the current interface overlay and record its native event and history.

- Check the station offset, reading intervals, individual observations and 7.5 cm blind zone against the original tables.
- Preserve the previous assay, all curation histories, the three GOLD node IDs and every unrelated owner. Confirm the forced canary against the reviewed projection.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_bedrock_interface.yaml; Native label, definition, three GOLD ecosystem node IDs and earlier basalt assay | supports | The native system is the contact between the base of a soil profile and underlying unweathered or incipiently weathered bedrock. The archived path has three ecosystem node IDs. Its laboratory study tested a preparation derived from an isolate. |
| E2 | reviews/structured/20261215T113647Z-basalt-interface-silicon-assay/review.yaml; Earlier silicon assay and evidence classification review | supports | The previous graph has a correctly attributed laboratory result. Its evidence classification and history should be retained. |
| E3 | https://doi.org/10.1029/2004WR003800; Methods ¶¶8–10, Figs. 2 and 6b, March 30 rainfall and recording wells | supports | Crest gauges were installed at auger refusal on the soil–bedrock contact. After two periods of rain, an intense evening thunderstorm occurred on 30 March 2002. Figure 6b includes the response of well 14.4. |
| E4 | https://doi.org/10.1002/hyp.6265; Study area, p. 752, instrument installations and exposed trench | supports | During installation on the trenched hillslope, the only identified saprolite occurred 20–22 m upslope. Rock at the trench base was competent. These site observations support the contact interpretation at the selected downslope point four metres from the trench. |
| E5 | https://doi.org/10.1029/2007WR006299; Methods §3.3, pp. 2–3; Table S2 and Data Set S2 instrument conventions | supports | The authors distinguish interval maxima measured by 135 crest gauges from the temporal record of 29 wells. A recording well cannot distinguish water levels below the 7.5 cm blind zone. The named storms and field instruments are from the study described in the 2006 article. |
| E6 | https://www.sfu.ca/PanolaData/Max_Water_Table_Maps.XLS; Panola max water level sheet, A30/B30, J30/L30, heading rows 5–12 | supports | The point at (14, 4) m recorded bin 1, no rise, during 17–21 March. The 27 March–8 April interval recorded bin 4, greater than 20 and at most 40 cm. The worksheet identifies 30 March as the named storm for the latter period. |
| E7 | https://www.sfu.ca/PanolaData/Water_Table_Recording_Wells.XLS; METADATA row 6 and Wells sheet H24295, H24319 and H24631 with paired column G timestamps | supports | The co-located well was below its registering range at 22:03 on 30 March, within range at 00:03 on 31 March and below range at 02:03 on 1 April. Detection and recession can be read directly from the recording. The quantitative height bracket comes from the independent crest reading at that grid position. |

## Limits And Additional Notes

- The crest gauge reports a maximum for the full interval. The recording well provides separate timing at the same mapped point. Below-range readings do not prove a completely dry soil–rock contact.
- The data description and the magnitude of positive raw logger values do not agree on their physical scale. Only the registered versus censored state is used from the time series.
- The March event was observed on one hillslope. It establishes no universal rainfall threshold, no measured subsurface flux across the contact and no experimental allocation.
- This independent example does not identify an archived GOLD specimen or quantify rock weathering at the specific gauge.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214023Z-panola-water-table-at-soil-bedrock-contact
kind: record
repository: CultureBotAI/HabitatMech
title: Transient groundwater at the soil–bedrock contact on the Panola hillslope
started_at: '2026-12-15T21:38:33.649048Z'
finished_at: '2026-12-15T21:40:23.362976Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the journal reports, original plotted hydrograph
    and two archived instrument workbooks. A second reader independently checked the
    contact and gauge placement, interval dates, bin definitions and values in the
    crest data.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the Panola site in Georgia, a crest gauge four metres upslope of a research
  trench recorded no rise during 17–21 March 2002 and a maximum height above 20 and
  at most 40 cm during 27 March–8 April. A recording well at the same grid point detected
  water after the 30 March evening storm and fell below its registering range by 1
  April.
source:
  git_revision: ae667ac490aab4ed66ac63b2cf45bf8745919f6e
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil_bedrock_interface.yaml
    sha256: 5c436c66f6340e706223d1042d77c255e68eca99af7ae37d25301fb7db50596b
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/soil_bedrock_interface.yaml
    sha256: 8549d95442192e6ae035b46b2002ec40efb70e2b6780ebbbc19bf0d5ae58d2b1
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml
    sha256: 96d4706d351922993e2d111ec4c89dbfeffccdbce964c3e9b7fdec39dd97c1df
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: reviews/structured/20261214T011145Z-fifty-three-owners-corrected-applied-followup/review.yaml
    sha256: 932276131faf005b73ca66d7e93f4be222944a39d5eae29c3df073b1f1f0e1bc
    role: context
  - path: reviews/structured/20261215T113647Z-basalt-interface-silicon-assay/review.yaml
    sha256: 975b67fc13ea7a9c61652dd9098f269a3fbeec48f1d35c2f58cfdb3ae8d792ec
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.1d9982b7bf
  label: soil-bedrock interface
  path: data/habitats/terrestrial/soil_bedrock_interface.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Maintained causal overlay for the soil–bedrock interface
scope:
  description: The near-trench contact at grid position 14.4 in the 2002 Panola field
    campaign.
  selection: At this grid position the study measured the water table above the bedrock
    contact and documented the geology of the monitored hillslope.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1d9982b7bf
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_bedrock_interface.yaml
  locator: Native label, definition, three GOLD ecosystem node IDs and earlier basalt
    assay
  accessed_at: '2026-12-15T21:40:23.362976Z'
  support: supports
  summary: The native system is the contact between the base of a soil profile and
    underlying unweathered or incipiently weathered bedrock. The archived path has
    three ecosystem node IDs. Its laboratory study tested a preparation derived from
    an isolate.
  snapshot_sha256: 8549d95442192e6ae035b46b2002ec40efb70e2b6780ebbbc19bf0d5ae58d2b1
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261215T113647Z-basalt-interface-silicon-assay/review.yaml
  locator: Earlier silicon assay and evidence classification review
  accessed_at: '2026-12-15T21:40:23.362976Z'
  support: supports
  summary: The previous graph has a correctly attributed laboratory result. Its evidence
    classification and history should be retained.
  snapshot_sha256: 975b67fc13ea7a9c61652dd9098f269a3fbeec48f1d35c2f58cfdb3ae8d792ec
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2004WR003800
  locator: Methods ¶¶8–10, Figs. 2 and 6b, March 30 rainfall and recording wells
  accessed_at: '2026-12-15T21:40:23.362976Z'
  support: supports
  summary: Crest gauges were installed at auger refusal on the soil–bedrock contact.
    After two periods of rain, an intense evening thunderstorm occurred on 30 March
    2002. Figure 6b includes the response of well 14.4.
  snapshot_sha256: 712597105021218db98ca6f9699022c7236dd6bfce5689b01ab405921f778654
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/hyp.6265
  locator: Study area, p. 752, instrument installations and exposed trench
  accessed_at: '2026-12-15T21:40:23.362976Z'
  support: supports
  summary: During installation on the trenched hillslope, the only identified saprolite
    occurred 20–22 m upslope. Rock at the trench base was competent. These site observations
    support the contact interpretation at the selected downslope point four metres
    from the trench.
  snapshot_sha256: eaaf29e2927050040c25fe201344f66667380ca53f9b7f0da6bc14880686fafa
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1029/2007WR006299
  locator: Methods §3.3, pp. 2–3; Table S2 and Data Set S2 instrument conventions
  accessed_at: '2026-12-15T21:40:23.362976Z'
  support: supports
  summary: The authors distinguish interval maxima measured by 135 crest gauges from
    the temporal record of 29 wells. A recording well cannot distinguish water levels
    below the 7.5 cm blind zone. The named storms and field instruments are from the
    study described in the 2006 article.
  snapshot_sha256: cdcafd27f6f930545db367012330911f1aacbd2ba786355329088173aacc0542
- evidence_id: E6
  kind: primary_source
  reference: https://www.sfu.ca/PanolaData/Max_Water_Table_Maps.XLS
  locator: Panola max water level sheet, A30/B30, J30/L30, heading rows 5–12
  accessed_at: '2026-12-15T21:40:23.362976Z'
  support: supports
  summary: The point at (14, 4) m recorded bin 1, no rise, during 17–21 March. The
    27 March–8 April interval recorded bin 4, greater than 20 and at most 40 cm. The
    worksheet identifies 30 March as the named storm for the latter period.
  snapshot_sha256: 6f3c48a554d10d9228a01fc912a117c7252d25838ab1ea7af2bf76b33f389727
- evidence_id: E7
  kind: primary_source
  reference: https://www.sfu.ca/PanolaData/Water_Table_Recording_Wells.XLS
  locator: METADATA row 6 and Wells sheet H24295, H24319 and H24631 with paired column
    G timestamps
  accessed_at: '2026-12-15T21:40:23.362976Z'
  support: supports
  summary: The co-located well was below its registering range at 22:03 on 30 March,
    within range at 00:03 on 31 March and below range at 02:03 on 1 April. Detection
    and recession can be read directly from the recording. The quantitative height
    bracket comes from the independent crest reading at that grid position.
  snapshot_sha256: 2fc6f96bef85c9d72d660e970a57cb835b19640b4b7caf1237f1b4614ef53391
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/terrestrial/soil_bedrock_interface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The existing record passed validation.
- check_id: C2
  name: Candidate overlay
  command: just validate-causal .temp/panola/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The proposed overlay passed validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/panola/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The projected record passed strict validation.
- check_id: C4
  name: Complete native projection
  command: python .temp/panola/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Only the target owner changed among 3,218 records. The prior assay, history
    and all paths were preserved.
- check_id: C5
  name: Original field records
  command: python .temp/panola/read-data.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The selected coordinate pair, dates, two crest-gauge bins and three co-located
    recording-well detections were checked in the original workbooks.
assessments:
- assessment_id: A1
  area: identity
  topic: The near-trench contact
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The site material fits the independent interface example. Saprolite was
    encountered in an upslope section. The source describes competent rock at the
    trench. The original GOLD node IDs do not identify a Panola station.
- assessment_id: A2
  area: graph
  topic: Two instruments resolve the field response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E3
  - E5
  - E6
  - E7
  summary: The crest gauge constrains the maximum height for a reading interval. The
    well record supplies event timing. Only the crest reading is used for numerical
    height. The March storm was a natural event.
- assessment_id: A3
  area: completeness
  topic: Separate field and laboratory studies
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The March observations add a field hydrology study to a record with an
    existing laboratory experiment. The accompanying data publication and geology
    report describe the same field site.
findings:
- finding_id: F1
  issue_key: gold-1d9982b7bf-panola-interface-water-table
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Transient water at the monitored soil–bedrock contact is unrepresented
  description: The existing assay concerns an interface-derived isolate. Separate
    Panola field instruments measured the water table at the soil–bedrock contact
    before and after the March 2002 storm.
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Maintained causal overlay for the soil–bedrock interface
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  - E7
actions:
- action_id: ACT1
  description: Append the measured Panola contact response to the current interface
    overlay and record its native event and history.
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Maintained causal overlay for the soil–bedrock interface
  acceptance_checks:
  - Check the station offset, reading intervals, individual observations and 7.5 cm
    blind zone against the original tables.
  - Preserve the previous assay, all curation histories, the three GOLD node IDs and
    every unrelated owner. Confirm the forced canary against the reviewed projection.
limitations:
- The crest gauge reports a maximum for the full interval. The recording well provides
  separate timing at the same mapped point. Below-range readings do not prove a completely
  dry soil–rock contact.
- The data description and the magnitude of positive raw logger values do not agree
  on their physical scale. Only the registered versus censored state is used from
  the time series.
- The March event was observed on one hillslope. It establishes no universal rainfall
  threshold, no measured subsurface flux across the contact and no experimental allocation.
- This independent example does not identify an archived GOLD specimen or quantify
  rock weathering at the specific gauge.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T113647Z-basalt-interface-silicon-assay
  relationship: Prior review of the design and evidence source for the isolate assay.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: Earlier applied review of the original isolate assay.
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T224723Z-soil-bedrock-interface-applied-citations
  relationship: Earlier applied review of the source citations.
- repository: CultureBotAI/HabitatMech
  review_id: 20261214T011145Z-fifty-three-owners-corrected-applied-followup
  relationship: Review of the qualified endpoint classification.
```
