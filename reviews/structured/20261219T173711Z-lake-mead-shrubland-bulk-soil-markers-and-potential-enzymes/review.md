# Microbial marker abundance and potential enzyme activity in bulk soil of nitrogen-treated Lake Mead shrubland

- Review: 20261219T173711Z-lake-mead-shrubland-bulk-soil-markers-and-potential-enzymes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T17:35:58.340695Z
- Finished UTC: 2026-12-19T17:37:11.582192Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Field nitrogen addition had no detectable effect on the fungal and bacterial markers at Site 1. Potential enzyme profiles responded differently in bulk soil and surface crust across the three sites.

## Scope And Provenance

Bulk soil at 0–10 cm under shrubs and in their interspaces, with surface crust used only for the depth-interaction test.

Selection: The native GOLD path designates shrubland bulk soil; the frozen organism count is zero. The separate BioSample inventory counts 16, and a later study is identified as Gs0159120. Neither connects the Nevada plots to this registry. Sinsabaugh and colleagues independently identify the 0–10 cm samples from southern Nevada as bulk soil. They collected separate 0–0.5 cm surface crust samples. The new case uses the bulk soil from below shrub canopies and the spaces between them.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c1cef30b2eb6aed153aa599add77598078fbfea6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e7de4a8838 | data/habitats/terrestrial/bulk_soil__10935218.yaml | generated | shrubland bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e7de4a8838 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e7de4a8838 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e7de4a8838 | The native validation passed. |

## Scientific And Domain Assessments

### Gene copy abundance and potential extracellular enzyme activity after field nitrogen addition

graph: concern. Targets: habitatmech:GOLD.e7de4a8838.

Table 3, Site 1 only. Five plots per nitrogen treatment supplied paired canopy and interspace composites. In ambient, N7 and N15 order, bulk-soil fungal 18S means ± SD were 3.42 ± 1.12, 6.50 ± 4.67 and 5.82 ± 5.92 under shrubs, and 0.708 ± 0.365, 0.914 ± 0.244 and 0.740 ± 0.210 between shrubs, all ×10⁷ gene copies/g soil. The authors reported no detectable N effect in either horizon. Table S4 gives the overall N term P = 0.8499 and N-by-horizon P = 0.9145. Neither test compares individual bulk-soil means. Table 3, Site 1, five field plots per treatment. In ambient, N7 and N15 order, canopy bacterial 16S means ± SD were 2.35 ± 0.464, 2.34 ± 1.01 and 3.97 ± 2.44, and interspace means were 1.04 ± 0.298, 1.29 ± 0.351 and 1.09 ± 0.878, all ×10⁸ gene copies/g bulk soil. The authors detected no N effect in either horizon. Table S4 gives P = 0.8068 for the overall N term and P = 0.9291 for N by horizon. Gene copies quantify the marker and do not directly count cells. Methods, Table 5, Fig. 3 and Table S3. Five plots per field N level at each of three sites supplied paired samples from beneath shrubs and between them. The authors compared four potential extracellular enzyme activities in collected soil. The multivariate nitrogen and nitrogen-by-depth tests span both bulk soil and surface crust. Results give P = 0.0039 and 0.0045, respectively. Table S3 gives P = 0.0109 and 0.0292 for the same named terms. Neither supplies a bulk-only treatment test. Assay wells are technical repeats. The Methods use an hourly rate whereas the Table 5 header gives a daily rate. Soil Enzyme Activity Results, Table 5, Fig. 3 and Table S3. For high N versus ambient, potential alkaline phosphatase increased by 59% in the 0–10 cm bulk soil (relative interaction intensity 0.23) and decreased by 54% in the separately collected surface crust. The intermediate dose gave the highest bulk-soil mean at both canopy positions. Table S3’s alkaline phosphatase N-by-depth test gives F = 3.95, P = 0.0216. The statistics compare the responses of the two depths. No adjusted within-bulk dose comparison appears in that table. Table 5 and Fig. 3. Potential alanine aminopeptidase rose across the three treatment means in both bulk-soil positions. The authors report a relative change of +116% at the high N dose versus ambient in bulk soil (relative interaction intensity 0.37). In Table S3 the enzyme’s N main effect across horizons was P = 0.0364, and N by depth was P = 0.1583. The latter provides no significant evidence that this enzyme’s response differed between depths.

