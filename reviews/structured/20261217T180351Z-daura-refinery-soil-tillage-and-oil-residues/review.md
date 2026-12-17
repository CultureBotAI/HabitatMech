# Tillage and residual oil in refinery-sludge field plots at Daura

- Review: 20261217T180351Z-daura-refinery-soil-tillage-and-oil-residues
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T18:02:12.375330Z
- Finished UTC: 2026-12-17T18:03:51.484741Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

For seasonal applications, the oil content measured at 0–15 cm after four months was 0.160%, 0.070% and 0.020% in tilled plots at the three loadings, compared with 0.420%, 0.160% and 0.075% in the corresponding untilled plots.

## Scope And Provenance

Sludge-treated surface soil at one Iraqi refinery, including the seasonal treatment plots observed over four months.

Selection: Soil mixed with refinery wastewater-treatment sludge had measured oil concentrations above the study control. The additions use the native oil-contaminated soil identity.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b872f39d700f80af1c2218a826d1228f1d7b8c4d.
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

### Residual oil in tilled and untilled refinery-soil plots

evidence: supported. Targets: ENVO:00002875.

At Daura Refinery in Iraq, the investigator established 24 outdoor plots in local loamy sand and incorporated oily wastewater-treatment sludge into the surface soil of 18 plots. Six plots served as controls. Three loading levels and three application schedules each had one plot with weekly tillage and one without subsequent tillage. Three subsamples within a plot were pooled for measurement. For seasonal applications, the oil content measured at 0–15 cm after four months was 0.160%, 0.070% and 0.020% in tilled plots at the three loadings, compared with 0.420%, 0.160% and 0.075% in the corresponding untilled plots. From day one to month four, extractable surface-soil oil decreased in each of the six seasonal treatment plots. Across increasing sludge loadings, the relative decreases were 95.7%, 92.1% and 89.9% with tillage and 85.9%, 80.0% and 74.5% without it.

## Findings

### F1: Tilled seasonal plots had lower residual oil after four months at each of three sludge loadings

minor / open / confirmed; issue key: daura-refinery-soil-tillage-and-oil-residues.

At Daura Refinery in Iraq, the investigator established 24 outdoor plots in local loamy sand and incorporated oily wastewater-treatment sludge into the surface soil of 18 plots. Six plots served as controls. Three loading levels and three application schedules each had one plot with weekly tillage and one without subsequent tillage. Three subsamples within a plot were pooled for measurement. For seasonal applications, the oil content measured at 0–15 cm after four months was 0.160%, 0.070% and 0.020% in tilled plots at the three loadings, compared with 0.420%, 0.160% and 0.075% in the corresponding untilled plots. From day one to month four, extractable surface-soil oil decreased in each of the six seasonal treatment plots. Across increasing sludge loadings, the relative decreases were 95.7%, 92.1% and 89.9% with tillage and 85.9%, 80.0% and 74.5% without it.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Daura soil comparison with its chemical endpoint and preserve all earlier graphs.

- Check all six paired concentrations and distinguish day-one baselines from final values.
- Confirm matching application schedule and sludge-to-soil ratios for the tillage comparisons.
- Read previously reported graphs against the authoritative overlay and retain them.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_soil.yaml; Native identity and source attestation | supports | Soil mixed with refinery wastewater-treatment sludge had measured oil concentrations above the study control. The additions use the native oil-contaminated soil identity. |
| E2 | https://doi.org/10.24018/ejeng.2018.3.9.876; Materials and methods, pp. 1–2, Tables I–III | supports | At Daura Refinery in Iraq, the investigator established 24 outdoor plots in local loamy sand and incorporated oily wastewater-treatment sludge into the surface soil of 18 plots. Six plots served as controls. Three loading levels and three application schedules each had one plot with weekly tillage and one without subsequent tillage. Three subsamples within a plot were pooled for measurement. |
| E3 | https://doi.org/10.24018/ejeng.2018.3.9.876; Results, Table V, seasonal treatments and control at 0–15 cm | supports | For seasonal applications, the oil content measured at 0–15 cm after four months was 0.160%, 0.070% and 0.020% in tilled plots at the three loadings, compared with 0.420%, 0.160% and 0.075% in the corresponding untilled plots. From day one to month four, extractable surface-soil oil decreased in each of the six seasonal treatment plots. Across increasing sludge loadings, the relative decreases were 95.7%, 92.1% and 89.9% with tillage and 85.9%, 80.0% and 74.5% without it. |

## Limits And Additional Notes

- Each treatment combination occupied one field plot. Within-plot subsamples were pooled and did not provide independent treatment replicates.
- Changes in solvent-extractable oil can include losses through evaporation, movement and degradation. The field measurements did not partition those processes.
- The formal soil owner applies to plots with measured elevations in oil. The nearby plots that did not receive sludge are study controls.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T180351Z-daura-refinery-soil-tillage-and-oil-residues
kind: record
repository: CultureBotAI/HabitatMech
title: Tillage and residual oil in refinery-sludge field plots at Daura
started_at: '2026-12-17T18:02:12.375330Z'
finished_at: '2026-12-17T18:03:51.484741Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original five-page paper, examined the plot layout
    description and independently transcribed the initial and final measurements in
    Table V.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: For seasonal applications, the oil content measured at 0–15 cm after four
  months was 0.160%, 0.070% and 0.020% in tilled plots at the three loadings, compared
  with 0.420%, 0.160% and 0.075% in the corresponding untilled plots.
