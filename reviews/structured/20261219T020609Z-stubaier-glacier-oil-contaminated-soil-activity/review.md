# Community respiration and soil enzyme activity after nutrient addition to diesel-contaminated soil in the Stubai Alps

- Review: 20261219T020609Z-stubaier-glacier-oil-contaminated-soil-activity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:04:18.714170Z
- Finished UTC: 2026-12-19T02:06:09.304866Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Margesin and Schinner followed diesel-contaminated soil in six outdoor lysimeters over three summers. Soil collected from the fertilized lysimeters released more carbon dioxide in the first summer’s laboratory assays. The authors found no significant respiration difference in either later summer. They also measured two soil enzyme activities.

## Scope And Provenance

Whole-soil carbon dioxide release and enzyme activity measured in recovered soil after a field lysimeter perturbation.

Selection: The four earlier oil-contaminated soil graphs concern an isolate, a washing agent and two field hydrocarbon concentration series. None contains an experimental whole-soil respiration or hydrolysis comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4cde7bae888730962009f02993c855cfee1c78fa.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002875 | data/habitats/terrestrial/oil_contaminated_soil.yaml | generated | oil contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002875 | The native validation passed. |
| overlay | passed | True | ENVO:00002875 | The native validation passed. |
| strict | passed | True | ENVO:00002875 | The native validation passed. |

## Scientific And Domain Assessments

### Community respiration and soil enzyme activity after nutrient addition to diesel-contaminated soil in the Stubai Alps

evidence: supported. Targets: ENVO:00002875.

Near Eisgrat in the Stubai Alps, soil collected from the upper 0.1 m of one approximately 20 m² area had long-standing diesel-oil contamination. The investigators mixed the material and divided it among six outdoor lysimeters, three with mineral fertilizer and three untreated. The same units were sampled over three summers. Each recovered sample was analyzed in triplicate. In summer 1997, mean carbon dioxide evolved during a 48-hour laboratory assay was 83 µg CO₂ per g dry soil in untreated lysimeters and 223 µg CO₂ per g in fertilized lysimeters. Table 2 identifies the difference as significant at the 0.05 level. There were nine lysimeter-by-date observations per group. Figure 2D gives three-lysimeter means and SD at each visit. The assay measured total soil respiration without distinguishing diesel-derived carbon. The same 48-hour respiration assay yielded seasonal means of 99 and 119 µg CO₂ per g dry soil in untreated and fertilized soil in 1998, and 69 and 104 in 1999. Neither within-season treatment comparison reached significance. The seasonal tests used 18 and six observations per arm, respectively, from repeated sampling of the same three lysimeters. The seasonal median lipase activities in untreated and fertilized soil were 0.60 and 2.60 in 1997, 0.36 and 0.72 in 1998, and 0.04 and 0.42 in 1999, in the relative units of the original whole-soil assay. Table 2 marks each within-season contrast as significant at the 0.05 level. These are measurements of substrate hydrolysis by the recovered soil. The corresponding seasonal median catalase activities in untreated and fertilized soil were 0.52 and 5.53 in 1997, 1.12 and 5.30 in 1998, and 0.86 and 3.25 in 1999, in relative assay units. Table 2 marks all three within-season contrasts as significant at the 0.05 level. The experiment does not assign enzyme activity to any particular organism.

## Findings

### F1: The oil contaminated soil record lacks the measured whole-soil response to nutrient addition at Eisgrat

minor / open / confirmed; issue key: stubaier-glacier-oil-contaminated-soil-activity.

Margesin and Schinner followed diesel-contaminated soil in six outdoor lysimeters over three summers. Soil collected from the fertilized lysimeters released more carbon dioxide in the first summer’s laboratory assays. The authors found no significant respiration difference in either later summer. They also measured two soil enzyme activities.

## Recommended Actions And Acceptance Checks

### ACT1

Add seasonal whole-soil respiration and potential enzyme activity after nutrient addition to chronically diesel-contaminated alpine soil.

