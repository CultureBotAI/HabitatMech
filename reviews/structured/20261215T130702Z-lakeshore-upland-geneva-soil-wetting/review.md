# Soil wetting during a measured water application on the Geneva Lake hillslope

- Review: 20261215T130702Z-lakeshore-upland-geneva-soil-wetting
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T13:01:43.742653Z
- Finished UTC: 2026-12-15T13:07:02.218887Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A controlled water addition raised soil water content at 10 and 30 cm in a lakeshore lawn at Geneva Lake, Wisconsin. The monitored soil lay on the upslope part of a terrestrial transect. The current habitat graph covers an isolate assay from a different lake.

## Scope And Provenance

The first 16 September 2003 water application to the Site B lawn and the response of soil-moisture probe 1.

Selection: The report identifies the upslope lawn and links an imposed water addition to time-stamped field measurements in the soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f3b6af84db938c35584803e51fc3842a3b5be71e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.16ef0500e1 | data/habitats/terrestrial/upland_zone.yaml | generated | lakeshore upland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.16ef0500e1 | The complete starting habitat passed strict validation. |
| candidate-schema | passed | True | habitatmech:GOLD.16ef0500e1 | The proposed two-graph overlay passed native schema validation. |
| projected-strict | passed | True | habitatmech:GOLD.16ef0500e1 | The native generated target passed strict validation and the full corpus projection changed this owner alone. Original graph bytes and all path assignments were retained. |

## Scientific And Domain Assessments

### Lakeshore landscape position

identity: supported. Targets: habitatmech:GOLD.16ef0500e1.

The transect establishes an upslope terrestrial lakeshore lawn. The source does not formally classify it as an upland hydrologic zone. The habitat-context edge warrants partial support.

### Timed soil-water response to the first lawn application

evidence: supported. Targets: habitatmech:GOLD.16ef0500e1.

One field application immediately preceded the measured increase in soil water content at two depths on one probe. The local gauge recorded zero precipitation in this interval, and the separate application upslope of the wooded probe began later.

## Findings

### F1: Lakeshore upland soil lacks the Geneva Lake field wetting response

minor / open / confirmed; issue key: lakeshore-upland-soil-geneva-controlled-wetting.

The cited USGS field data support a local soil-water response to a timed addition above the upslope lawn probe. The existing Romanenko graph covers a different material and response in its cultured-isolate assay.

## Recommended Actions And Acceptance Checks

### A1

Append a distinct field graph for the first Site B lawn application and the two measured soil depths.

