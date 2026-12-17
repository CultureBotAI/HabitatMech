# Review tracer retention in three Alpine glacier forefields

- Review: 20261217T220106Z-alpine-glacier-forefield-soil-nitrogen-retention
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T21:58:23.980253Z
- Finished UTC: 2026-12-17T22:01:06.752302Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 48 h, soil microbial biomass retained 34.0% of the applied isotope in available forefield cores. Whole vegetated cores retained 76.0%, and 7.1% was collected in drainage after simulated rainfall. The three forefields showed no detectable soil-age effect on microbial tracer recovery or whole-core retention.

## Scope And Provenance

Measured isotope distribution in lab-incubated forefield soil cores in relation to their field ages.

Selection: In September 2012 the investigators collected intact, vegetated soil cores 15 cm deep in the Damma forefield in Switzerland and the Ödenwinkelkees and Rotmoosferner forefields in Austria. Five cores came from each of five stages per forefield (75 cores). Fifteen comparison cores came from older sites outside the three forefields. The native GOLD path records two organism assertions for glacier forefield soil. The article independently identifies the sampled habitat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e67de84d478c8f927138c780c2403f2f31553eee.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fa0932d6fe | data/habitats/terrestrial/glacier_forefield.yaml | generated | glacier forefield soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.fa0932d6fe | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.fa0932d6fe | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.fa0932d6fe | The native validation passed. |

## Scientific And Domain Assessments

### Short-term nitrogen retention in glacier forefield soil cores from the European Alps

evidence: supported. Targets: habitatmech:GOLD.fa0932d6fe.

In September 2012 the investigators collected intact, vegetated soil cores 15 cm deep in the Damma forefield in Switzerland and the Ödenwinkelkees and Rotmoosferner forefields in Austria. Five cores came from each of five stages per forefield (75 cores). Fifteen comparison cores came from older sites outside the three forefields. The native GOLD path records two organism assertions for glacier forefield soil. The article independently identifies the sampled habitat. All 90 cores received 2 g ¹⁵N m⁻² in growth chambers. At 48 h the investigators simulated 30 mm of rain, collected drainage and harvested the cores. They used excess isotope abundance relative to paired field material and the N mass of each pool to estimate g tracer m⁻². The fraction of the applied dose uses 2 g ¹⁵N m⁻² as its denominator. Soil age was assigned from the location relative to the glacier front. Within the 75 forefield cores, microbial biomass contained a mean 0.680 g added ¹⁵N m⁻² (34.0% of applied, 73 available observations). Roots contained 0.542 g m⁻² (27.1%, 75). Across the full study including the outside references, the measured isotope and pool sizes yielded 0.623 and 0.559 g m⁻², respectively, reproducing the published 31% and 28% of the application. Archive DOI 10.6084/m9.figshare.13913024.v3, Micr15Nm2 and Root15Nm2. After the simulated rainfall, forefield leachates carried a mean 0.142 g ¹⁵N m⁻² (7.1% of applied, 71 available cores). Including the older outside references gives 0.128 g m⁻² (86), reported as 6% of the application in the article. The label was assayed in the collected drainage. Forefield cores retained a mean 1.520 g added ¹⁵N m⁻² (76.0% of applied, 72 complete cores). Whole-core retention adds tracer in microbial biomass, the remaining soil, roots and shoots. Leachate is counted separately. Across the full study the archive gives 1.474 g m⁻² retained in 86 cores and 1.567 g m⁻² recovered when the leachate is included in 82 complete cases. The five mean mapped times since exposure were 16, 38, 60, 112 and 157 years. Fig. 3 reports soil-age P=.906 for microbial tracer recovery and P=.434 for whole-core tracer retention. Each foreland contributed one location per mapped stage and five nearby cores. These age comparisons use a spatial sequence. Microbial biomass N (g N m⁻²) was positively associated with tracer recovery in that biomass in the selected mixed model (Table 2, coefficient +0.053 on its log response scale, P&lt;.0001). Its association with whole-core retention was also positive (+0.080, P&lt;.0001). Biomass N was observed in sampled soils, and the recovery calculation itself uses pool N mass. The study estimates short-term retention under a common chamber treatment. Each included core had the same tracer addition. Sums for individual complete cores agree within 0.002 g m⁻² with the archive’s retention column. Different pools have different counts because some assays were missing. The age models use cores nested in field sampling locations, which limits causal attribution to time since deglaciation.