- Preserve both GOLD paths and their organism assertion counts, ENVO grounding and four prior graphs.
- Verify the seasonal treatment pairs against the table and differentiate the early respiration effect from both later nulls.
- Preserve the source of the six field lysimeters, sampling across summers, assay repeat counts, units and limits of attribution.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_soil.yaml; Native ENVO oil contaminated soil owner and four previous graphs | supports | Two GOLD paths ground to this record. The alpine field soil is an independent, field-collected example of the named contamination. |
| E2 | PMID:11425732; Methods, pp. 3127–3128, previously contaminated field material, single collection area and six outdoor lysimeters; Table 1, sampling dates | supports | Near Eisgrat in the Stubai Alps, soil collected from the upper 0.1 m of one approximately 20 m² area had long-standing diesel-oil contamination. The investigators mixed the material and divided it among six outdoor lysimeters, three with mineral fertilizer and three untreated. The same units were sampled over three summers. Each recovered sample was analyzed in triplicate. |
| E3 | PMID:11425732; Figure 2D on p. 3130, Table 2 on p. 3131 and Methods on p. 3128, 48-hour whole-soil respiration in summer 1997 | supports | In summer 1997, mean carbon dioxide evolved during a 48-hour laboratory assay was 83 µg CO₂ per g dry soil in untreated lysimeters and 223 µg CO₂ per g in fertilized lysimeters. Table 2 identifies the difference as significant at the 0.05 level. There were nine lysimeter-by-date observations per group. Figure 2D gives three-lysimeter means and SD at each visit. The assay measured total soil respiration without distinguishing diesel-derived carbon. |
| E4 | PMID:11425732; Table 2 p. 3131, respiration means and d/e significance footnotes in summers 1998 and 1999; Figure 2D time series | supports | The same 48-hour respiration assay yielded seasonal means of 99 and 119 µg CO₂ per g dry soil in untreated and fertilized soil in 1998, and 69 and 104 in 1999. Neither within-season treatment comparison reached significance. The seasonal tests used 18 and six observations per arm, respectively, from repeated sampling of the same three lysimeters. |
| E5 | PMID:11425732; Table 2 p. 3131, lipase medians, footnotes a–e; Figure 2F p. 3130 and Methods p. 3128 | supports | The seasonal median lipase activities in untreated and fertilized soil were 0.60 and 2.60 in 1997, 0.36 and 0.72 in 1998, and 0.04 and 0.42 in 1999, in the relative units of the original whole-soil assay. Table 2 marks each within-season contrast as significant at the 0.05 level. These are measurements of substrate hydrolysis by the recovered soil. |
| E6 | PMID:11425732; Table 2 p. 3131, catalase medians, footnotes a–e; Figure 2E p. 3130 and Methods p. 3128 | supports | The corresponding seasonal median catalase activities in untreated and fertilized soil were 0.52 and 5.53 in 1997, 1.12 and 5.30 in 1998, and 0.86 and 3.25 in 1999, in relative assay units. Table 2 marks all three within-season contrasts as significant at the 0.05 level. The experiment does not assign enzyme activity to any particular organism. |

## Limits And Additional Notes

- One chronically contaminated site supplied all the soil. The independent treatment units were three lysimeters per group. Seasonal tests included repeated dates from those units. Each sample underwent triplicate analysis.
- The 48-hour assays measured total carbon dioxide released by the recovered soil. Carbon sources were not partitioned, and no control separated biological from abiotic carbon dioxide production. The experiment does not quantify mineralization of the diesel fraction or an in situ field flux.
- Catalase and lipase activities are separate whole-soil assays in relative units. Table 2 supplies seasonal medians and a within-season significance flag for each. It supplies no exact P values, seasonal dispersion or taxon-specific attribution.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T020609Z-stubaier-glacier-oil-contaminated-soil-activity
kind: record
repository: CultureBotAI/HabitatMech
title: Community respiration and soil enzyme activity after nutrient addition to diesel-contaminated
  soil in the Stubai Alps
started_at: '2026-12-19T02:04:18.714170Z'
finished_at: '2026-12-19T02:06:09.304866Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the original field material,
    seasonal assay means and medians, significant and nonsignificant comparisons,
    and the number of separate lysimeters.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Margesin and Schinner followed diesel-contaminated soil in six outdoor lysimeters
  over three summers. Soil collected from the fertilized lysimeters released more
  carbon dioxide in the first summer’s laboratory assays. The authors found no significant
  respiration difference in either later summer. They also measured two soil enzyme
  activities.
