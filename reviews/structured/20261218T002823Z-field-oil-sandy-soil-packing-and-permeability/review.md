# Packing of field-collected oil-contaminated sandy soil changes its water permeability

- Review: 20261218T002823Z-field-oil-sandy-soil-packing-and-permeability
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T00:26:37.527474Z
- Finished UTC: 2026-12-18T00:28:23.413902Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Dense packing reduced the measured water filtration coefficient of field-collected oil-contaminated sandy soil. The loose packing range was 18.7–20.0 m/day and the dense packing range was 5.1–6.5 m/day. The local comparison sand spanned 17.3–19.8 and 11.2–13.0 m/day under the same two packing conditions.

## Scope And Provenance

Lange, Kotiukov and Lebedeva collected six oil-contaminated sandy soil samples and six local comparison samples at one abandoned field site. The authors report 17.5 g petroleum hydrocarbons per kg in the tested contaminated material. They did not report a per-sample concentration or name the locality.

Selection: GOLD ecosystem 4204 identifies oil-contaminated sand under terrestrial soil and counts seven organism occurrences. The paper identifies sandy soil with existing petroleum contamination and supplies an independent soil example. None of the seven source organisms was identified in this study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1def87f13a3cb7e0397c0f6002439491ebaf9f2d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b689001db7 | data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml | generated | oil-contaminated sandy soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |

## Scientific And Domain Assessments

### Laboratory packing response of physically sampled oil-contaminated sandy soil

evidence: supported. Targets: habitatmech:GOLD.b689001db7.

Table 1 reports weighted mean bulk densities of 1.32 and 1.51 g/cm³ for loose and dense contaminated sandy soil. Corresponding means for the comparison sand were 1.42 and 1.72 g/cm³. Contaminated sample ranges were 1.31–1.34 and 1.51–1.52 g/cm³. The authors do not explain the weighting. Figure 5 and the Results give a steady-state water filtration coefficient of 18.7–20.0 m/day in loosely packed contaminated sand and 5.1–6.5 m/day in densely packed contaminated sand. For the comparison sand the respective ranges were 17.3–19.8 and 11.2–13.0 m/day. Values were determined from measured water passage at a constant hydraulic gradient and reported at 10 °C. Ranges are across specimens; the article gives no test statistic or uncertainty on a group difference. Figures 2–4 and the accompanying Results show coatings on contaminated grains and sand microaggregates 0.5–5.0 mm across. More than 51% of the contaminated material was in the 0.5–2.0 mm sieve fraction, compared with 12–22% in the comparison sand. The authors did not experimentally establish when the coatings formed.

## Findings

### F1: The oil-contaminated sandy soil record lacks an experimentally tested relationship between packing and steady-state water permeability

minor / open / confirmed; issue key: field-oil-sandy-soil-packing-and-permeability.

Dense packing reduced the measured water filtration coefficient of field-collected oil-contaminated sandy soil. The loose packing range was 18.7–20.0 m/day and the dense packing range was 5.1–6.5 m/day. The local comparison sand spanned 17.3–19.8 and 11.2–13.0 m/day under the same two packing conditions.

## Recommended Actions And Acceptance Checks

### ACT1

Append the soil packing experiment and distinguish the prior field contamination contrast from the imposed packing.

