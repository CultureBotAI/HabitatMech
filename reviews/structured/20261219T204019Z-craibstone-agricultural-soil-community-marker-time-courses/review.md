# Time courses of community DNA markers in the Craibstone agricultural-soil experiment

- Review: 20261219T204019Z-craibstone-agricultural-soil-community-marker-time-courses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T20:38:43.494127Z
- Finished UTC: 2026-12-19T20:40:19.393294Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 4b–c (p. 105) and Results (p. 103). In untreated portions over 30 days the two targeted amoA markers increased to 1.1 and 2.3 million DNA copies/g soil, respectively (within-arm ANOVA on log-transformed counts, P &lt; 0.05). The authors found no change over time for these markers in the 10 Pa acetylene arm. Means and SE represent three microcosms per treatment and sampling date. The study reports the within-arm time comparisons without a treatment-by-time test. Figure 4a (p. 105) and Results (p. 103). Starting at about 490,000 copies/g soil, the bacterial amoA marker declined to 340,000 by day 20 in untreated portions (within-arm ANOVA on log-transformed counts, P &lt; 0.05) and to 290,000 by day 10 in the 10 Pa acetylene portions (reported significant within that arm). The authors reported no further change in either arm through day 30. Means and SE represent three microcosms per treatment and sampling date. The two declines have different observation intervals and do not supply a between-arm test.

## Scope And Provenance

The existing Craibstone soil incubation graph and the separately measured marker DNA in the original source material.

Selection: The studied agricultural soil was taken from one field plot with ten sampling points and supplied the composite for this experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 703f593b3e40a745c705c67cfac3c8a8215c54a2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002259 | data/habitats/terrestrial/agricultural_soil.yaml | generated | agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002259 | The native validation passed. |
| overlay | passed | True | ENVO:00002259 | The native validation passed. |
| strict | passed | True | ENVO:00002259 | The native validation passed. |

## Scientific And Domain Assessments

### Within-treatment trajectories of targeted community markers in soil

evidence: supported. Targets: ENVO:00002259.

Soil from ten sampling points in the upper 10 cm of one Craibstone agricultural plot was pooled. Three separate microcosms supplied each treatment and destructive sampling date. Figure 4 compares untreated portions with the 10 Pa acetylene arm only. Figure 4b–c (p. 105) and Results (p. 103). In untreated portions over 30 days the two targeted amoA markers increased to 1.1 and 2.3 million DNA copies/g soil, respectively (within-arm ANOVA on log-transformed counts, P &lt; 0.05). The authors found no change over time for these markers in the 10 Pa acetylene arm. Means and SE represent three microcosms per treatment and sampling date. The study reports the within-arm time comparisons without a treatment-by-time test. Figure 4a (p. 105) and Results (p. 103). Starting at about 490,000 copies/g soil, the bacterial amoA marker declined to 340,000 by day 20 in untreated portions (within-arm ANOVA on log-transformed counts, P &lt; 0.05) and to 290,000 by day 10 in the 10 Pa acetylene portions (reported significant within that arm). The authors reported no further change in either arm through day 30. Means and SE represent three microcosms per treatment and sampling date. The two declines have different observation intervals and do not supply a between-arm test.

## Findings

### F1: The mineral-nitrogen graph omits the separately measured soil community markers

minor / open / confirmed; issue key: craibstone-agricultural-soil-community-marker-time-courses.

The original compared changes in three soil DNA markers under the same treatment series used in the mineral-pool graph. Figure 4 reports within-treatment trajectories for the two selected arms.

## Recommended Actions And Acceptance Checks

### ACT1

Add two within-treatment marker time courses to the existing Craibstone soil graph and retain its separate mineral-nitrogen edges.