## Findings

### F1: A common tracer treatment measures microbial and whole-core nitrogen retention in forefield soil

minor / open / confirmed; issue key: alpine-glacier-forefield-soil-nitrogen-retention.

After 48 h, soil microbial biomass retained 34.0% of the applied isotope in available forefield cores. Whole vegetated cores retained 76.0%, and 7.1% was collected in drainage after simulated rainfall. The three forefields showed no detectable soil-age effect on microbial tracer recovery or whole-core retention.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Alpine tracer study and report the observed soil-age null alongside microbial nitrogen retention.

- Keep the three existing graphs and the two frozen GOLD organism assertions.
- Reproduce each quoted pool using the archived per-core isotope mass and the applied-dose denominator.
- Keep outside-valley reference soils distinct from the forefield and retain the field-age null and covariance limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.fa0932d6fe; Frozen GOLD glacier forefield soil and three previous studies. | supports | In September 2012 the investigators collected intact, vegetated soil cores 15 cm deep in the Damma forefield in Switzerland and the Ödenwinkelkees and Rotmoosferner forefields in Austria. Five cores came from each of five stages per forefield (75 cores). Fifteen comparison cores came from older sites outside the three forefields. The native GOLD path records two organism assertions for glacier forefield soil. The article independently identifies the sampled habitat. |
| E2 | DOI:10.1111/1365-2745.13748; Article Methods §§2.1–2.3, Fig. 1. | supports | All 90 cores received 2 g ¹⁵N m⁻² in growth chambers. At 48 h the investigators simulated 30 mm of rain, collected drainage and harvested the cores. They used excess isotope abundance relative to paired field material and the N mass of each pool to estimate g tracer m⁻². The fraction of the applied dose uses 2 g ¹⁵N m⁻² as its denominator. Soil age was assigned from the location relative to the glacier front. |
| E3 | DOI:10.6084/m9.figshare.13913024.v3; Version 3 Data_glacier_all.csv, isotope pool columns and data dictionary. | supports | Within the 75 forefield cores, microbial biomass contained a mean 0.680 g added ¹⁵N m⁻² (34.0% of applied, 73 available observations). Roots contained 0.542 g m⁻² (27.1%, 75). Across the full study including the outside references, the measured isotope and pool sizes yielded 0.623 and 0.559 g m⁻², respectively, reproducing the published 31% and 28% of the application. Archive DOI 10.6084/m9.figshare.13913024.v3, Micr15Nm2 and Root15Nm2. After the simulated rainfall, forefield leachates carried a mean 0.142 g ¹⁵N m⁻² (7.1% of applied, 71 available cores). Including the older outside references gives 0.128 g m⁻² (86), reported as 6% of the application in the article. The label was assayed in the collected drainage. Forefield cores retained a mean 1.520 g added ¹⁵N m⁻² (76.0% of applied, 72 complete cores). Whole-core retention adds tracer in microbial biomass, the remaining soil, roots and shoots. Leachate is counted separately. Across the full study the archive gives 1.474 g m⁻² retained in 86 cores and 1.567 g m⁻² recovered when the leachate is included in 82 complete cases. |
| E4 | DOI:10.1111/1365-2745.13748; Fig. 3, Table 2 and accompanying Results. | supports | The five mean mapped times since exposure were 16, 38, 60, 112 and 157 years. Fig. 3 reports soil-age P=.906 for microbial tracer recovery and P=.434 for whole-core tracer retention. Each foreland contributed one location per mapped stage and five nearby cores. These age comparisons use a spatial sequence. Microbial biomass N (g N m⁻²) was positively associated with tracer recovery in that biomass in the selected mixed model (Table 2, coefficient +0.053 on its log response scale, P&lt;.0001). Its association with whole-core retention was also positive (+0.080, P&lt;.0001). Biomass N was observed in sampled soils, and the recovery calculation itself uses pool N mass. The study estimates short-term retention under a common chamber treatment. Each included core had the same tracer addition. Sums for individual complete cores agree within 0.002 g m⁻² with the archive’s retention column. Different pools have different counts because some assays were missing. The age models use cores nested in field sampling locations, which limits causal attribution to time since deglaciation. |

