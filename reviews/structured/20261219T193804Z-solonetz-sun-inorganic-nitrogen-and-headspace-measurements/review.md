# Supplementary soil nitrogen and gas measurements in Da’an solonetz

- Review: 20261219T193804Z-solonetz-sun-inorganic-nitrogen-and-headspace-measurements
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T19:35:20.115699Z
- Finished UTC: 2026-12-19T19:38:04.824948Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The supplement identifies the extracted soil nitrogen pools and weekly gas measurement. Figures S1 and S2 distinguish residual ammonium at 56 days from the weekly gas series. The combination of weekly measurements for main Fig. 2b remains unspecified.

## Scope And Provenance

The two analytical evidence notes in the Da’an solonetz graph.

Selection: The two notes report unavailable supplementary analytical details.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9456cfe5a9855f6b3767ac96bdcb86aad51a85f8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002255 | data/habitats/terrestrial/solonetz.yaml | generated | solonetz |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002255 | The native validation passed. |
| overlay | passed | True | ENVO:00002255 | The native validation passed. |
| strict | passed | True | ENVO:00002255 | The native validation passed. |

## Scientific And Domain Assessments

### Soil nitrogen pools and repeated gas measurement

evidence: concern. Targets: ENVO:00002255.

The supplement identifies the extracted soil nitrogen pools and weekly gas measurement. Figures S1 and S2 distinguish residual ammonium at 56 days from the weekly gas series. The combination of weekly measurements for main Fig. 2b remains unspecified.

## Findings

### F1: Analytical methods and supplementary figures are available from the publisher

minor / open / confirmed; issue key: solonetz-sun-inorganic-nitrogen-and-headspace-measurements.

The supplement identifies the extracted soil nitrogen pools and weekly gas measurement. Figures S1 and S2 distinguish residual ammonium at 56 days from the weekly gas series. The combination of weekly measurements for main Fig. 2b remains unspecified.

## Recommended Actions And Acceptance Checks

### ACT1

Identify the analytical methods, the day-56 soil ammonium contrast and the weekly gas series, retaining the uncertainty about the main gas summary.

- The two notes retain the original treatment contrast and separate the soil and gas axes.
- All identifiers, prior history, sibling graphs and attestations are preserved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00002255; solonetz_sun2021_acetylene_microcosm; context and response edge evidence notes. | supports | Both existing notes report unavailable supplemental analytical details. |
| E2 | PMID:34389794; Supplementary information, soil physicochemical and gas analytical methods, Figs S1–S2 and captions. | supports | The supplement identifies the extracted soil nitrogen pools and weekly gas measurement. Figures S1 and S2 distinguish residual ammonium at 56 days from the weekly gas series. The combination of weekly measurements for main Fig. 2b remains unspecified. |
| E3 | PMID:34389794; Main Figure 2a–b, solonetz bars, significance letters and dry-soil units. | supports | The day-56 urea and urea-plus-acetylene bars have different letters for the combined pool and gas summary. |
| E4 | PMID:34389794; Original Methods, first Results subsection and caption of Fig. 2. | supports | The design used triplicate microcosms. The Results point to main Fig. 2b and the separate weekly series in Fig. S2. |

## Limits And Additional Notes

- Eight weeks of repeated measurements. The source gives no formula for the time aggregation in Fig. 2b or rate divisor on the two printed gas axes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T193804Z-solonetz-sun-inorganic-nitrogen-and-headspace-measurements
kind: record
repository: CultureBotAI/HabitatMech
title: Supplementary soil nitrogen and gas measurements in Da’an solonetz
started_at: '2026-12-19T19:35:20.115699Z'
finished_at: '2026-12-19T19:38:04.824948Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the publisher supplement and its embedded plots, the
    main article and Fig. 2 against the authoritative overlay and projected record.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The supplement identifies the extracted soil nitrogen pools and weekly gas
  measurement. Figures S1 and S2 distinguish residual ammonium at 56 days from the
  weekly gas series. The combination of weekly measurements for main Fig. 2b remains
  unspecified.