- Match field-collected sandy soil and retain all seven frozen organism occurrences.
- Keep prior source differences separate from the imposed packing treatments and the measured coefficient separate from field infiltration.
- Retain all three earlier graphs and their evidence and report the observed direction in densely packed specimens.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml; GOLD ecosystem 4204 and existing graphs | supports | GOLD ecosystem 4204 identifies oil-contaminated sand under terrestrial soil and counts seven organism occurrences. The paper identifies sandy soil with existing petroleum contamination and supplies an independent soil example. None of the seven source organisms was identified in this study. |
| E2 | DOI:10.3390/su15043599; Lange et al. (2023), Materials and Methods, Table 1, Figs. 2–5 and associated original Results, pp. 2–6. | supports | Lange, Kotiukov and Lebedeva collected six oil-contaminated sandy soil samples and six local comparison samples at one abandoned field site. The authors report 17.5 g petroleum hydrocarbons per kg in the tested contaminated material. They did not report a per-sample concentration or name the locality. Table 1 reports weighted mean bulk densities of 1.32 and 1.51 g/cm³ for loose and dense contaminated sandy soil. Corresponding means for the comparison sand were 1.42 and 1.72 g/cm³. Contaminated sample ranges were 1.31–1.34 and 1.51–1.52 g/cm³. The authors do not explain the weighting. Figure 5 and the Results give a steady-state water filtration coefficient of 18.7–20.0 m/day in loosely packed contaminated sand and 5.1–6.5 m/day in densely packed contaminated sand. For the comparison sand the respective ranges were 17.3–19.8 and 11.2–13.0 m/day. Values were determined from measured water passage at a constant hydraulic gradient and reported at 10 °C. Ranges are across specimens; the article gives no test statistic or uncertainty on a group difference. Figures 2–4 and the accompanying Results show coatings on contaminated grains and sand microaggregates 0.5–5.0 mm across. More than 51% of the contaminated material was in the 0.5–2.0 mm sieve fraction, compared with 12–22% in the comparison sand. The authors did not experimentally establish when the coatings formed. |
| E3 | reviews/structured/20261217T013051Z-richmound-oil-sandy-soil-aggregates/review.yaml; Richmound soil aggregates after oily-waste application | supports | GOLD ecosystem 4204 identifies oil-contaminated sand under terrestrial soil and counts seven organism occurrences. The paper identifies sandy soil with existing petroleum contamination and supplies an independent soil example. None of the seven source organisms was identified in this study. |
| E4 | data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml; Native source identification | supports | GOLD ecosystem 4204 identifies oil-contaminated sand under terrestrial soil and counts seven organism occurrences. The paper identifies sandy soil with existing petroleum contamination and supplies an independent soil example. None of the seven source organisms was identified in this study. |

## Limits And Additional Notes

- Field contamination predated sampling. The authors called the comparison sand conditionally pure and selected visibly different material from the site. The two sample groups had different grain-size distributions. The design does not isolate oil exposure from all other local substrate differences.
- The authors prepared loose and dense specimens from both groups of field sands. Across both packing conditions they performed 24 steady-state water permeability tests, 12 per source group. These specimens came from the twelve field samples. Additional sites, randomization and repeated transformations of individual field samples are unspecified.
- Bulk densities describe laboratory-prepared specimens. Permeability ranges describe water transport through those specimens, with no measurement of surface infiltration or field-scale drainage. No P value is printed for the loose or dense between-material comparisons. The abstract’s general permeability description differs from the dense specimens in Fig. 5 and the Results.
- GOLD ecosystem 4204 identifies oil-contaminated sand under terrestrial soil and counts seven organism occurrences. The paper identifies sandy soil with existing petroleum contamination and supplies an independent soil example. None of the seven source organisms was identified in this study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T002823Z-field-oil-sandy-soil-packing-and-permeability
kind: record
repository: CultureBotAI/HabitatMech
title: Packing of field-collected oil-contaminated sandy soil changes its water permeability
started_at: '2026-12-18T00:26:37.527474Z'
finished_at: '2026-12-18T00:28:23.413902Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the source, Table 1, Figure 5 and the author-reported
    sample and test counts. The new comparison was checked against the three existing
    primary studies.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Dense packing reduced the measured water filtration coefficient of field-collected
  oil-contaminated sandy soil. The loose packing range was 18.7–20.0 m/day and the
  dense packing range was 5.1–6.5 m/day. The local comparison sand spanned 17.3–19.8
  and 11.2–13.0 m/day under the same two packing conditions.
source:
  git_revision: 1def87f13a3cb7e0397c0f6002439491ebaf9f2d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
    sha256: f7d999193655e35caa350a083e8efbefa0ae8d809f85bc046e30c13f7acd20f2
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T100649Z-evrona-sandy-soil-wettability/review.yaml
    sha256: b47b8c71a0bac00242ea581637bee2d90067e4488761ce15d94213568fb17117
    role: context
  - path: reviews/structured/20261217T013051Z-richmound-oil-sandy-soil-aggregates/review.yaml
    sha256: ecbd14385101053c5b8dced3a4e4eb12361da8c7e2cce53213039e625ccc6895
    role: context
