# Review the Thur floodplain soil nitrogen response to a July flood

- Review: 20261217T221244Z-thur-floodplain-soil-nitrogen-cycling
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:10:13.191061Z
- Finished UTC: 2026-12-17T22:12:44.061961Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On a grass-covered gravel bar, gross nitrogen mineralization measured in collected topsoil rose from about 1.5 mg NH₄–N kg⁻¹ d⁻¹ before the flood to 6.7 two days after it and 12.5 two weeks after it. Extractable nitrate initially declined, while the measured gross nitrification rate subsequently rose above its pre-flood value.

## Scope And Provenance

Extractable soil nitrogen and gross nitrogen transformations in sampled grass-zone topsoil before and after a naturally occurring flood.

Selection: At Niederneunforn, Switzerland, Shrestha and colleagues sampled the terrestrial topsoil under grass on floodplain gravel bars along the Thur River. The study included a willow-covered levee and a mixed alluvial forest. The two frozen GOLD paths both identify floodplain soil. Neither path links a counted specimen to this field campaign.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 818ce009c0947b6264497c3d117a5f7bd9bc7a0d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.07fe1c5b62 | data/habitats/terrestrial/floodplain.yaml | generated | floodplain soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogen mineralization in Thur floodplain topsoil after a summer flood

evidence: supported. Targets: habitatmech:GOLD.07fe1c5b62.

At Niederneunforn, Switzerland, Shrestha and colleagues sampled the terrestrial topsoil under grass on floodplain gravel bars along the Thur River. The study included a willow-covered levee and a mixed alluvial forest. The two frozen GOLD paths both identify floodplain soil. Neither path links a counted specimen to this field campaign. Repeated visits from April to October 2009 sampled four plots in each floodplain zone. Three 0–10 cm cores per plot were pooled for each visit. The June flood reached 335 m³/s and inundated the grass and part of the willow zone. The July flood reached 748 m³/s and inundated all three zones. Investigators sampled 2, 4, 7 and 14 days after the July peak. All plots experienced the same river event. For the grass-covered bar soil, the last visit before the July flood and the visits 2 and 14 days after it gave approximate gross N mineralization rates of 1.5, 6.7 and 12.5 mg NH₄–N kg⁻¹ soil d⁻¹ (Chapter 4 Fig. 5, n=4 plot composites per visit). The rates come from ¹⁵N isotope dilution during a 24 h interval in postcollection soil incubations. Across zones and dates, time, zone and time×zone each had P&lt;.01. Extractable nitrate in the same grass-zone soil fell from about 14.3 mg NO₃–N kg⁻¹ before the July flood to about 4 mg kg⁻¹ two days after it. The mean at day 14 was about 8 mg kg⁻¹. These points are four-plot summaries in Chapter 4 Fig. 5. The time effect across the complete study had P&lt;.05. No significant zone or time×zone effect was found for the nitrate pool. In the grass zone, the mean gross nitrification rate was about 2.0 mg NO₃–N kg⁻¹ soil d⁻¹ at the visit before the July flood, 0.9 at day 2 and 4.3 at day 14 (Chapter 4 Fig. 5). These are postcollection isotope-dilution estimates for the same depth and plot design as the gross mineralization assay. The full study found a time effect at P&lt;.01 and a zone effect at P&lt;.05. The paper also reports a separate slurry assay of potential nitrification. The two floods differed in size, footprint and timing within a single river reach. The four plots per zone describe spatial variability and were resampled. The tests cover the time series and all zones. No pairwise P values for the three plotted visits were reported. The study proposes deposition of organic N and breakup of soil aggregates as possible mechanisms. Their separate contributions were not measured.

## Findings

### F1: The Thur floodplain grass-zone soils show a transient increase in nitrogen turnover after a natural flood

minor / open / confirmed; issue key: thur-floodplain-soil-nitrogen-cycling.

On a grass-covered gravel bar, gross nitrogen mineralization measured in collected topsoil rose from about 1.5 mg NH₄–N kg⁻¹ d⁻¹ before the flood to 6.7 two days after it and 12.5 two weeks after it. Extractable nitrate initially declined, while the measured gross nitrification rate subsequently rose above its pre-flood value.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Thur floodplain topsoil study using field nitrogen pools and isotope-derived laboratory rates.