source:
  git_revision: 4cde7bae888730962009f02993c855cfee1c78fa
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_soil.yaml
    sha256: 568aa7d1b01f85d885e9acd12dc012437519d1bd2d85962c64dcb2992b2d6d66
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261217T180351Z-daura-refinery-soil-tillage-and-oil-residues/review.yaml
    sha256: d05eba6ee2c7c8bafa7b6a307c9166a65419b8f4acac2541162724c6f6cdb215
    role: context
targets:
- target_id: ENVO:00002875
  label: oil contaminated soil
  path: data/habitats/terrestrial/oil_contaminated_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative study graph
scope:
  description: Whole-soil carbon dioxide release and enzyme activity measured in recovered
    soil after a field lysimeter perturbation.
  selection: The four earlier oil-contaminated soil graphs concern an isolate, a washing
    agent and two field hydrocarbon concentration series. None contains an experimental
    whole-soil respiration or hydrolysis comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002875
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_soil.yaml
  locator: Native ENVO oil contaminated soil owner and four previous graphs
  summary: Two GOLD paths ground to this record. The alpine field soil is an independent,
    field-collected example of the named contamination.
  snapshot_sha256: 568aa7d1b01f85d885e9acd12dc012437519d1bd2d85962c64dcb2992b2d6d66
  accessed_at: '2026-12-19T02:06:09.304866Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:11425732
  locator: Methods, pp. 3127–3128, previously contaminated field material, single
    collection area and six outdoor lysimeters; Table 1, sampling dates
  summary: Near Eisgrat in the Stubai Alps, soil collected from the upper 0.1 m of
    one approximately 20 m² area had long-standing diesel-oil contamination. The investigators
    mixed the material and divided it among six outdoor lysimeters, three with mineral
    fertilizer and three untreated. The same units were sampled over three summers.
    Each recovered sample was analyzed in triplicate.
  snapshot_sha256: b88e9651b508792830845d4bba2d3df606b92629620a15f1f60a06cf3e5aa2c6
  accessed_at: '2026-12-19T02:06:09.304866Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:11425732
  locator: Figure 2D on p. 3130, Table 2 on p. 3131 and Methods on p. 3128, 48-hour
    whole-soil respiration in summer 1997
  summary: In summer 1997, mean carbon dioxide evolved during a 48-hour laboratory
    assay was 83 µg CO₂ per g dry soil in untreated lysimeters and 223 µg CO₂ per
    g in fertilized lysimeters. Table 2 identifies the difference as significant at
    the 0.05 level. There were nine lysimeter-by-date observations per group. Figure
    2D gives three-lysimeter means and SD at each visit. The assay measured total
    soil respiration without distinguishing diesel-derived carbon.
  snapshot_sha256: b88e9651b508792830845d4bba2d3df606b92629620a15f1f60a06cf3e5aa2c6
  accessed_at: '2026-12-19T02:06:09.304866Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:11425732
  locator: Table 2 p. 3131, respiration means and d/e significance footnotes in summers
    1998 and 1999; Figure 2D time series
  summary: The same 48-hour respiration assay yielded seasonal means of 99 and 119
    µg CO₂ per g dry soil in untreated and fertilized soil in 1998, and 69 and 104
    in 1999. Neither within-season treatment comparison reached significance. The
    seasonal tests used 18 and six observations per arm, respectively, from repeated
    sampling of the same three lysimeters.
  snapshot_sha256: b88e9651b508792830845d4bba2d3df606b92629620a15f1f60a06cf3e5aa2c6
  accessed_at: '2026-12-19T02:06:09.304866Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: PMID:11425732
  locator: Table 2 p. 3131, lipase medians, footnotes a–e; Figure 2F p. 3130 and Methods
    p. 3128
  summary: The seasonal median lipase activities in untreated and fertilized soil
    were 0.60 and 2.60 in 1997, 0.36 and 0.72 in 1998, and 0.04 and 0.42 in 1999,
    in the relative units of the original whole-soil assay. Table 2 marks each within-season
    contrast as significant at the 0.05 level. These are measurements of substrate
    hydrolysis by the recovered soil.
  snapshot_sha256: b88e9651b508792830845d4bba2d3df606b92629620a15f1f60a06cf3e5aa2c6
  accessed_at: '2026-12-19T02:06:09.304866Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: PMID:11425732
  locator: Table 2 p. 3131, catalase medians, footnotes a–e; Figure 2E p. 3130 and
    Methods p. 3128
  summary: The corresponding seasonal median catalase activities in untreated and
    fertilized soil were 0.52 and 5.53 in 1997, 1.12 and 5.30 in 1998, and 0.86 and
    3.25 in 1999, in relative assay units. Table 2 marks all three within-season contrasts
    as significant at the 0.05 level. The experiment does not assign enzyme activity
    to any particular organism.
  snapshot_sha256: b88e9651b508792830845d4bba2d3df606b92629620a15f1f60a06cf3e5aa2c6
  accessed_at: '2026-12-19T02:06:09.304866Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oil_contaminated_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/stubaier-glacier-oil-contaminated-soil-activity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/stubaier-glacier-oil-contaminated-soil-activity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/stubaier-glacier-oil-contaminated-soil-activity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Community respiration and soil enzyme activity after nutrient addition to
    diesel-contaminated soil in the Stubai Alps
  outcome: supported
  summary: Near Eisgrat in the Stubai Alps, soil collected from the upper 0.1 m of
    one approximately 20 m² area had long-standing diesel-oil contamination. The investigators
    mixed the material and divided it among six outdoor lysimeters, three with mineral
    fertilizer and three untreated. The same units were sampled over three summers.
    Each recovered sample was analyzed in triplicate. In summer 1997, mean carbon
    dioxide evolved during a 48-hour laboratory assay was 83 µg CO₂ per g dry soil
    in untreated lysimeters and 223 µg CO₂ per g in fertilized lysimeters. Table 2
    identifies the difference as significant at the 0.05 level. There were nine lysimeter-by-date
    observations per group. Figure 2D gives three-lysimeter means and SD at each visit.
    The assay measured total soil respiration without distinguishing diesel-derived
    carbon. The same 48-hour respiration assay yielded seasonal means of 99 and 119
    µg CO₂ per g dry soil in untreated and fertilized soil in 1998, and 69 and 104
    in 1999. Neither within-season treatment comparison reached significance. The
    seasonal tests used 18 and six observations per arm, respectively, from repeated
    sampling of the same three lysimeters. The seasonal median lipase activities in
    untreated and fertilized soil were 0.60 and 2.60 in 1997, 0.36 and 0.72 in 1998,
    and 0.04 and 0.42 in 1999, in the relative units of the original whole-soil assay.
    Table 2 marks each within-season contrast as significant at the 0.05 level. These
    are measurements of substrate hydrolysis by the recovered soil. The corresponding
    seasonal median catalase activities in untreated and fertilized soil were 0.52
    and 5.53 in 1997, 1.12 and 5.30 in 1998, and 0.86 and 3.25 in 1999, in relative
    assay units. Table 2 marks all three within-season contrasts as significant at
    the 0.05 level. The experiment does not assign enzyme activity to any particular
    organism.
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: stubaier-glacier-oil-contaminated-soil-activity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The oil contaminated soil record lacks the measured whole-soil response to
    nutrient addition at Eisgrat
  description: Margesin and Schinner followed diesel-contaminated soil in six outdoor
    lysimeters over three summers. Soil collected from the fertilized lysimeters released
    more carbon dioxide in the first summer’s laboratory assays. The authors found
    no significant respiration difference in either later summer. They also measured
    two soil enzyme activities.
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
  - ENVO:00002875
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add seasonal whole-soil respiration and potential enzyme activity after
    nutrient addition to chronically diesel-contaminated alpine soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both GOLD paths and their organism assertion counts, ENVO grounding and
    four prior graphs.
  - Verify the seasonal treatment pairs against the table and differentiate the early
    respiration effect from both later nulls.
  - Preserve the source of the six field lysimeters, sampling across summers, assay
    repeat counts, units and limits of attribution.
  target_ids:
  - ENVO:00002875
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- One chronically contaminated site supplied all the soil. The independent treatment
  units were three lysimeters per group. Seasonal tests included repeated dates from
  those units. Each sample underwent triplicate analysis.
- The 48-hour assays measured total carbon dioxide released by the recovered soil.
  Carbon sources were not partitioned, and no control separated biological from abiotic
  carbon dioxide production. The experiment does not quantify mineralization of the
  diesel fraction or an in situ field flux.
- Catalase and lipase activities are separate whole-soil assays in relative units.
  Table 2 supplies seasonal medians and a within-season significance flag for each.
  It supplies no exact P values, seasonal dispersion or taxon-specific attribution.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T180351Z-daura-refinery-soil-tillage-and-oil-residues
  relationship: follows_up
```
