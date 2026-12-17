# Fraser grassland soil rewetting measurement node types

- Review: 20261216T111849Z-fraser-microcosm-measurement-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T11:17:08.926069Z
- Finished UTC: 2026-12-16T11:18:49.114881Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fraser and colleagues observed the highest carbon dioxide release rate at the first six-minute reading. The authors report a mean 41% of the 96-hour total released in the first 24 hours. This latter measurement is a dimensionless fraction of the cumulative soil gas release. Figure 2 labels its plotted period as 94 hours; the denominator for the reported percentage is specified in the Results. Reclassify fraser_microcosm_early and fraser_microcosm_day from STATE to ENVIRONMENTAL_PARAMETER. Relabel fraser_microcosm_day as “Fraction of 96-hour cumulative carbon dioxide release occurring in the first 24 hours”.

## Scope And Provenance

Review the two outcome node types in fraser_microcosm_soil_rewetting_early_carbon_dioxide_pulse. Review the label for the first-day release fraction.

Selection: The two STATE nodes in this study at the applied revision 50f17fe9cb5c07c007d9eb78c378c11c496a3b34.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b29657e383aa9bc1be30beb3a1b656251cd47f03.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b1d707114a | data/habitats/engineered/soil__5796ed83.yaml | generated | microcosm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Scientific input and applied record agreement | passed | True | habitatmech:GOLD.b1d707114a | The original study record, overlay, prior review and source history match the applied 50f17fe9cb5c07c007d9eb78c378c11c496a3b34 tree. The native capture verifies each reviewed input against the named original study commit. |
| Observed native finding lineage | passed | True | habitatmech:GOLD.b1d707114a | Inspected 2796 original-source and 3497 applied review bundles, including successor occurrences for this owner. The representation finding is new. |
| Native candidate projection and validation | passed | True | habitatmech:GOLD.b1d707114a | The native projection preserves every other field, history entry, edge and source attribution in this record. The exact candidate overlay and projected record passed native checks. |

## Scientific And Domain Assessments

### Study outcomes and their measurement compartments

representation: concern. Targets: habitatmech:GOLD.b1d707114a.

Fraser and colleagues observed the highest carbon dioxide release rate at the first six-minute reading. The authors report a mean 41% of the 96-hour total released in the first 24 hours. This latter measurement is a dimensionless fraction of the cumulative soil gas release. Figure 2 labels its plotted period as 94 hours; the denominator for the reported percentage is specified in the Results.

## Findings

### F1: Fraser grassland soil rewetting environmental outcomes are marked as cellular states

minor / open / confirmed; issue key: b1d707114a-soil-graph-measurement-types.

Fraser and colleagues observed the highest carbon dioxide release rate at the first six-minute reading. The authors report a mean 41% of the 96-hour total released in the first 24 hours. This latter measurement is a dimensionless fraction of the cumulative soil gas release. Figure 2 labels its plotted period as 94 hours; the denominator for the reported percentage is specified in the Results. Reclassify fraser_microcosm_early and fraser_microcosm_day from STATE to ENVIRONMENTAL_PARAMETER. Relabel fraser_microcosm_day as “Fraction of 96-hour cumulative carbon dioxide release occurring in the first 24 hours”.

## Recommended Actions And Acceptance Checks

### ACT1

Reclassify fraser_microcosm_early and fraser_microcosm_day from STATE to ENVIRONMENTAL_PARAMETER. Relabel fraser_microcosm_day as “Fraction of 96-hour cumulative carbon dioxide release occurring in the first 24 hours”.