- Keep the two native GOLD paths, three preceding graphs and complete earlier event history.
- Use the four field plot composites per zone and keep river flood and drydown together.
- Retain the direct pool measurements, isotope-derived rates, visit-specific approximate readings and study-wide test limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.07fe1c5b62; Two frozen GOLD floodplain soil paths and three prior graphs. | supports | At Niederneunforn, Switzerland, Shrestha and colleagues sampled the terrestrial topsoil under grass on floodplain gravel bars along the Thur River. The study included a willow-covered levee and a mixed alluvial forest. The two frozen GOLD paths both identify floodplain soil. Neither path links a counted specimen to this field campaign. |
| E2 | DOI:10.1016/j.geoderma.2013.09.018; Published study design and Results, including July and June discharge contrasts. | supports | Repeated visits from April to October 2009 sampled four plots in each floodplain zone. Three 0–10 cm cores per plot were pooled for each visit. The June flood reached 335 m³/s and inundated the grass and part of the willow zone. The July flood reached 748 m³/s and inundated all three zones. Investigators sampled 2, 4, 7 and 14 days after the July peak. All plots experienced the same river event. |
| E3 | DOI:10.3929/ethz-a-007112383; Juna Shrestha’s original chapter 4, Fig. 5 and Table 1. | supports | For the grass-covered bar soil, the last visit before the July flood and the visits 2 and 14 days after it gave approximate gross N mineralization rates of 1.5, 6.7 and 12.5 mg NH₄–N kg⁻¹ soil d⁻¹ (Chapter 4 Fig. 5, n=4 plot composites per visit). The rates come from ¹⁵N isotope dilution during a 24 h interval in postcollection soil incubations. Across zones and dates, time, zone and time×zone each had P&lt;.01. In the grass zone, the mean gross nitrification rate was about 2.0 mg NO₃–N kg⁻¹ soil d⁻¹ at the visit before the July flood, 0.9 at day 2 and 4.3 at day 14 (Chapter 4 Fig. 5). These are postcollection isotope-dilution estimates for the same depth and plot design as the gross mineralization assay. The full study found a time effect at P&lt;.01 and a zone effect at P&lt;.05. The paper also reports a separate slurry assay of potential nitrification. |
| E4 | DOI:10.3929/ethz-a-007112383; Chapter 4 Fig. 5 top panel and §4.4.2. | supports | Extractable nitrate in the same grass-zone soil fell from about 14.3 mg NO₃–N kg⁻¹ before the July flood to about 4 mg kg⁻¹ two days after it. The mean at day 14 was about 8 mg kg⁻¹. These points are four-plot summaries in Chapter 4 Fig. 5. The time effect across the complete study had P&lt;.05. No significant zone or time×zone effect was found for the nitrate pool. The two floods differed in size, footprint and timing within a single river reach. The four plots per zone describe spatial variability and were resampled. The tests cover the time series and all zones. No pairwise P values for the three plotted visits were reported. The study proposes deposition of organic N and breakup of soil aggregates as possible mechanisms. Their separate contributions were not measured. |

## Limits And Additional Notes

- The two floods differed in size, footprint and timing within a single river reach. The four plots per zone describe spatial variability and were resampled. The tests cover the time series and all zones. No pairwise P values for the three plotted visits were reported. The study proposes deposition of organic N and breakup of soil aggregates as possible mechanisms. Their separate contributions were not measured.
- Field topsoil was recovered before the isotope-dilution assays. This study does not estimate whole-reach turnover.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T221244Z-thur-floodplain-soil-nitrogen-cycling
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Thur floodplain soil nitrogen response to a July flood
started_at: '2026-12-17T22:10:13.191061Z'
finished_at: '2026-12-17T22:12:44.061961Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the published field study with chapter 4 of the investigator’s
    dissertation and read its original plotted points, units, tests and replication.
    A second reader independently checked the reported directions and values. The
    native pathways, earlier study contents and reviewed input hashes were checked
    against principal.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On a grass-covered gravel bar, gross nitrogen mineralization measured in
  collected topsoil rose from about 1.5 mg NH₄–N kg⁻¹ d⁻¹ before the flood to 6.7
  two days after it and 12.5 two weeks after it. Extractable nitrate initially declined,
  while the measured gross nitrification rate subsequently rose above its pre-flood
  value.