- Verify the exact 10:35 and 11:00 readings, application interval and sensor location against Figure 8 and Appendix 1b.
- Preserve the complete earlier graph including its partial support annotation, and compare the full forced canary with the projected record plus its one actual graph event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/upland_zone.yaml; Complete material record, source attestation, existing Romanenko graph and curation history | supports | The curated owner is soil in the upland portion of a lakeshore landscape. Its sole graph concerns laboratory recovery of a selected isolate from a different lake. The field-context edge already has partial support. |
| E2 | data/raw/gold_ecosystem_paths.tsv; GOLD ecosystem node 7287, Environmental &gt; Terrestrial &gt; Soil &gt; Lakeshore &gt; Upland zone | supports | The frozen path specifies soil and the upland part of a lakeshore. Its generated attestation has no organism count. The study supplies a geographic example with no claimed identity to a GOLD biosample. |
| E3 | https://doi.org/10.3133/ofr20061191; Graczyk and Greb (2006), USGS Open-File Report 2006-1191, Methods and Geneva Lake Site B, pp. 1–2 and Figure 5, p. 3 | supports | The transect ran down a lakeshore hillslope from lawn to woods. Probe 1 was installed in the upslope lawn, 25 feet upgradient of the lawn/woods interface. The sensor depths were 10, 20, 30, 40 and 50 cm. The site plan marks surface drainage and the direction of the lake. |
| E4 | https://doi.org/10.3133/ofr20061191; Results, p. 4 and Figure 8, p. 6, Site B, lawn, 16 September 2003 | supports | On the first application above the lawn probe, the investigators added 112.5 US gallons at 4.69 gallons per minute between 10:37 and 11:01. Soil water content rose during this interval. The woods application began at 11:04, and the separate second lawn application began at 12:09. |
| E5 | https://pubs.usgs.gov/of/2006/1191/appendixes/OFR2006-1191_Appendixes.zip; Appendix 1b, OFR2006-1191_Appendix1b.xls, Sheet1, rows 8141–8146, columns A, C, D and F | supports | Before application at 10:35 and during application at 11:00, probe 1 recorded 18.77% and 40.71% soil water content at 10 cm, and 14.21% and 30.21% at 30 cm. The precipitation column recorded zero inches at all six five-minute observations. This is a within-probe comparison at two depths. |
| E6 | reviews/structured/20261215T111028Z-lakeshore-upland-evidence-scope/review.yaml; 20261215T111028Z-lakeshore-upland-evidence-scope F1 | context_only | The previous review qualifies the geographic site interpretation and assesses evidence for the Romanenko isolate assay. Both its partial habitat assessment and its laboratory findings concern a separate study. |
| E7 | reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml; 20261212T183231Z-eighteen-owners-applied-followup F28 to F30 | context_only | F28 and F30 were resolved after repairs to the definition evidence and removal of unsupported drainage and waterline conditions. F29 recorded the then-limited graph evidence. The later Romanenko review selected a cultured-isolate assay for that family. |

## Limits And Additional Notes

- The landscape assignment rests on a mapped upslope position. The report does not establish an upland delineation, a drainage class, a fixed distance or an original GOLD project identity.
- The selected experiment has one lawn probe and one pulse. The authors did not identify a parallel untreated lawn for it. The two depths are nested readings. The comparison yields neither a population effect estimate nor a measurement of infiltration flux, transport to the lake or an independent effect of vegetation.
- The August 2006 USGS fact sheet synthesizes several studies. Its delayed downslope response pertains to a separate plot/event. The August Site A run also recorded a 0.02-inch gauge increment during its application. Neither event contributes to the numerical comparison here.
- Native prior review heads are retained. The additional field graph concerns a physical soil response and makes no claim for a field microbial response.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T130702Z-lakeshore-upland-geneva-soil-wetting
kind: record
repository: CultureBotAI/HabitatMech
title: Soil wetting during a measured water application on the Geneva Lake hillslope
started_at: '2026-12-15T13:01:43.742653Z'
finished_at: '2026-12-15T13:07:02.218887Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the original site map and water-application
    figure with the authors’ five-minute soil-water and precipitation records, and
    inspected the frozen owner, original graph and prior scientific reviews.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: f3b6af84db938c35584803e51fc3842a3b5be71e
  state: git_commit
  inputs:
  - path: curation/causal_graphs/upland_zone.yaml
    sha256: 8c708f226122dd06afd5f2edc6af2a9e313a0b4cf00502a459fcf061fb3788d2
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
  - path: data/habitats/terrestrial/upland_zone.yaml
    sha256: 70e8f7ae0c08ce3f5da1ca7c3fef0c87a0631f5d1d7705a7474db951743de2d6
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: reviews/structured/20261215T102509Z-upland-zone-source-review/review.yaml
    sha256: 036d5f06281074dff79e7db5b2e40e8c2219f09c9ccb65ff3bcaeb88df39d270
    role: context
  - path: reviews/structured/20261215T111028Z-lakeshore-upland-evidence-scope/review.yaml
    sha256: 041e949b19d8d73fbde6d74efa7b6b328e2f3d19a69780d5385cba488841d01b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.16ef0500e1
  path: data/habitats/terrestrial/upland_zone.yaml
  label: lakeshore upland zone soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative overlay for lakeshore upland zone soil