source:
  git_revision: 9456cfe5a9855f6b3767ac96bdcb86aad51a85f8
  state: git_commit
  inputs:
  - path: curation/causal_graphs/solonetz.yaml
    sha256: cdb9feda6da741db183383ab4c9dec01aecabd7ae442943f90c13939ae84c95e
    role: context
  - path: data/habitats/terrestrial/solonetz.yaml
    sha256: 58d7c1b99fd5a2653194deb7390a882ed471df3fd8d76221f4d230d46b7b467b
    role: target
  - path: reviews/structured/20261217T103701Z-karcag-solonetz-soil-lipid-amendment/review.yaml
    sha256: f560a781197220b10846fb490f20f956aaa26129bc37ccdf2544fc0ec12737e2
    role: context
targets:
- target_id: ENVO:00002255
  label: solonetz
  path: data/habitats/terrestrial/solonetz.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative study graph
scope:
  description: The two analytical evidence notes in the Da’an solonetz graph.
  selection: The two notes report unavailable supplementary analytical details.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002255
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00002255
  locator: solonetz_sun2021_acetylene_microcosm; context and response edge evidence
    notes.
  summary: Both existing notes report unavailable supplemental analytical details.
  snapshot_sha256: cdb9feda6da741db183383ab4c9dec01aecabd7ae442943f90c13939ae84c95e
  accessed_at: '2026-12-19T19:38:04.824948Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:34389794
  locator: Supplementary information, soil physicochemical and gas analytical methods,
    Figs S1–S2 and captions.
  summary: The supplement identifies the extracted soil nitrogen pools and weekly
    gas measurement. Figures S1 and S2 distinguish residual ammonium at 56 days from
    the weekly gas series. The combination of weekly measurements for main Fig. 2b
    remains unspecified.
  snapshot_sha256: 43229d2a85aa52444fd8aecc46295f0eea3d771c6bd5ce08f0dd6b5edd7d1861
  accessed_at: '2026-12-19T19:38:04.824948Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:34389794
  locator: Main Figure 2a–b, solonetz bars, significance letters and dry-soil units.
  summary: The day-56 urea and urea-plus-acetylene bars have different letters for
    the combined pool and gas summary.
  snapshot_sha256: c99c57db2ff3d9ef950425f4989f2eab1a4212c576bea66d41d8e08905f7a322
  accessed_at: '2026-12-19T19:38:04.824948Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:34389794
  locator: Original Methods, first Results subsection and caption of Fig. 2.
  summary: The design used triplicate microcosms. The Results point to main Fig. 2b
    and the separate weekly series in Fig. S2.
  snapshot_sha256: 9b15f5c47bd8183eae75d5907b856ec04c80393d24b319f4745b9e5b8ec99f57
  accessed_at: '2026-12-19T19:38:04.824948Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/solonetz.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/solonetz-sun-inorganic-nitrogen-and-headspace-measurements/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/solonetz-sun-inorganic-nitrogen-and-headspace-measurements/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/solonetz-sun-inorganic-nitrogen-and-headspace-measurements/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil nitrogen pools and repeated gas measurement
  outcome: concern
  summary: The supplement identifies the extracted soil nitrogen pools and weekly
    gas measurement. Figures S1 and S2 distinguish residual ammonium at 56 days from
    the weekly gas series. The combination of weekly measurements for main Fig. 2b
    remains unspecified.
  target_ids:
  - ENVO:00002255
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: solonetz-sun-inorganic-nitrogen-and-headspace-measurements
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Analytical methods and supplementary figures are available from the publisher
  description: The supplement identifies the extracted soil nitrogen pools and weekly
    gas measurement. Figures S1 and S2 distinguish residual ammonium at 56 days from
    the weekly gas series. The combination of weekly measurements for main Fig. 2b
    remains unspecified.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002255
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Identify the analytical methods, the day-56 soil ammonium contrast
    and the weekly gas series, retaining the uncertainty about the main gas summary.
  finding_ids:
  - F1
  acceptance_checks:
  - The two notes retain the original treatment contrast and separate the soil and
    gas axes.
  - All identifiers, prior history, sibling graphs and attestations are preserved.
  target_ids:
  - ENVO:00002255
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative study graph
limitations:
- Eight weeks of repeated measurements. The source gives no formula for the time aggregation
  in Fig. 2b or rate divisor on the two printed gas axes.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T103701Z-karcag-solonetz-soil-lipid-amendment
  relationship: follows_up
```