targets:
- target_id: habitatmech:GOLD.b689001db7
  label: oil-contaminated sandy soil
  path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
scope:
  description: Lange, Kotiukov and Lebedeva collected six oil-contaminated sandy soil
    samples and six local comparison samples at one abandoned field site. The authors
    report 17.5 g petroleum hydrocarbons per kg in the tested contaminated material.
    They did not report a per-sample concentration or name the locality.
  selection: GOLD ecosystem 4204 identifies oil-contaminated sand under terrestrial
    soil and counts seven organism occurrences. The paper identifies sandy soil with
    existing petroleum contamination and supplies an independent soil example. None
    of the seven source organisms was identified in this study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b689001db7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  locator: GOLD ecosystem 4204 and existing graphs
  summary: GOLD ecosystem 4204 identifies oil-contaminated sand under terrestrial
    soil and counts seven organism occurrences. The paper identifies sandy soil with
    existing petroleum contamination and supplies an independent soil example. None
    of the seven source organisms was identified in this study.
  snapshot_sha256: f7d999193655e35caa350a083e8efbefa0ae8d809f85bc046e30c13f7acd20f2
  accessed_at: '2026-12-18T00:28:23.413902Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3390/su15043599
  locator: Lange et al. (2023), Materials and Methods, Table 1, Figs. 2–5 and associated
    original Results, pp. 2–6.
  summary: Lange, Kotiukov and Lebedeva collected six oil-contaminated sandy soil
    samples and six local comparison samples at one abandoned field site. The authors
    report 17.5 g petroleum hydrocarbons per kg in the tested contaminated material.
    They did not report a per-sample concentration or name the locality. Table 1 reports
    weighted mean bulk densities of 1.32 and 1.51 g/cm³ for loose and dense contaminated
    sandy soil. Corresponding means for the comparison sand were 1.42 and 1.72 g/cm³.
    Contaminated sample ranges were 1.31–1.34 and 1.51–1.52 g/cm³. The authors do
    not explain the weighting. Figure 5 and the Results give a steady-state water
    filtration coefficient of 18.7–20.0 m/day in loosely packed contaminated sand
    and 5.1–6.5 m/day in densely packed contaminated sand. For the comparison sand
    the respective ranges were 17.3–19.8 and 11.2–13.0 m/day. Values were determined
    from measured water passage at a constant hydraulic gradient and reported at 10
    °C. Ranges are across specimens; the article gives no test statistic or uncertainty
    on a group difference. Figures 2–4 and the accompanying Results show coatings
    on contaminated grains and sand microaggregates 0.5–5.0 mm across. More than 51%
    of the contaminated material was in the 0.5–2.0 mm sieve fraction, compared with
    12–22% in the comparison sand. The authors did not experimentally establish when
    the coatings formed.
  snapshot_sha256: 7c655fd06a372698f19eae4afa675cf0889932862ef02c65ae45a4ba1cbf25e0
  accessed_at: '2026-12-18T00:28:23.413902Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261217T013051Z-richmound-oil-sandy-soil-aggregates/review.yaml
  locator: Richmound soil aggregates after oily-waste application
  summary: GOLD ecosystem 4204 identifies oil-contaminated sand under terrestrial
    soil and counts seven organism occurrences. The paper identifies sandy soil with
    existing petroleum contamination and supplies an independent soil example. None
    of the seven source organisms was identified in this study.
  snapshot_sha256: ecbd14385101053c5b8dced3a4e4eb12361da8c7e2cce53213039e625ccc6895
  accessed_at: '2026-12-18T00:28:23.413902Z'
  support: supports