- Match each stable node identifier and its scientific meaning to the reviewed change.
- Reproduce the generated record with the native forced canary, append one revision event and history record, and verify that reverting just the reviewed edits and event restores the original record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum | supports | STATE is a cellular bioenergetic or molecular state. ENVIRONMENTAL_PARAMETER describes a physicochemical axis of a habitat. |
| E2 | curation/causal_graphs/soil__5796ed83.yaml; fraser_microcosm_soil_rewetting_early_carbon_dioxide_pulse nodes fraser_microcosm_early and fraser_microcosm_day | supports | Both outcome nodes carry STATE in the examined overlay. |
| E3 | https://doi.org/10.1016/j.soilbio.2016.06.032; Methods for repeated drying and rewetting, Results paragraph on timing after wet-up and Figure 2. | supports | Fraser and colleagues observed the highest carbon dioxide release rate at the first six-minute reading. The authors report a mean 41% of the 96-hour total released in the first 24 hours. This latter measurement is a dimensionless fraction of the cumulative soil gas release. Figure 2 labels its plotted period as 94 hours; the denominator for the reported percentage is specified in the Results. |
| E4 | reviews/structured/20261216T105837Z-grassland-microcosm-rewetting/review.yaml; 20261216T105837Z-grassland-microcosm-rewetting | supports | The pre-application study review documents the original study, its compartment and evidentiary limits. |

## Limits And Additional Notes

- This finding concerns the two measured endpoints in the selected study. Its evidence, experimental design, prior qualification and other graphs keep their existing scope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T111849Z-fraser-microcosm-measurement-types
kind: record
repository: CultureBotAI/HabitatMech
title: Fraser grassland soil rewetting measurement node types
started_at: '2026-12-16T11:17:08.926069Z'
finished_at: '2026-12-16T11:18:49.114881Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the earlier study review, its applied overlay
    and the specified primary results against the native schema. The original study
    graph was prepared in a separate working session.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Fraser and colleagues observed the highest carbon dioxide release rate at
  the first six-minute reading. The authors report a mean 41% of the 96-hour total
  released in the first 24 hours. This latter measurement is a dimensionless fraction
  of the cumulative soil gas release. Figure 2 labels its plotted period as 94 hours;
  the denominator for the reported percentage is specified in the Results. Reclassify
  fraser_microcosm_early and fraser_microcosm_day from STATE to ENVIRONMENTAL_PARAMETER.
  Relabel fraser_microcosm_day as “Fraction of 96-hour cumulative carbon dioxide release
  occurring in the first 24 hours”.
source:
  git_revision: b29657e383aa9bc1be30beb3a1b656251cd47f03
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil__5796ed83.yaml
    sha256: ec2661e2f25c4b914031e5b5c6556bafac5aeab14f4e08fd91415c5e81008340
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/engineered/soil__5796ed83.yaml
    sha256: c22b4e4c1de71acb442171fce59ead2ccc7ab4cbf7e6aced963e58300f773d69
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T105837Z-grassland-microcosm-rewetting/review.yaml
    sha256: 7b655ea5daca89670bfec4cc8bf6abd448ebf8f2101db5a8f652a8731e70908b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.b1d707114a
  label: microcosm soil
  path: data/habitats/engineered/soil__5796ed83.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative causal graph overlay
scope:
  description: Review the two outcome node types in fraser_microcosm_soil_rewetting_early_carbon_dioxide_pulse.
    Review the label for the first-day release fraction.
  selection: The two STATE nodes in this study at the applied revision 50f17fe9cb5c07c007d9eb78c378c11c496a3b34.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b1d707114a
evidence:
- evidence_id: E1
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum
  support: supports
  summary: STATE is a cellular bioenergetic or molecular state. ENVIRONMENTAL_PARAMETER
    describes a physicochemical axis of a habitat.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
  accessed_at: '2026-12-16T11:18:49.114881Z'
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/soil__5796ed83.yaml
  locator: fraser_microcosm_soil_rewetting_early_carbon_dioxide_pulse nodes fraser_microcosm_early
    and fraser_microcosm_day
  support: supports
  summary: Both outcome nodes carry STATE in the examined overlay.
  snapshot_sha256: ec2661e2f25c4b914031e5b5c6556bafac5aeab14f4e08fd91415c5e81008340
  accessed_at: '2026-12-16T11:18:49.114881Z'
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2016.06.032
  locator: Methods for repeated drying and rewetting, Results paragraph on timing
    after wet-up and Figure 2.
  support: supports
  summary: Fraser and colleagues observed the highest carbon dioxide release rate
    at the first six-minute reading. The authors report a mean 41% of the 96-hour
    total released in the first 24 hours. This latter measurement is a dimensionless
    fraction of the cumulative soil gas release. Figure 2 labels its plotted period
    as 94 hours; the denominator for the reported percentage is specified in the Results.
  snapshot_sha256: c0e071dfda26362119acc35e82cc0aeb7daa3a007b18956604ddb3a316239027
  accessed_at: '2026-12-16T11:18:49.114881Z'
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261216T105837Z-grassland-microcosm-rewetting/review.yaml
  locator: 20261216T105837Z-grassland-microcosm-rewetting
  support: supports
  summary: The pre-application study review documents the original study, its compartment
    and evidentiary limits.
  snapshot_sha256: 7b655ea5daca89670bfec4cc8bf6abd448ebf8f2101db5a8f652a8731e70908b
  accessed_at: '2026-12-16T11:18:49.114881Z'