- Preserve the existing three chemistry and context edges, four nodes and all three neighbouring studies.
- Attribute temporal comparisons to the individual arms and retain the two archaeal end values and distinct days of bacterial decline.
- Describe copies per gram, SE and three microcosms per harvest independently of the ten field subsamples.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00002259; agricultural_soil_acetylene_incubation | supports | The existing graph records the experimental context and two mineral-N pools. |
| E2 | PMID:19656195; Results, p. 103; Figure 4b–c, p. 105 | supports | Figure 4b–c (p. 105) and Results (p. 103). In untreated portions over 30 days the two targeted amoA markers increased to 1.1 and 2.3 million DNA copies/g soil, respectively (within-arm ANOVA on log-transformed counts, P &lt; 0.05). The authors found no change over time for these markers in the 10 Pa acetylene arm. Means and SE represent three microcosms per treatment and sampling date. The study reports the within-arm time comparisons without a treatment-by-time test. |
| E3 | PMID:19656195; Results, p. 103; Figure 4a, p. 105; soil samples and incubation, p. 100 | supports | Figure 4a (p. 105) and Results (p. 103). Starting at about 490,000 copies/g soil, the bacterial amoA marker declined to 340,000 by day 20 in untreated portions (within-arm ANOVA on log-transformed counts, P &lt; 0.05) and to 290,000 by day 10 in the 10 Pa acetylene portions (reported significant within that arm). The authors reported no further change in either arm through day 30. Means and SE represent three microcosms per treatment and sampling date. The two declines have different observation intervals and do not supply a between-arm test. Soil from ten sampling points in the upper 10 cm of one Craibstone agricultural plot was pooled. Three separate microcosms supplied each treatment and destructive sampling date. Figure 4 compares untreated portions with the 10 Pa acetylene arm only. |

## Limits And Additional Notes

- The two archaeal assays target distinct marker groups. They do not enumerate all soil archaea or cells. The bacterial assay likewise reports DNA copies per gram of soil.
- The reported differences test temporal change within a treatment. No between-arm or treatment-by-time test is identified for the copy-number comparisons.
- All microcosms came from the same composite of one agricultural plot. The DNA measurements do not partition the mineral-nitrogen change among organisms or quantify a field oxidation rate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T204019Z-craibstone-agricultural-soil-community-marker-time-courses
kind: record
repository: CultureBotAI/HabitatMech
title: Time courses of community DNA markers in the Craibstone agricultural-soil experiment
started_at: '2026-12-19T20:38:43.494127Z'
finished_at: '2026-12-19T20:40:19.393294Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original Results, Figure 4 and collection design
    against an independent primary-source reading. Checked the other study graphs
    and existing endpoints.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Figure 4b–c (p. 105) and Results (p. 103). In untreated portions over 30
  days the two targeted amoA markers increased to 1.1 and 2.3 million DNA copies/g
  soil, respectively (within-arm ANOVA on log-transformed counts, P < 0.05). The authors
  found no change over time for these markers in the 10 Pa acetylene arm. Means and
  SE represent three microcosms per treatment and sampling date. The study reports
  the within-arm time comparisons without a treatment-by-time test. Figure 4a (p.
  105) and Results (p. 103). Starting at about 490,000 copies/g soil, the bacterial
  amoA marker declined to 340,000 by day 20 in untreated portions (within-arm ANOVA
  on log-transformed counts, P < 0.05) and to 290,000 by day 10 in the 10 Pa acetylene
  portions (reported significant within that arm). The authors reported no further
  change in either arm through day 30. Means and SE represent three microcosms per
  treatment and sampling date. The two declines have different observation intervals
  and do not supply a between-arm test.
source:
  git_revision: 703f593b3e40a745c705c67cfac3c8a8215c54a2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: 6eb016848ed54b8c73da85c86bb1e573728f5af0da339abeffb640c961819b39
    role: target
  - path: reviews/structured/20261219T192014Z-giessen-cropland-nitrogen-and-community-markers/review.yaml
    sha256: ff446aeb39e5ad671b18b4e5bdcb8e9c4e779f24c150954ad4ffffb189aa0225
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00002259
  label: agricultural soil
  path: data/habitats/terrestrial/agricultural_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