summary: A controlled water addition raised soil water content at 10 and 30 cm in
  a lakeshore lawn at Geneva Lake, Wisconsin. The monitored soil lay on the upslope
  part of a terrestrial transect. The current habitat graph covers an isolate assay
  from a different lake.
scope:
  description: The first 16 September 2003 water application to the Site B lawn and
    the response of soil-moisture probe 1.
  selection: The report identifies the upslope lawn and links an imposed water addition
    to time-stamped field measurements in the soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.16ef0500e1
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/upland_zone.yaml
  status: passed
  required: true
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  exit_code: 0
  summary: The complete starting habitat passed strict validation.
- check_id: C2
  name: candidate-schema
  command: just validate-causal .temp/geneva-wetting/candidate.yaml
  status: passed
  required: true
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  exit_code: 0
  summary: The proposed two-graph overlay passed native schema validation.
- check_id: C3
  name: projected-strict
  command: just validate-strict .temp/geneva-wetting/candidate-record.yaml
  status: passed
  required: true
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  exit_code: 0
  summary: The native generated target passed strict validation and the full corpus
    projection changed this owner alone. Original graph bytes and all path assignments
    were retained.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/upland_zone.yaml
  locator: Complete material record, source attestation, existing Romanenko graph
    and curation history
  summary: The curated owner is soil in the upland portion of a lakeshore landscape.
    Its sole graph concerns laboratory recovery of a selected isolate from a different
    lake. The field-context edge already has partial support.
  support: supports
  accessed_at: '2026-12-15T13:07:02.182308Z'
  snapshot_sha256: 70e8f7ae0c08ce3f5da1ca7c3fef0c87a0631f5d1d7705a7474db951743de2d6
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD ecosystem node 7287, Environmental > Terrestrial > Soil > Lakeshore
    > Upland zone
  summary: The frozen path specifies soil and the upland part of a lakeshore. Its
    generated attestation has no organism count. The study supplies a geographic example
    with no claimed identity to a GOLD biosample.
  support: supports
  accessed_at: '2026-12-15T13:07:02.182781Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3133/ofr20061191
  locator: Graczyk and Greb (2006), USGS Open-File Report 2006-1191, Methods and Geneva
    Lake Site B, pp. 1–2 and Figure 5, p. 3
  summary: The transect ran down a lakeshore hillslope from lawn to woods. Probe 1
    was installed in the upslope lawn, 25 feet upgradient of the lawn/woods interface.
    The sensor depths were 10, 20, 30, 40 and 50 cm. The site plan marks surface drainage
    and the direction of the lake.
  support: supports
  accessed_at: '2026-12-15T13:07:02.185322Z'
  snapshot_sha256: da2452e3f2cfb583e3eb0a1a777e1010f87bbbabd6f430d16d009585b5a9794e
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3133/ofr20061191
  locator: Results, p. 4 and Figure 8, p. 6, Site B, lawn, 16 September 2003
  summary: On the first application above the lawn probe, the investigators added
    112.5 US gallons at 4.69 gallons per minute between 10:37 and 11:01. Soil water
    content rose during this interval. The woods application began at 11:04, and the
    separate second lawn application began at 12:09.
  support: supports
  accessed_at: '2026-12-15T13:07:02.191483Z'
  snapshot_sha256: da2452e3f2cfb583e3eb0a1a777e1010f87bbbabd6f430d16d009585b5a9794e