assessments:
- assessment_id: A1
  area: representation
  topic: Study outcomes and their measurement compartments
  outcome: concern
  target_ids:
  - habitatmech:GOLD.b1d707114a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Fraser and colleagues observed the highest carbon dioxide release rate
    at the first six-minute reading. The authors report a mean 41% of the 96-hour
    total released in the first 24 hours. This latter measurement is a dimensionless
    fraction of the cumulative soil gas release. Figure 2 labels its plotted period
    as 94 hours; the denominator for the reported percentage is specified in the Results.
findings:
- finding_id: F1
  issue_key: b1d707114a-soil-graph-measurement-types
  category: representation
  severity: minor
  certainty: confirmed
  status: open
  title: Fraser grassland soil rewetting environmental outcomes are marked as cellular
    states
  description: Fraser and colleagues observed the highest carbon dioxide release rate
    at the first six-minute reading. The authors report a mean 41% of the 96-hour
    total released in the first 24 hours. This latter measurement is a dimensionless
    fraction of the cumulative soil gas release. Figure 2 labels its plotted period
    as 94 hours; the denominator for the reported percentage is specified in the Results.
    Reclassify fraser_microcosm_early and fraser_microcosm_day from STATE to ENVIRONMENTAL_PARAMETER.
    Relabel fraser_microcosm_day as “Fraction of 96-hour cumulative carbon dioxide
    release occurring in the first 24 hours”.
  target_ids:
  - habitatmech:GOLD.b1d707114a
  field_paths:
  - causal_graphs.nodes.node_type
  - causal_graphs.nodes.label
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: ACT1
  description: Reclassify fraser_microcosm_early and fraser_microcosm_day from STATE
    to ENVIRONMENTAL_PARAMETER. Relabel fraser_microcosm_day as “Fraction of 96-hour
    cumulative carbon dioxide release occurring in the first 24 hours”.
  target_ids:
  - habitatmech:GOLD.b1d707114a
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Match each stable node identifier and its scientific meaning to the reviewed change.
  - Reproduce the generated record with the native forced canary, append one revision
    event and history record, and verify that reverting just the reviewed edits and
    event restores the original record.
checks:
- check_id: C1
  name: Scientific input and applied record agreement
  command: git cat-file and native record_review.assert_current_source
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The original study record, overlay, prior review and source history match
    the applied 50f17fe9cb5c07c007d9eb78c378c11c496a3b34 tree. The native capture
    verifies each reviewed input against the named original study commit.
- check_id: C2
  name: Observed native finding lineage
  command: Private audit of canonical review bundles with git cat-file
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: Inspected 2796 original-source and 3497 applied review bundles, including
    successor occurrences for this owner. The representation finding is new.
- check_id: C3
  name: Native candidate projection and validation
  command: seed.build_corpus, just validate-causal-all and just validate-strict
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native projection preserves every other field, history entry, edge
    and source attribution in this record. The exact candidate overlay and projected
    record passed native checks.
limitations:
- This finding concerns the two measured endpoints in the selected study. Its evidence,
  experimental design, prior qualification and other graphs keep their existing scope.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T105837Z-grassland-microcosm-rewetting
  relationship: Earlier scientific assessment of this study and its evidence.
```