source:
  git_revision: 818ce009c0947b6264497c3d117a5f7bd9bc7a0d
  state: git_commit
  inputs:
  - path: curation/causal_graphs/floodplain_soil.yaml
    sha256: b9883b8f6c9a54cc79041e8affa4b94ff8aa22018edc0487d08235a496e348d9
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
  - path: data/habitats/terrestrial/floodplain.yaml
    sha256: 4a89511c42b751231d9360367d4ca962e81cc43a2b4bb0b63707b5de2c3d8b5e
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
  - path: reviews/structured/20261217T062247Z-yanga-floodplain-soil-carbon/review.yaml
    sha256: 12fbd55679cd17bc5290de4afebc24f24fd594675ffeccbfe5f9964090e97400
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.07fe1c5b62
  label: floodplain soil
  path: data/habitats/terrestrial/floodplain.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
scope:
  description: Extractable soil nitrogen and gross nitrogen transformations in sampled
    grass-zone topsoil before and after a naturally occurring flood.
  selection: At Niederneunforn, Switzerland, Shrestha and colleagues sampled the terrestrial
    topsoil under grass on floodplain gravel bars along the Thur River. The study
    included a willow-covered levee and a mixed alluvial forest. The two frozen GOLD
    paths both identify floodplain soil. Neither path links a counted specimen to
    this field campaign.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.07fe1c5b62
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.07fe1c5b62
  locator: Two frozen GOLD floodplain soil paths and three prior graphs.
  summary: At Niederneunforn, Switzerland, Shrestha and colleagues sampled the terrestrial
    topsoil under grass on floodplain gravel bars along the Thur River. The study
    included a willow-covered levee and a mixed alluvial forest. The two frozen GOLD
    paths both identify floodplain soil. Neither path links a counted specimen to
    this field campaign.
  snapshot_sha256: 4a89511c42b751231d9360367d4ca962e81cc43a2b4bb0b63707b5de2c3d8b5e
  accessed_at: '2026-12-17T22:12:44.061961Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.geoderma.2013.09.018
  locator: Published study design and Results, including July and June discharge contrasts.
  summary: Repeated visits from April to October 2009 sampled four plots in each floodplain
    zone. Three 0–10 cm cores per plot were pooled for each visit. The June flood
    reached 335 m³/s and inundated the grass and part of the willow zone. The July
    flood reached 748 m³/s and inundated all three zones. Investigators sampled 2,
    4, 7 and 14 days after the July peak. All plots experienced the same river event.
  snapshot_sha256: 22aff9db6135aafc758f7499abea510620a9a0d70c9a7a3f856e79e129006ba3
  accessed_at: '2026-12-17T22:12:44.061961Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3929/ethz-a-007112383
  locator: Juna Shrestha’s original chapter 4, Fig. 5 and Table 1.
  summary: For the grass-covered bar soil, the last visit before the July flood and
    the visits 2 and 14 days after it gave approximate gross N mineralization rates
    of 1.5, 6.7 and 12.5 mg NH₄–N kg⁻¹ soil d⁻¹ (Chapter 4 Fig. 5, n=4 plot composites
    per visit). The rates come from ¹⁵N isotope dilution during a 24 h interval in
    postcollection soil incubations. Across zones and dates, time, zone and time×zone
    each had P<.01. In the grass zone, the mean gross nitrification rate was about
    2.0 mg NO₃–N kg⁻¹ soil d⁻¹ at the visit before the July flood, 0.9 at day 2 and
    4.3 at day 14 (Chapter 4 Fig. 5). These are postcollection isotope-dilution estimates
    for the same depth and plot design as the gross mineralization assay. The full
    study found a time effect at P<.01 and a zone effect at P<.05. The paper also
    reports a separate slurry assay of potential nitrification.
  snapshot_sha256: 0577a989ca8cfd71e38143b205256aedb1655f0a31812e3711caa6370cc3a607
  accessed_at: '2026-12-17T22:12:44.061961Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.3929/ethz-a-007112383
  locator: Chapter 4 Fig. 5 top panel and §4.4.2.
  summary: Extractable nitrate in the same grass-zone soil fell from about 14.3 mg
    NO₃–N kg⁻¹ before the July flood to about 4 mg kg⁻¹ two days after it. The mean
    at day 14 was about 8 mg kg⁻¹. These points are four-plot summaries in Chapter
    4 Fig. 5. The time effect across the complete study had P<.05. No significant
    zone or time×zone effect was found for the nitrate pool. The two floods differed
    in size, footprint and timing within a single river reach. The four plots per
    zone describe spatial variability and were resampled. The tests cover the time
    series and all zones. No pairwise P values for the three plotted visits were reported.
    The study proposes deposition of organic N and breakup of soil aggregates as possible
    mechanisms. Their separate contributions were not measured.
  snapshot_sha256: a5dbf2995bdf0a58f22f33082a3d7ca94e9e6e3d8488a2964f81957e2b465af3
  accessed_at: '2026-12-17T22:12:44.061961Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/floodplain.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/thur-floodplain-soil-nitrogen-cycling/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/thur-floodplain-soil-nitrogen-cycling/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/thur-floodplain-soil-nitrogen-cycling/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogen mineralization in Thur floodplain topsoil after a summer flood
  outcome: supported
  summary: At Niederneunforn, Switzerland, Shrestha and colleagues sampled the terrestrial
    topsoil under grass on floodplain gravel bars along the Thur River. The study
    included a willow-covered levee and a mixed alluvial forest. The two frozen GOLD
    paths both identify floodplain soil. Neither path links a counted specimen to
    this field campaign. Repeated visits from April to October 2009 sampled four plots
    in each floodplain zone. Three 0–10 cm cores per plot were pooled for each visit.
    The June flood reached 335 m³/s and inundated the grass and part of the willow
    zone. The July flood reached 748 m³/s and inundated all three zones. Investigators
    sampled 2, 4, 7 and 14 days after the July peak. All plots experienced the same
    river event. For the grass-covered bar soil, the last visit before the July flood
    and the visits 2 and 14 days after it gave approximate gross N mineralization
    rates of 1.5, 6.7 and 12.5 mg NH₄–N kg⁻¹ soil d⁻¹ (Chapter 4 Fig. 5, n=4 plot
    composites per visit). The rates come from ¹⁵N isotope dilution during a 24 h
    interval in postcollection soil incubations. Across zones and dates, time, zone
    and time×zone each had P<.01. Extractable nitrate in the same grass-zone soil
    fell from about 14.3 mg NO₃–N kg⁻¹ before the July flood to about 4 mg kg⁻¹ two
    days after it. The mean at day 14 was about 8 mg kg⁻¹. These points are four-plot
    summaries in Chapter 4 Fig. 5. The time effect across the complete study had P<.05.
    No significant zone or time×zone effect was found for the nitrate pool. In the
    grass zone, the mean gross nitrification rate was about 2.0 mg NO₃–N kg⁻¹ soil
    d⁻¹ at the visit before the July flood, 0.9 at day 2 and 4.3 at day 14 (Chapter
    4 Fig. 5). These are postcollection isotope-dilution estimates for the same depth
    and plot design as the gross mineralization assay. The full study found a time
    effect at P<.01 and a zone effect at P<.05. The paper also reports a separate
    slurry assay of potential nitrification. The two floods differed in size, footprint
    and timing within a single river reach. The four plots per zone describe spatial
    variability and were resampled. The tests cover the time series and all zones.
    No pairwise P values for the three plotted visits were reported. The study proposes
    deposition of organic N and breakup of soil aggregates as possible mechanisms.
    Their separate contributions were not measured.
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: thur-floodplain-soil-nitrogen-cycling
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Thur floodplain grass-zone soils show a transient increase in nitrogen
    turnover after a natural flood
  description: On a grass-covered gravel bar, gross nitrogen mineralization measured
    in collected topsoil rose from about 1.5 mg NH₄–N kg⁻¹ d⁻¹ before the flood to
    6.7 two days after it and 12.5 two weeks after it. Extractable nitrate initially
    declined, while the measured gross nitrification rate subsequently rose above
    its pre-flood value.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Thur floodplain topsoil study using field nitrogen pools
    and isotope-derived laboratory rates.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the two native GOLD paths, three preceding graphs and complete earlier event
    history.
  - Use the four field plot composites per zone and keep river flood and drydown together.
  - Retain the direct pool measurements, isotope-derived rates, visit-specific approximate
    readings and study-wide test limits.
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
limitations:
- The two floods differed in size, footprint and timing within a single river reach.
  The four plots per zone describe spatial variability and were resampled. The tests
  cover the time series and all zones. No pairwise P values for the three plotted
  visits were reported. The study proposes deposition of organic N and breakup of
  soil aggregates as possible mechanisms. Their separate contributions were not measured.
- Field topsoil was recovered before the isotope-dilution assays. This study does
  not estimate whole-reach turnover.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T062247Z-yanga-floodplain-soil-carbon
  relationship: follows_up
```
