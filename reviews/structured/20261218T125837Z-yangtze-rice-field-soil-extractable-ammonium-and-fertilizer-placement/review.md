# Fertilizer management and extractable ammonium at two depths in Yangtze basin rice fields

- Review: 20261218T125837Z-yangtze-rice-field-soil-extractable-ammonium-and-fertilizer-placement
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T12:57:04.630145Z
- Finished UTC: 2026-12-18T12:58:37.791439Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the same seasonal urea-N input, the one-time deep regimen yielded less extractable ammonium near the surface and more at 12 cm on day 30 than the split regimen at both sites. The difference at 12 cm declined over successive visits.

## Scope And Provenance

One management-to-ammonium relationship in the agricultural soil synthesis graph. These two rice-field soils supply an independent study of that habitat.

Selection: The edge previously had review-level support. Existing direct field evidence in this graph concerns nitrate export from a separate pasture experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 01c69deee57aeae1e4e49f28fbd319e14503a64e.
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

### Soil ammonium responses to field fertilizer management at matched sample positions

evidence: supported. Targets: ENVO:00002259.

Liu et al., 2014 field experiment, Fig. 4 and S1 Data. At each of two sites, four randomized-block plots per treatment received equal seasonal urea-N in split applications or once at depth. At the central sampling position on day 30, split versus one-time treatment gave 193.9 versus 130.2 mg NH₄–N/kg dry soil at 2 cm and 109.0 versus 604.4 at 12 cm in Jiangyan. In Guangde the corresponding pairs were 245.8 versus 78.8 and 152.0 versus 935.6. At 12 cm in Jiangyan the pairs converged to 45.7 versus 320.5 at day 60 and 29.1 versus 37.5 at day 90. These are extractable ammonium concentrations at matched coordinates in each field. The study reports no tests for individual coordinate pairs. Timing, initial dose and placement varied together.

## Findings

### F1: Fertilizer-management effects on soil ammonium lack a quantitative field comparison

minor / open / confirmed; issue key: yangtze-rice-field-soil-extractable-ammonium-and-fertilizer-placement.

The existing management edge has a review of substrate supply. It omits experimentally measured differences by soil depth and time under equal seasonal inputs.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field-measured depth and time dependence of extractable ammonium under two fertilizer regimens to the management edge.

- Verify field materials, treatment assignment, seasonal input equivalence, dates, dry-soil basis and the eight source rows used for day 30.
- Separate the influence of the combined management regimens from individual timing, dose and placement effects.
- Verify that unrelated graph elements, source attestations, earlier evidence and identifiers are preserved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/agricultural_soil.yaml; Agricultural nitrogen nitrification loss, fertilizer controls ammonium availability | supports | The synthesis edge cites a substrate-supply review. Other studies in this owner address distinct soil physics, carbon allocation or nitrogen transformations. |
| E2 | reviews/structured/20261217T223050Z-russell-ranch-agricultural-soil-microbial-carbon-use/review.yaml; Russell Ranch agricultural soil review | supports | The previous study examined glucose-derived carbon use. Its citations and all other earlier evidence are retained. |
| E3 | PMID:27861491; Experiment 2 field design, Table 2, sample and chemical analysis, Figure 2, Figure 4 and accompanying Results. | supports | Liu et al. (2016) compared two urea regimens with the same seasonal nitrogen input in four randomized-block plots each at two Yangtze basin field sites. Extractable ammonium-N was measured in spatially resolved soil samples on three dates in 2014. |
| E4 | DOI:10.1371/journal.pone.0166002.s001; S1 Data, Fig 4 worksheet, rows 3, 8, 57, 62, 81, 86, 135 and 140. Central profile at 2 and 12 cm. Columns C, H and M correspond to days 30, 60 and 90. | supports | Liu et al., 2014 field experiment, Fig. 4 and S1 Data. At each of two sites, four randomized-block plots per treatment received equal seasonal urea-N in split applications or once at depth. At the central sampling position on day 30, split versus one-time treatment gave 193.9 versus 130.2 mg NH₄–N/kg dry soil at 2 cm and 109.0 versus 604.4 at 12 cm in Jiangyan. In Guangde the corresponding pairs were 245.8 versus 78.8 and 152.0 versus 935.6. At 12 cm in Jiangyan the pairs converged to 45.7 versus 320.5 at day 60 and 29.1 versus 37.5 at day 90. These are extractable ammonium concentrations at matched coordinates in each field. The study reports no tests for individual coordinate pairs. Timing, initial dose and placement varied together. |

## Limits And Additional Notes

- The regimens varied timing, initial dose and vertical placement together. The source publishes spatial means and gives no coordinate-specific uncertainty or tests.
- Spatial sampling positions and visits share their field plots. The ammonium pool alone cannot establish nitrogen transformation or transport rates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T125837Z-yangtze-rice-field-soil-extractable-ammonium-and-fertilizer-placement
kind: record
repository: CultureBotAI/HabitatMech
title: Fertilizer management and extractable ammonium at two depths in Yangtze basin
  rice fields
started_at: '2026-12-18T12:57:04.630145Z'
finished_at: '2026-12-18T12:58:37.791439Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent readers checked the original field design and the
    scope of the reported maxima against Figure 4. The supplementary workbook was
    read at shared coordinates and compared with the primary article’s sampling diagram
    and methods.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the same seasonal urea-N input, the one-time deep regimen yielded less
  extractable ammonium near the surface and more at 12 cm on day 30 than the split
  regimen at both sites. The difference at 12 cm declined over successive visits.