## Findings

### F1: The nine-edge Lake Mead graph omits the study’s microbial gene markers and enzyme responses

minor / open / confirmed; issue key: lake-mead-shrubland-bulk-soil-markers-and-potential-enzymes.

The existing same-study graph covered soil chemistry and net nitrogen transformations. It did not include either aggregate microbial marker or the potential enzyme activities measured in the recovered bulk soil.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the existing Lake Mead graph with five marker and enzyme comparisons. Retain the nine existing edges, the other three graphs, the original membership and the history.

- Keep the old nine edges and three other graphs.
- Retain canopy and interspace on the same experimental plots and the one-site boundary on the marker nulls.
- Compare joint-horizon model tests with their scope, including conflicting omnibus P values and activity time units.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.3389/fmicb.2015.00819; Methods and Table 3, bulk-soil rows | supports | Table 3, Site 1 only. Five plots per nitrogen treatment supplied paired canopy and interspace composites. In ambient, N7 and N15 order, bulk-soil fungal 18S means ± SD were 3.42 ± 1.12, 6.50 ± 4.67 and 5.82 ± 5.92 under shrubs, and 0.708 ± 0.365, 0.914 ± 0.244 and 0.740 ± 0.210 between shrubs, all ×10⁷ gene copies/g soil. The authors reported no detectable N effect in either horizon. Table S4 gives the overall N term P = 0.8499 and N-by-horizon P = 0.9145. Neither test compares individual bulk-soil means. Table 3, Site 1, five field plots per treatment. In ambient, N7 and N15 order, canopy bacterial 16S means ± SD were 2.35 ± 0.464, 2.34 ± 1.01 and 3.97 ± 2.44, and interspace means were 1.04 ± 0.298, 1.29 ± 0.351 and 1.09 ± 0.878, all ×10⁸ gene copies/g bulk soil. The authors detected no N effect in either horizon. Table S4 gives P = 0.8068 for the overall N term and P = 0.9291 for N by horizon. Gene copies quantify the marker and do not directly count cells. |
| E2 | DOI:10.3389/fmicb.2015.00819; Methods, Table 5, Fig. 3 and Soil Enzyme Activity Results | supports | Methods, Table 5, Fig. 3 and Table S3. Five plots per field N level at each of three sites supplied paired samples from beneath shrubs and between them. The authors compared four potential extracellular enzyme activities in collected soil. The multivariate nitrogen and nitrogen-by-depth tests span both bulk soil and surface crust. Results give P = 0.0039 and 0.0045, respectively. Table S3 gives P = 0.0109 and 0.0292 for the same named terms. Neither supplies a bulk-only treatment test. Assay wells are technical repeats. The Methods use an hourly rate whereas the Table 5 header gives a daily rate. Soil Enzyme Activity Results, Table 5, Fig. 3 and Table S3. For high N versus ambient, potential alkaline phosphatase increased by 59% in the 0–10 cm bulk soil (relative interaction intensity 0.23) and decreased by 54% in the separately collected surface crust. The intermediate dose gave the highest bulk-soil mean at both canopy positions. Table S3’s alkaline phosphatase N-by-depth test gives F = 3.95, P = 0.0216. The statistics compare the responses of the two depths. No adjusted within-bulk dose comparison appears in that table. Table 5 and Fig. 3. Potential alanine aminopeptidase rose across the three treatment means in both bulk-soil positions. The authors report a relative change of +116% at the high N dose versus ambient in bulk soil (relative interaction intensity 0.37). In Table S3 the enzyme’s N main effect across horizons was P = 0.0364, and N by depth was P = 0.1583. The latter provides no significant evidence that this enzyme’s response differed between depths. |
| E3 | DOI:10.3389/fmicb.2015.00819; Supplementary Tables S3–S4, model terms N addition and N by horizon/depth | supports | Methods, Table 5, Fig. 3 and Table S3. Five plots per field N level at each of three sites supplied paired samples from beneath shrubs and between them. The authors compared four potential extracellular enzyme activities in collected soil. The multivariate nitrogen and nitrogen-by-depth tests span both bulk soil and surface crust. Results give P = 0.0039 and 0.0045, respectively. Table S3 gives P = 0.0109 and 0.0292 for the same named terms. Neither supplies a bulk-only treatment test. Assay wells are technical repeats. The Methods use an hourly rate whereas the Table 5 header gives a daily rate. Table 3, Site 1 only. Five plots per nitrogen treatment supplied paired canopy and interspace composites. In ambient, N7 and N15 order, bulk-soil fungal 18S means ± SD were 3.42 ± 1.12, 6.50 ± 4.67 and 5.82 ± 5.92 under shrubs, and 0.708 ± 0.365, 0.914 ± 0.244 and 0.740 ± 0.210 between shrubs, all ×10⁷ gene copies/g soil. The authors reported no detectable N effect in either horizon. Table S4 gives the overall N term P = 0.8499 and N-by-horizon P = 0.9145. Neither test compares individual bulk-soil means. |