source:
  git_revision: b872f39d700f80af1c2218a826d1228f1d7b8c4d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_soil.yaml
    sha256: f7f4ebbffee78a7e1c8b2855243a57abc53b4f563539aa831f0ad313647a43f8
    role: target
  - path: reviews/structured/20261216T233030Z-fairbanks-field-oil-contaminated-soil/review.yaml
    sha256: 5070ab7af4216ef28bb9dc50faebbaec41c8618a783f474587db94ff1a154d6b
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
  description: Sludge-treated surface soil at one Iraqi refinery, including the seasonal
    treatment plots observed over four months.
  selection: Soil mixed with refinery wastewater-treatment sludge had measured oil
    concentrations above the study control. The additions use the native oil-contaminated
    soil identity.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002875
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_soil.yaml
  locator: Native identity and source attestation
  summary: Soil mixed with refinery wastewater-treatment sludge had measured oil concentrations
    above the study control. The additions use the native oil-contaminated soil identity.
  snapshot_sha256: f7f4ebbffee78a7e1c8b2855243a57abc53b4f563539aa831f0ad313647a43f8
  accessed_at: '2026-12-17T18:03:51.484741Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.24018/ejeng.2018.3.9.876
  locator: Materials and methods, pp. 1–2, Tables I–III
  summary: At Daura Refinery in Iraq, the investigator established 24 outdoor plots
    in local loamy sand and incorporated oily wastewater-treatment sludge into the
    surface soil of 18 plots. Six plots served as controls. Three loading levels and
    three application schedules each had one plot with weekly tillage and one without
    subsequent tillage. Three subsamples within a plot were pooled for measurement.
  snapshot_sha256: 068b084dc3b5bc471422c927b0f86893cb72a8965a5a91bc0828a827142bc7e8
  accessed_at: '2026-12-17T18:03:51.484741Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.24018/ejeng.2018.3.9.876
  locator: Results, Table V, seasonal treatments and control at 0–15 cm
  summary: For seasonal applications, the oil content measured at 0–15 cm after four
    months was 0.160%, 0.070% and 0.020% in tilled plots at the three loadings, compared
    with 0.420%, 0.160% and 0.075% in the corresponding untilled plots. From day one
    to month four, extractable surface-soil oil decreased in each of the six seasonal
    treatment plots. Across increasing sludge loadings, the relative decreases were
    95.7%, 92.1% and 89.9% with tillage and 85.9%, 80.0% and 74.5% without it.
  snapshot_sha256: 068b084dc3b5bc471422c927b0f86893cb72a8965a5a91bc0828a827142bc7e8
  accessed_at: '2026-12-17T18:03:51.484741Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/daura-refinery-soil-tillage-and-oil-residues/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/daura-refinery-soil-tillage-and-oil-residues/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/daura-refinery-soil-tillage-and-oil-residues/projected.tsv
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
  topic: Residual oil in tilled and untilled refinery-soil plots
  outcome: supported
  summary: At Daura Refinery in Iraq, the investigator established 24 outdoor plots
    in local loamy sand and incorporated oily wastewater-treatment sludge into the
    surface soil of 18 plots. Six plots served as controls. Three loading levels and
    three application schedules each had one plot with weekly tillage and one without
    subsequent tillage. Three subsamples within a plot were pooled for measurement.
    For seasonal applications, the oil content measured at 0–15 cm after four months
    was 0.160%, 0.070% and 0.020% in tilled plots at the three loadings, compared
    with 0.420%, 0.160% and 0.075% in the corresponding untilled plots. From day one
    to month four, extractable surface-soil oil decreased in each of the six seasonal
    treatment plots. Across increasing sludge loadings, the relative decreases were
    95.7%, 92.1% and 89.9% with tillage and 85.9%, 80.0% and 74.5% without it.
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: daura-refinery-soil-tillage-and-oil-residues
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Tilled seasonal plots had lower residual oil after four months at each of
    three sludge loadings
  description: At Daura Refinery in Iraq, the investigator established 24 outdoor
    plots in local loamy sand and incorporated oily wastewater-treatment sludge into
    the surface soil of 18 plots. Six plots served as controls. Three loading levels
    and three application schedules each had one plot with weekly tillage and one
    without subsequent tillage. Three subsamples within a plot were pooled for measurement.
    For seasonal applications, the oil content measured at 0–15 cm after four months
    was 0.160%, 0.070% and 0.020% in tilled plots at the three loadings, compared
    with 0.420%, 0.160% and 0.075% in the corresponding untilled plots. From day one
    to month four, extractable surface-soil oil decreased in each of the six seasonal
    treatment plots. Across increasing sludge loadings, the relative decreases were
    95.7%, 92.1% and 89.9% with tillage and 85.9%, 80.0% and 74.5% without it.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00002875
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Daura soil comparison with its chemical endpoint and preserve
    all earlier graphs.
  finding_ids:
  - F1
  acceptance_checks:
  - Check all six paired concentrations and distinguish day-one baselines from final
    values.
  - Confirm matching application schedule and sludge-to-soil ratios for the tillage
    comparisons.
  - Read previously reported graphs against the authoritative overlay and retain them.
  target_ids:
  - ENVO:00002875
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- Each treatment combination occupied one field plot. Within-plot subsamples were
  pooled and did not provide independent treatment replicates.
- Changes in solvent-extractable oil can include losses through evaporation, movement
  and degradation. The field measurements did not partition those processes.
- The formal soil owner applies to plots with measured elevations in oil. The nearby
  plots that did not receive sludge are study controls.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T233030Z-fairbanks-field-oil-contaminated-soil
  relationship: The Fairbanks review supported a nutrient-amendment comparison. The
    Daura study adds a distinct field tillage comparison. The evidence categories
    and scope of the three prior graphs are retained.
```