- evidence_id: E5
  kind: primary_source
  reference: https://pubs.usgs.gov/of/2006/1191/appendixes/OFR2006-1191_Appendixes.zip
  locator: Appendix 1b, OFR2006-1191_Appendix1b.xls, Sheet1, rows 8141–8146, columns
    A, C, D and F
  summary: Before application at 10:35 and during application at 11:00, probe 1 recorded
    18.77% and 40.71% soil water content at 10 cm, and 14.21% and 30.21% at 30 cm.
    The precipitation column recorded zero inches at all six five-minute observations.
    This is a within-probe comparison at two depths.
  support: supports
  accessed_at: '2026-12-15T13:07:02.197160Z'
  snapshot_sha256: 8bbd24964ec97897fe83d9edb01d07220230f87f7bb265b0ae35fe6755992984
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261215T111028Z-lakeshore-upland-evidence-scope/review.yaml
  locator: 20261215T111028Z-lakeshore-upland-evidence-scope F1
  summary: The previous review qualifies the geographic site interpretation and assesses
    evidence for the Romanenko isolate assay. Both its partial habitat assessment
    and its laboratory findings concern a separate study.
  support: context_only
  accessed_at: '2026-12-15T13:07:02.216743Z'
  snapshot_sha256: 041e949b19d8d73fbde6d74efa7b6b328e2f3d19a69780d5385cba488841d01b
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
  locator: 20261212T183231Z-eighteen-owners-applied-followup F28 to F30
  summary: F28 and F30 were resolved after repairs to the definition evidence and
    removal of unsupported drainage and waterline conditions. F29 recorded the then-limited
    graph evidence. The later Romanenko review selected a cultured-isolate assay for
    that family.
  support: context_only
  accessed_at: '2026-12-15T13:07:02.217070Z'
  snapshot_sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
assessments:
- assessment_id: A1
  area: identity
  topic: Lakeshore landscape position
  outcome: supported
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: The transect establishes an upslope terrestrial lakeshore lawn. The source
    does not formally classify it as an upland hydrologic zone. The habitat-context
    edge warrants partial support.
- assessment_id: A2
  area: evidence
  topic: Timed soil-water response to the first lawn application
  outcome: supported
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  evidence_ids:
  - E3
  - E4
  - E5
  summary: One field application immediately preceded the measured increase in soil
    water content at two depths on one probe. The local gauge recorded zero precipitation
    in this interval, and the separate application upslope of the wooded probe began
    later.
findings:
- finding_id: F1
  issue_key: lakeshore-upland-soil-geneva-controlled-wetting
  category: graph
  severity: minor
  certainty: confirmed
  status: open
  title: Lakeshore upland soil lacks the Geneva Lake field wetting response
  description: The cited USGS field data support a local soil-water response to a
    timed addition above the upslope lawn probe. The existing Romanenko graph covers
    a different material and response in its cultured-isolate assay.
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative overlay for lakeshore upland zone soil
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
actions:
- action_id: A1
  description: Append a distinct field graph for the first Site B lawn application
    and the two measured soil depths.
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative overlay for lakeshore upland zone soil
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the exact 10:35 and 11:00 readings, application interval and sensor location
    against Figure 8 and Appendix 1b.
  - Preserve the complete earlier graph including its partial support annotation,
    and compare the full forced canary with the projected record plus its one actual
    graph event.
limitations:
- The landscape assignment rests on a mapped upslope position. The report does not
  establish an upland delineation, a drainage class, a fixed distance or an original
  GOLD project identity.
- The selected experiment has one lawn probe and one pulse. The authors did not identify
  a parallel untreated lawn for it. The two depths are nested readings. The comparison
  yields neither a population effect estimate nor a measurement of infiltration flux,
  transport to the lake or an independent effect of vegetation.
- The August 2006 USGS fact sheet synthesizes several studies. Its delayed downslope
  response pertains to a separate plot/event. The August Site A run also recorded
  a 0.02-inch gauge increment during its application. Neither event contributes to
  the numerical comparison here.
- Native prior review heads are retained. The additional field graph concerns a physical
  soil response and makes no claim for a field microbial response.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T111028Z-lakeshore-upland-evidence-scope
  relationship: Prior assessment of geographic support and laboratory evidence in
    the Romanenko graph.
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T102509Z-upland-zone-source-review
  relationship: Prior proposal for the Romanenko cultured-isolate assay.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: Prior disposition of definition scope and earlier bounded causal evidence.
```