## Limits And Additional Notes

- Gene copies/g measure the assayed markers; the field treatment did not significantly affect these markers.
- The enzyme assays measure potential activities; they do not assign a microbial producer or establish in-situ mineralization rates.
- The article and supplement disagree on exact multivariate P values, and Table 5 and the Methods use different time denominators.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T173711Z-lake-mead-shrubland-bulk-soil-markers-and-potential-enzymes
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial marker abundance and potential enzyme activity in bulk soil of nitrogen-treated
  Lake Mead shrubland
started_at: '2026-12-19T17:35:58.340695Z'
finished_at: '2026-12-19T17:37:11.582192Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the original sampling units, results, both activity
    units, marker means and standard deviations, and the exact model rows in the original
    supplement. An independent reader checked the original PDF tables.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Field nitrogen addition had no detectable effect on the fungal and bacterial
  markers at Site 1. Potential enzyme profiles responded differently in bulk soil
  and surface crust across the three sites.
source:
  git_revision: c1cef30b2eb6aed153aa599add77598078fbfea6
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__10935218.yaml
    sha256: 26bc00553086cf6ae63a0d8e7573f92a3ae64391cf447103fc8020dace78562a
    role: target
  - path: reviews/structured/20261218T011617Z-lake-mead-shrubland-bulk-soil-nitrogen-addition/review.yaml
    sha256: bde4e2fa834794b9f4bac8b6f8a604cb3e75c9f3fdd5686917c956136683cf3e
    role: context
targets:
- target_id: habitatmech:GOLD.e7de4a8838
  label: shrubland bulk soil
  path: data/habitats/terrestrial/bulk_soil__10935218.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
    role: Authoritative study graph