source:
  git_revision: 01c69deee57aeae1e4e49f28fbd319e14503a64e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: b6f394a8572eea22e6d6fa0da93f0ba9f9ce9f4f45343e78dfc87fd751045b58
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261217T223050Z-russell-ranch-agricultural-soil-microbial-carbon-use/review.yaml
    sha256: 12d089a73ab3a348c3357f683e051f3c2286ce70cd164fdba047a8651a53a032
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
  description: One management-to-ammonium relationship in the agricultural soil synthesis
    graph. These two rice-field soils supply an independent study of that habitat.
  selection: The edge previously had review-level support. Existing direct field evidence
    in this graph concerns nitrate export from a separate pasture experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/agricultural_soil.yaml
  locator: Agricultural nitrogen nitrification loss, fertilizer controls ammonium
    availability
  summary: The synthesis edge cites a substrate-supply review. Other studies in this
    owner address distinct soil physics, carbon allocation or nitrogen transformations.
  snapshot_sha256: 6e9a7ab529a0a3910000e1504aff1fcfeef8fd01400f0836c6c1d6050ba160a6
  accessed_at: '2026-12-18T12:58:37.791439Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261217T223050Z-russell-ranch-agricultural-soil-microbial-carbon-use/review.yaml
  locator: Russell Ranch agricultural soil review
  summary: The previous study examined glucose-derived carbon use. Its citations and
    all other earlier evidence are retained.
  snapshot_sha256: 12d089a73ab3a348c3357f683e051f3c2286ce70cd164fdba047a8651a53a032
  accessed_at: '2026-12-18T12:58:37.791439Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:27861491
  locator: Experiment 2 field design, Table 2, sample and chemical analysis, Figure
    2, Figure 4 and accompanying Results.
  summary: Liu et al. (2016) compared two urea regimens with the same seasonal nitrogen
    input in four randomized-block plots each at two Yangtze basin field sites. Extractable
    ammonium-N was measured in spatially resolved soil samples on three dates in 2014.
  snapshot_sha256: 5a0f4c5c1db4a5b374314beb02bdf31ed94da5f5d519057d2359a3c28baeb2c4
  accessed_at: '2026-12-18T12:58:37.791439Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0166002.s001
  locator: S1 Data, Fig 4 worksheet, rows 3, 8, 57, 62, 81, 86, 135 and 140. Central
    profile at 2 and 12 cm. Columns C, H and M correspond to days 30, 60 and 90.
  summary: Liu et al., 2014 field experiment, Fig. 4 and S1 Data. At each of two sites,
    four randomized-block plots per treatment received equal seasonal urea-N in split
    applications or once at depth. At the central sampling position on day 30, split
    versus one-time treatment gave 193.9 versus 130.2 mg NH₄–N/kg dry soil at 2 cm
    and 109.0 versus 604.4 at 12 cm in Jiangyan. In Guangde the corresponding pairs
    were 245.8 versus 78.8 and 152.0 versus 935.6. At 12 cm in Jiangyan the pairs
    converged to 45.7 versus 320.5 at day 60 and 29.1 versus 37.5 at day 90. These
    are extractable ammonium concentrations at matched coordinates in each field.
    The study reports no tests for individual coordinate pairs. Timing, initial dose
    and placement varied together.
  snapshot_sha256: 0d1eb80ba9e06b2713ea1bf35229554431e4837a7c3ef8848d5610ae965a97e0
  accessed_at: '2026-12-18T12:58:37.791439Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/yangtze-rice-field-soil-extractable-ammonium-and-fertilizer-placement/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/yangtze-rice-field-soil-extractable-ammonium-and-fertilizer-placement/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/yangtze-rice-field-soil-extractable-ammonium-and-fertilizer-placement/projected.tsv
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
  topic: Soil ammonium responses to field fertilizer management at matched sample
    positions
  outcome: supported
  summary: Liu et al., 2014 field experiment, Fig. 4 and S1 Data. At each of two sites,
    four randomized-block plots per treatment received equal seasonal urea-N in split
    applications or once at depth. At the central sampling position on day 30, split
    versus one-time treatment gave 193.9 versus 130.2 mg NH₄–N/kg dry soil at 2 cm
    and 109.0 versus 604.4 at 12 cm in Jiangyan. In Guangde the corresponding pairs
    were 245.8 versus 78.8 and 152.0 versus 935.6. At 12 cm in Jiangyan the pairs
    converged to 45.7 versus 320.5 at day 60 and 29.1 versus 37.5 at day 90. These
    are extractable ammonium concentrations at matched coordinates in each field.
    The study reports no tests for individual coordinate pairs. Timing, initial dose
    and placement varied together.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: yangtze-rice-field-soil-extractable-ammonium-and-fertilizer-placement
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Fertilizer-management effects on soil ammonium lack a quantitative field
    comparison
  description: The existing management edge has a review of substrate supply. It omits
    experimentally measured differences by soil depth and time under equal seasonal
    inputs.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field-measured depth and time dependence of extractable ammonium
    under two fertilizer regimens to the management edge.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify field materials, treatment assignment, seasonal input equivalence, dates,
    dry-soil basis and the eight source rows used for day 30.
  - Separate the influence of the combined management regimens from individual timing,
    dose and placement effects.
  - Verify that unrelated graph elements, source attestations, earlier evidence and
    identifiers are preserved.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- The regimens varied timing, initial dose and vertical placement together. The source
  publishes spatial means and gives no coordinate-specific uncertainty or tests.
- Spatial sampling positions and visits share their field plots. The ammonium pool
  alone cannot establish nitrogen transformation or transport rates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T223050Z-russell-ranch-agricultural-soil-microbial-carbon-use
  relationship: The preceding Russell Ranch review covers carbon allocation. This
    separate Chinese rice-field trial tests nitrogen fertilizer management against
    extractable soil ammonium.
```