## Limits And Additional Notes

- The study estimates short-term retention under a common chamber treatment. Each included core had the same tracer addition. Sums for individual complete cores agree within 0.002 g m⁻² with the archive’s retention column. Different pools have different counts because some assays were missing. The age models use cores nested in field sampling locations, which limits causal attribution to time since deglaciation.
- The original study also included reference areas outside the forefields. The owner-specific figures use only soil collected within the forefields.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T220106Z-alpine-glacier-forefield-soil-nitrogen-retention
kind: record
repository: CultureBotAI/HabitatMech
title: Review tracer retention in three Alpine glacier forefields
started_at: '2026-12-17T21:58:23.980253Z'
finished_at: '2026-12-17T22:01:06.752302Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The native owner and existing graphs were checked against the
    frozen input and principal. The article, figure tests, selected models and investigators’
    archived data were read together. A second reader checked the denominators, replication,
    reported age comparisons and full-study means.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 48 h, soil microbial biomass retained 34.0% of the applied isotope
  in available forefield cores. Whole vegetated cores retained 76.0%, and 7.1% was
  collected in drainage after simulated rainfall. The three forefields showed no detectable
  soil-age effect on microbial tracer recovery or whole-core retention.
source:
  git_revision: e67de84d478c8f927138c780c2403f2f31553eee
  state: git_commit
  inputs:
  - path: curation/causal_graphs/glacier_forefield.yaml
    sha256: 5c28cef57df84b1d784f007e41164a0eeb2528759481fb8509e3c6b3d2025ffe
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
  - path: data/habitats/terrestrial/glacier_forefield.yaml
    sha256: 1274346934a39309ace818dbf8039d18a936683a909f42c677dffb4d5fa50fd8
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
  - path: reviews/structured/20261216T122349Z-stein-forefield-aggregate-stability/review.yaml
    sha256: 55ab2dc71322ce9346a2e72e999ba59ef78b255000d7d10080c8a6e64927e6e3
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.fa0932d6fe
  label: glacier forefield soil
  path: data/habitats/terrestrial/glacier_forefield.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: Authoritative study graph