scope:
  description: Bulk soil at 0–10 cm under shrubs and in their interspaces, with surface
    crust used only for the depth-interaction test.
  selection: The native GOLD path designates shrubland bulk soil; the frozen organism
    count is zero. The separate BioSample inventory counts 16, and a later study is
    identified as Gs0159120. Neither connects the Nevada plots to this registry. Sinsabaugh
    and colleagues independently identify the 0–10 cm samples from southern Nevada
    as bulk soil. They collected separate 0–0.5 cm surface crust samples. The new
    case uses the bulk soil from below shrub canopies and the spaces between them.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e7de4a8838
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.3389/fmicb.2015.00819
  locator: Methods and Table 3, bulk-soil rows
  summary: Table 3, Site 1 only. Five plots per nitrogen treatment supplied paired
    canopy and interspace composites. In ambient, N7 and N15 order, bulk-soil fungal
    18S means ± SD were 3.42 ± 1.12, 6.50 ± 4.67 and 5.82 ± 5.92 under shrubs, and
    0.708 ± 0.365, 0.914 ± 0.244 and 0.740 ± 0.210 between shrubs, all ×10⁷ gene copies/g
    soil. The authors reported no detectable N effect in either horizon. Table S4
    gives the overall N term P = 0.8499 and N-by-horizon P = 0.9145. Neither test
    compares individual bulk-soil means. Table 3, Site 1, five field plots per treatment.
    In ambient, N7 and N15 order, canopy bacterial 16S means ± SD were 2.35 ± 0.464,
    2.34 ± 1.01 and 3.97 ± 2.44, and interspace means were 1.04 ± 0.298, 1.29 ± 0.351
    and 1.09 ± 0.878, all ×10⁸ gene copies/g bulk soil. The authors detected no N
    effect in either horizon. Table S4 gives P = 0.8068 for the overall N term and
    P = 0.9291 for N by horizon. Gene copies quantify the marker and do not directly
    count cells.
  snapshot_sha256: aaa0baa26851761677fd00b82fefa63199c836c4299779bc0417f89f5f5cdd13
  accessed_at: '2026-12-19T17:37:11.582192Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3389/fmicb.2015.00819
  locator: Methods, Table 5, Fig. 3 and Soil Enzyme Activity Results
  summary: Methods, Table 5, Fig. 3 and Table S3. Five plots per field N level at
    each of three sites supplied paired samples from beneath shrubs and between them.
    The authors compared four potential extracellular enzyme activities in collected
    soil. The multivariate nitrogen and nitrogen-by-depth tests span both bulk soil
    and surface crust. Results give P = 0.0039 and 0.0045, respectively. Table S3
    gives P = 0.0109 and 0.0292 for the same named terms. Neither supplies a bulk-only
    treatment test. Assay wells are technical repeats. The Methods use an hourly rate
    whereas the Table 5 header gives a daily rate. Soil Enzyme Activity Results, Table
    5, Fig. 3 and Table S3. For high N versus ambient, potential alkaline phosphatase
    increased by 59% in the 0–10 cm bulk soil (relative interaction intensity 0.23)
    and decreased by 54% in the separately collected surface crust. The intermediate
    dose gave the highest bulk-soil mean at both canopy positions. Table S3’s alkaline
    phosphatase N-by-depth test gives F = 3.95, P = 0.0216. The statistics compare
    the responses of the two depths. No adjusted within-bulk dose comparison appears
    in that table. Table 5 and Fig. 3. Potential alanine aminopeptidase rose across
    the three treatment means in both bulk-soil positions. The authors report a relative
    change of +116% at the high N dose versus ambient in bulk soil (relative interaction
    intensity 0.37). In Table S3 the enzyme’s N main effect across horizons was P
    = 0.0364, and N by depth was P = 0.1583. The latter provides no significant evidence
    that this enzyme’s response differed between depths.
  snapshot_sha256: aaa0baa26851761677fd00b82fefa63199c836c4299779bc0417f89f5f5cdd13
  accessed_at: '2026-12-19T17:37:11.582192Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3389/fmicb.2015.00819
  locator: Supplementary Tables S3–S4, model terms N addition and N by horizon/depth
  summary: Methods, Table 5, Fig. 3 and Table S3. Five plots per field N level at
    each of three sites supplied paired samples from beneath shrubs and between them.
    The authors compared four potential extracellular enzyme activities in collected
    soil. The multivariate nitrogen and nitrogen-by-depth tests span both bulk soil
    and surface crust. Results give P = 0.0039 and 0.0045, respectively. Table S3
    gives P = 0.0109 and 0.0292 for the same named terms. Neither supplies a bulk-only
    treatment test. Assay wells are technical repeats. The Methods use an hourly rate
    whereas the Table 5 header gives a daily rate. Table 3, Site 1 only. Five plots
    per nitrogen treatment supplied paired canopy and interspace composites. In ambient,
    N7 and N15 order, bulk-soil fungal 18S means ± SD were 3.42 ± 1.12, 6.50 ± 4.67
    and 5.82 ± 5.92 under shrubs, and 0.708 ± 0.365, 0.914 ± 0.244 and 0.740 ± 0.210
    between shrubs, all ×10⁷ gene copies/g soil. The authors reported no detectable
    N effect in either horizon. Table S4 gives the overall N term P = 0.8499 and N-by-horizon
    P = 0.9145. Neither test compares individual bulk-soil means.
  snapshot_sha256: 85f9dfa2e43e172e7e3599064ced6461d954ca4a2f11ac8981d5e3ca14c43f63
  accessed_at: '2026-12-19T17:37:11.582192Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__10935218.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/lake-mead-shrubland-bulk-soil-markers-and-potential-enzymes/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/lake-mead-shrubland-bulk-soil-markers-and-potential-enzymes/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/lake-mead-shrubland-bulk-soil-markers-and-potential-enzymes/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Gene copy abundance and potential extracellular enzyme activity after field
    nitrogen addition
  outcome: concern
  summary: Table 3, Site 1 only. Five plots per nitrogen treatment supplied paired
    canopy and interspace composites. In ambient, N7 and N15 order, bulk-soil fungal
    18S means ± SD were 3.42 ± 1.12, 6.50 ± 4.67 and 5.82 ± 5.92 under shrubs, and
    0.708 ± 0.365, 0.914 ± 0.244 and 0.740 ± 0.210 between shrubs, all ×10⁷ gene copies/g
    soil. The authors reported no detectable N effect in either horizon. Table S4
    gives the overall N term P = 0.8499 and N-by-horizon P = 0.9145. Neither test
    compares individual bulk-soil means. Table 3, Site 1, five field plots per treatment.
    In ambient, N7 and N15 order, canopy bacterial 16S means ± SD were 2.35 ± 0.464,
    2.34 ± 1.01 and 3.97 ± 2.44, and interspace means were 1.04 ± 0.298, 1.29 ± 0.351
    and 1.09 ± 0.878, all ×10⁸ gene copies/g bulk soil. The authors detected no N
    effect in either horizon. Table S4 gives P = 0.8068 for the overall N term and
    P = 0.9291 for N by horizon. Gene copies quantify the marker and do not directly
    count cells. Methods, Table 5, Fig. 3 and Table S3. Five plots per field N level
    at each of three sites supplied paired samples from beneath shrubs and between
    them. The authors compared four potential extracellular enzyme activities in collected
    soil. The multivariate nitrogen and nitrogen-by-depth tests span both bulk soil
    and surface crust. Results give P = 0.0039 and 0.0045, respectively. Table S3
    gives P = 0.0109 and 0.0292 for the same named terms. Neither supplies a bulk-only
    treatment test. Assay wells are technical repeats. The Methods use an hourly rate
    whereas the Table 5 header gives a daily rate. Soil Enzyme Activity Results, Table
    5, Fig. 3 and Table S3. For high N versus ambient, potential alkaline phosphatase
    increased by 59% in the 0–10 cm bulk soil (relative interaction intensity 0.23)
    and decreased by 54% in the separately collected surface crust. The intermediate
    dose gave the highest bulk-soil mean at both canopy positions. Table S3’s alkaline
    phosphatase N-by-depth test gives F = 3.95, P = 0.0216. The statistics compare
    the responses of the two depths. No adjusted within-bulk dose comparison appears
    in that table. Table 5 and Fig. 3. Potential alanine aminopeptidase rose across
    the three treatment means in both bulk-soil positions. The authors report a relative
    change of +116% at the high N dose versus ambient in bulk soil (relative interaction
    intensity 0.37). In Table S3 the enzyme’s N main effect across horizons was P
    = 0.0364, and N by depth was P = 0.1583. The latter provides no significant evidence
    that this enzyme’s response differed between depths.
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: lake-mead-shrubland-bulk-soil-markers-and-potential-enzymes
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The nine-edge Lake Mead graph omits the study’s microbial gene markers and
    enzyme responses
  description: The existing same-study graph covered soil chemistry and net nitrogen
    transformations. It did not include either aggregate microbial marker or the potential
    enzyme activities measured in the recovered bulk soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the existing Lake Mead graph with five marker and enzyme comparisons.
    Retain the nine existing edges, the other three graphs, the original membership
    and the history.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the old nine edges and three other graphs.
  - Retain canopy and interspace on the same experimental plots and the one-site boundary
    on the marker nulls.
  - Compare joint-horizon model tests with their scope, including conflicting omnibus
    P values and activity time units.
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
    role: Authoritative study graph
limitations:
- Gene copies/g measure the assayed markers; the field treatment did not significantly
  affect these markers.
- The enzyme assays measure potential activities; they do not assign a microbial producer
  or establish in-situ mineralization rates.
- The article and supplement disagree on exact multivariate P values, and Table 5
  and the Methods use different time denominators.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T011617Z-lake-mead-shrubland-bulk-soil-nitrogen-addition
  relationship: follows_up
```