- evidence_id: E4
  kind: database
  reference: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  locator: Native source identification
  summary: GOLD ecosystem 4204 identifies oil-contaminated sand under terrestrial
    soil and counts seven organism occurrences. The paper identifies sandy soil with
    existing petroleum contamination and supplies an independent soil example. None
    of the seven source organisms was identified in this study.
  snapshot_sha256: 2fe16f6382cbdabcc1cee8b14711335b1f1ec64bc41f255ac6b07f708f9885c1
  accessed_at: '2026-12-18T00:28:23.413902Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/field-oil-sandy-soil-packing-and-permeability/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/field-oil-sandy-soil-packing-and-permeability/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/field-oil-sandy-soil-packing-and-permeability/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Laboratory packing response of physically sampled oil-contaminated sandy
    soil
  outcome: supported
  summary: Table 1 reports weighted mean bulk densities of 1.32 and 1.51 g/cm³ for
    loose and dense contaminated sandy soil. Corresponding means for the comparison
    sand were 1.42 and 1.72 g/cm³. Contaminated sample ranges were 1.31–1.34 and 1.51–1.52
    g/cm³. The authors do not explain the weighting. Figure 5 and the Results give
    a steady-state water filtration coefficient of 18.7–20.0 m/day in loosely packed
    contaminated sand and 5.1–6.5 m/day in densely packed contaminated sand. For the
    comparison sand the respective ranges were 17.3–19.8 and 11.2–13.0 m/day. Values
    were determined from measured water passage at a constant hydraulic gradient and
    reported at 10 °C. Ranges are across specimens; the article gives no test statistic
    or uncertainty on a group difference. Figures 2–4 and the accompanying Results
    show coatings on contaminated grains and sand microaggregates 0.5–5.0 mm across.
    More than 51% of the contaminated material was in the 0.5–2.0 mm sieve fraction,
    compared with 12–22% in the comparison sand. The authors did not experimentally
    establish when the coatings formed.
  target_ids:
  - habitatmech:GOLD.b689001db7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: field-oil-sandy-soil-packing-and-permeability
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The oil-contaminated sandy soil record lacks an experimentally tested relationship
    between packing and steady-state water permeability
  description: Dense packing reduced the measured water filtration coefficient of
    field-collected oil-contaminated sandy soil. The loose packing range was 18.7–20.0
    m/day and the dense packing range was 5.1–6.5 m/day. The local comparison sand
    spanned 17.3–19.8 and 11.2–13.0 m/day under the same two packing conditions.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.b689001db7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the soil packing experiment and distinguish the prior field
    contamination contrast from the imposed packing.
  finding_ids:
  - F1
  acceptance_checks:
  - Match field-collected sandy soil and retain all seven frozen organism occurrences.
  - Keep prior source differences separate from the imposed packing treatments and
    the measured coefficient separate from field infiltration.
  - Retain all three earlier graphs and their evidence and report the observed direction
    in densely packed specimens.
  target_ids:
  - habitatmech:GOLD.b689001db7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
limitations:
- Field contamination predated sampling. The authors called the comparison sand conditionally
  pure and selected visibly different material from the site. The two sample groups
  had different grain-size distributions. The design does not isolate oil exposure
  from all other local substrate differences.
- The authors prepared loose and dense specimens from both groups of field sands.
  Across both packing conditions they performed 24 steady-state water permeability
  tests, 12 per source group. These specimens came from the twelve field samples.
  Additional sites, randomization and repeated transformations of individual field
  samples are unspecified.
- Bulk densities describe laboratory-prepared specimens. Permeability ranges describe
  water transport through those specimens, with no measurement of surface infiltration
  or field-scale drainage. No P value is printed for the loose or dense between-material
  comparisons. The abstract’s general permeability description differs from the dense
  specimens in Fig. 5 and the Results.
- GOLD ecosystem 4204 identifies oil-contaminated sand under terrestrial soil and
  counts seven organism occurrences. The paper identifies sandy soil with existing
  petroleum contamination and supplies an independent soil example. None of the seven
  source organisms was identified in this study.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T013051Z-richmound-oil-sandy-soil-aggregates
  relationship: The earlier Richmound study tested aggregate stability after oily
    waste application. This study tests water filtration in field-contaminated soil
    subsequently packed in the laboratory.
```