scope:
  description: Measured isotope distribution in lab-incubated forefield soil cores
    in relation to their field ages.
  selection: In September 2012 the investigators collected intact, vegetated soil
    cores 15 cm deep in the Damma forefield in Switzerland and the Ödenwinkelkees
    and Rotmoosferner forefields in Austria. Five cores came from each of five stages
    per forefield (75 cores). Fifteen comparison cores came from older sites outside
    the three forefields. The native GOLD path records two organism assertions for
    glacier forefield soil. The article independently identifies the sampled habitat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fa0932d6fe
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.fa0932d6fe
  locator: Frozen GOLD glacier forefield soil and three previous studies.
  summary: In September 2012 the investigators collected intact, vegetated soil cores
    15 cm deep in the Damma forefield in Switzerland and the Ödenwinkelkees and Rotmoosferner
    forefields in Austria. Five cores came from each of five stages per forefield
    (75 cores). Fifteen comparison cores came from older sites outside the three forefields.
    The native GOLD path records two organism assertions for glacier forefield soil.
    The article independently identifies the sampled habitat.
  snapshot_sha256: 1274346934a39309ace818dbf8039d18a936683a909f42c677dffb4d5fa50fd8
  accessed_at: '2026-12-17T22:01:06.752302Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/1365-2745.13748
  locator: Article Methods §§2.1–2.3, Fig. 1.
  summary: All 90 cores received 2 g ¹⁵N m⁻² in growth chambers. At 48 h the investigators
    simulated 30 mm of rain, collected drainage and harvested the cores. They used
    excess isotope abundance relative to paired field material and the N mass of each
    pool to estimate g tracer m⁻². The fraction of the applied dose uses 2 g ¹⁵N m⁻²
    as its denominator. Soil age was assigned from the location relative to the glacier
    front.
  snapshot_sha256: 9788082f558aeaee89e93465091812b3cd10f0f1f580545d55714ab6f65d97d0
  accessed_at: '2026-12-17T22:01:06.752302Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.6084/m9.figshare.13913024.v3
  locator: Version 3 Data_glacier_all.csv, isotope pool columns and data dictionary.
  summary: Within the 75 forefield cores, microbial biomass contained a mean 0.680
    g added ¹⁵N m⁻² (34.0% of applied, 73 available observations). Roots contained
    0.542 g m⁻² (27.1%, 75). Across the full study including the outside references,
    the measured isotope and pool sizes yielded 0.623 and 0.559 g m⁻², respectively,
    reproducing the published 31% and 28% of the application. Archive DOI 10.6084/m9.figshare.13913024.v3,
    Micr15Nm2 and Root15Nm2. After the simulated rainfall, forefield leachates carried
    a mean 0.142 g ¹⁵N m⁻² (7.1% of applied, 71 available cores). Including the older
    outside references gives 0.128 g m⁻² (86), reported as 6% of the application in
    the article. The label was assayed in the collected drainage. Forefield cores
    retained a mean 1.520 g added ¹⁵N m⁻² (76.0% of applied, 72 complete cores). Whole-core
    retention adds tracer in microbial biomass, the remaining soil, roots and shoots.
    Leachate is counted separately. Across the full study the archive gives 1.474
    g m⁻² retained in 86 cores and 1.567 g m⁻² recovered when the leachate is included
    in 82 complete cases.
  snapshot_sha256: 52faca94ddcdf7cfb3cf2d1a670381d763c4425012710254e91d7e2eb811883e
  accessed_at: '2026-12-17T22:01:06.752302Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1111/1365-2745.13748
  locator: Fig. 3, Table 2 and accompanying Results.
  summary: The five mean mapped times since exposure were 16, 38, 60, 112 and 157
    years. Fig. 3 reports soil-age P=.906 for microbial tracer recovery and P=.434
    for whole-core tracer retention. Each foreland contributed one location per mapped
    stage and five nearby cores. These age comparisons use a spatial sequence. Microbial
    biomass N (g N m⁻²) was positively associated with tracer recovery in that biomass
    in the selected mixed model (Table 2, coefficient +0.053 on its log response scale,
    P<.0001). Its association with whole-core retention was also positive (+0.080,
    P<.0001). Biomass N was observed in sampled soils, and the recovery calculation
    itself uses pool N mass. The study estimates short-term retention under a common
    chamber treatment. Each included core had the same tracer addition. Sums for individual
    complete cores agree within 0.002 g m⁻² with the archive’s retention column. Different
    pools have different counts because some assays were missing. The age models use
    cores nested in field sampling locations, which limits causal attribution to time
    since deglaciation.
  snapshot_sha256: 4e8de9d182a34cf0bb8a875db40409cc1f38faffa8c0be1976654f5886f99229
  accessed_at: '2026-12-17T22:01:06.752302Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/glacier_forefield.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/alpine-glacier-forefield-soil-nitrogen-retention/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/alpine-glacier-forefield-soil-nitrogen-retention/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/alpine-glacier-forefield-soil-nitrogen-retention/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Short-term nitrogen retention in glacier forefield soil cores from the European
    Alps
  outcome: supported
  summary: In September 2012 the investigators collected intact, vegetated soil cores
    15 cm deep in the Damma forefield in Switzerland and the Ödenwinkelkees and Rotmoosferner
    forefields in Austria. Five cores came from each of five stages per forefield
    (75 cores). Fifteen comparison cores came from older sites outside the three forefields.
    The native GOLD path records two organism assertions for glacier forefield soil.
    The article independently identifies the sampled habitat. All 90 cores received
    2 g ¹⁵N m⁻² in growth chambers. At 48 h the investigators simulated 30 mm of rain,
    collected drainage and harvested the cores. They used excess isotope abundance
    relative to paired field material and the N mass of each pool to estimate g tracer
    m⁻². The fraction of the applied dose uses 2 g ¹⁵N m⁻² as its denominator. Soil
    age was assigned from the location relative to the glacier front. Within the 75
    forefield cores, microbial biomass contained a mean 0.680 g added ¹⁵N m⁻² (34.0%
    of applied, 73 available observations). Roots contained 0.542 g m⁻² (27.1%, 75).
    Across the full study including the outside references, the measured isotope and
    pool sizes yielded 0.623 and 0.559 g m⁻², respectively, reproducing the published
    31% and 28% of the application. Archive DOI 10.6084/m9.figshare.13913024.v3, Micr15Nm2
    and Root15Nm2. After the simulated rainfall, forefield leachates carried a mean
    0.142 g ¹⁵N m⁻² (7.1% of applied, 71 available cores). Including the older outside
    references gives 0.128 g m⁻² (86), reported as 6% of the application in the article.
    The label was assayed in the collected drainage. Forefield cores retained a mean
    1.520 g added ¹⁵N m⁻² (76.0% of applied, 72 complete cores). Whole-core retention
    adds tracer in microbial biomass, the remaining soil, roots and shoots. Leachate
    is counted separately. Across the full study the archive gives 1.474 g m⁻² retained
    in 86 cores and 1.567 g m⁻² recovered when the leachate is included in 82 complete
    cases. The five mean mapped times since exposure were 16, 38, 60, 112 and 157
    years. Fig. 3 reports soil-age P=.906 for microbial tracer recovery and P=.434
    for whole-core tracer retention. Each foreland contributed one location per mapped
    stage and five nearby cores. These age comparisons use a spatial sequence. Microbial
    biomass N (g N m⁻²) was positively associated with tracer recovery in that biomass
    in the selected mixed model (Table 2, coefficient +0.053 on its log response scale,
    P<.0001). Its association with whole-core retention was also positive (+0.080,
    P<.0001). Biomass N was observed in sampled soils, and the recovery calculation
    itself uses pool N mass. The study estimates short-term retention under a common
    chamber treatment. Each included core had the same tracer addition. Sums for individual
    complete cores agree within 0.002 g m⁻² with the archive’s retention column. Different
    pools have different counts because some assays were missing. The age models use
    cores nested in field sampling locations, which limits causal attribution to time
    since deglaciation.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: alpine-glacier-forefield-soil-nitrogen-retention
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A common tracer treatment measures microbial and whole-core nitrogen retention
    in forefield soil
  description: After 48 h, soil microbial biomass retained 34.0% of the applied isotope
    in available forefield cores. Whole vegetated cores retained 76.0%, and 7.1% was
    collected in drainage after simulated rainfall. The three forefields showed no
    detectable soil-age effect on microbial tracer recovery or whole-core retention.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Alpine tracer study and report the observed soil-age null
    alongside microbial nitrogen retention.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the three existing graphs and the two frozen GOLD organism assertions.
  - Reproduce each quoted pool using the archived per-core isotope mass and the applied-dose
    denominator.
  - Keep outside-valley reference soils distinct from the forefield and retain the
    field-age null and covariance limits.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: Authoritative study graph
limitations:
- The study estimates short-term retention under a common chamber treatment. Each
  included core had the same tracer addition. Sums for individual complete cores agree
  within 0.002 g m⁻² with the archive’s retention column. Different pools have different
  counts because some assays were missing. The age models use cores nested in field
  sampling locations, which limits causal attribution to time since deglaciation.
- The original study also included reference areas outside the forefields. The owner-specific
  figures use only soil collected within the forefields.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T122349Z-stein-forefield-aggregate-stability
  relationship: follows_up
```