scope:
  description: The existing Craibstone soil incubation graph and the separately measured
    marker DNA in the original source material.
  selection: The studied agricultural soil was taken from one field plot with ten
    sampling points and supplied the composite for this experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00002259
  locator: agricultural_soil_acetylene_incubation
  summary: The existing graph records the experimental context and two mineral-N pools.
  snapshot_sha256: 6eb016848ed54b8c73da85c86bb1e573728f5af0da339abeffb640c961819b39
  accessed_at: '2026-12-19T20:40:19.393294Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:19656195
  locator: Results, p. 103; Figure 4b–c, p. 105
  summary: Figure 4b–c (p. 105) and Results (p. 103). In untreated portions over 30
    days the two targeted amoA markers increased to 1.1 and 2.3 million DNA copies/g
    soil, respectively (within-arm ANOVA on log-transformed counts, P < 0.05). The
    authors found no change over time for these markers in the 10 Pa acetylene arm.
    Means and SE represent three microcosms per treatment and sampling date. The study
    reports the within-arm time comparisons without a treatment-by-time test.
  snapshot_sha256: e2f445b0c9764a4d746f7127b635c60b321294145c59f31ef3029053bfcdfbf6
  accessed_at: '2026-12-19T20:40:19.393294Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:19656195
  locator: Results, p. 103; Figure 4a, p. 105; soil samples and incubation, p. 100
  summary: Figure 4a (p. 105) and Results (p. 103). Starting at about 490,000 copies/g
    soil, the bacterial amoA marker declined to 340,000 by day 20 in untreated portions
    (within-arm ANOVA on log-transformed counts, P < 0.05) and to 290,000 by day 10
    in the 10 Pa acetylene portions (reported significant within that arm). The authors
    reported no further change in either arm through day 30. Means and SE represent
    three microcosms per treatment and sampling date. The two declines have different
    observation intervals and do not supply a between-arm test. Soil from ten sampling
    points in the upper 10 cm of one Craibstone agricultural plot was pooled. Three
    separate microcosms supplied each treatment and destructive sampling date. Figure
    4 compares untreated portions with the 10 Pa acetylene arm only.
  snapshot_sha256: e2f445b0c9764a4d746f7127b635c60b321294145c59f31ef3029053bfcdfbf6
  accessed_at: '2026-12-19T20:40:19.393294Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/craibstone-agricultural-soil-community-marker-time-courses/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/craibstone-agricultural-soil-community-marker-time-courses/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/craibstone-agricultural-soil-community-marker-time-courses/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Within-treatment trajectories of targeted community markers in soil
  outcome: supported
  summary: Soil from ten sampling points in the upper 10 cm of one Craibstone agricultural
    plot was pooled. Three separate microcosms supplied each treatment and destructive
    sampling date. Figure 4 compares untreated portions with the 10 Pa acetylene arm
    only. Figure 4b–c (p. 105) and Results (p. 103). In untreated portions over 30
    days the two targeted amoA markers increased to 1.1 and 2.3 million DNA copies/g
    soil, respectively (within-arm ANOVA on log-transformed counts, P < 0.05). The
    authors found no change over time for these markers in the 10 Pa acetylene arm.
    Means and SE represent three microcosms per treatment and sampling date. The study
    reports the within-arm time comparisons without a treatment-by-time test. Figure
    4a (p. 105) and Results (p. 103). Starting at about 490,000 copies/g soil, the
    bacterial amoA marker declined to 340,000 by day 20 in untreated portions (within-arm
    ANOVA on log-transformed counts, P < 0.05) and to 290,000 by day 10 in the 10
    Pa acetylene portions (reported significant within that arm). The authors reported
    no further change in either arm through day 30. Means and SE represent three microcosms
    per treatment and sampling date. The two declines have different observation intervals
    and do not supply a between-arm test.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: craibstone-agricultural-soil-community-marker-time-courses
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The mineral-nitrogen graph omits the separately measured soil community markers
  description: The original compared changes in three soil DNA markers under the same
    treatment series used in the mineral-pool graph. Figure 4 reports within-treatment
    trajectories for the two selected arms.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add two within-treatment marker time courses to the existing Craibstone
    soil graph and retain its separate mineral-nitrogen edges.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing three chemistry and context edges, four nodes and all three
    neighbouring studies.
  - Attribute temporal comparisons to the individual arms and retain the two archaeal
    end values and distinct days of bacterial decline.
  - Describe copies per gram, SE and three microcosms per harvest independently of
    the ten field subsamples.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- The two archaeal assays target distinct marker groups. They do not enumerate all
  soil archaea or cells. The bacterial assay likewise reports DNA copies per gram
  of soil.
- The reported differences test temporal change within a treatment. No between-arm
  or treatment-by-time test is identified for the copy-number comparisons.
- All microcosms came from the same composite of one agricultural plot. The DNA measurements
  do not partition the mineral-nitrogen change among organisms or quantify a field
  oxidation rate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T192014Z-giessen-cropland-nitrogen-and-community-markers
  relationship: follows_up
```
