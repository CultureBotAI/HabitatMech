# Kleve growth-chamber grassland soil measurement node types

- Review: 20261216T111839Z-kleve-grassland-measurement-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T11:17:08.926069Z
- Finished UTC: 2026-12-16T11:18:39.272488Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Knoblauch and colleagues measured extractable nitrogen concentrations in soil and cumulative nitrous oxide emission from planted pots over 100 days. Soil concentration and cumulative gas emission quantify environmental properties; the gas measurements do not partition transformations within individual cells. Reclassify kleve_chamber_soil_pools and kleve_chamber_soil_flux from STATE to ENVIRONMENTAL_PARAMETER.

## Scope And Provenance

Review the two outcome node types in kleve_growth_chamber_grassland_soil_nitrogen_addition. Check that the study endpoints refer to bulk soil or a measured soil compartment.

Selection: The two STATE nodes in this study at the applied revision 50f17fe9cb5c07c007d9eb78c378c11c496a3b34.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e75fa7634800af5a913e5444ad3a0503b2eb6b61.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e9844fc187 | data/habitats/engineered/soil__5aefc937.yaml | generated | plant growth chamber soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Scientific input and applied record agreement | passed | True | habitatmech:GOLD.e9844fc187 | The original study record, overlay, prior review and source history match the applied 50f17fe9cb5c07c007d9eb78c378c11c496a3b34 tree. The native capture verifies each reviewed input against the named original study commit. |
| Observed native finding lineage | passed | True | habitatmech:GOLD.e9844fc187 | Inspected 2796 original-source and 3497 applied review bundles, including successor occurrences for this owner. The representation finding is new. |
| Native candidate projection and validation | passed | True | habitatmech:GOLD.e9844fc187 | The native projection preserves every other field, history entry, edge and source attribution in this record. The exact candidate overlay and projected record passed native checks. |

## Scientific And Domain Assessments

### Study outcomes and their measurement compartments

representation: concern. Targets: habitatmech:GOLD.e9844fc187.

Knoblauch and colleagues measured extractable nitrogen concentrations in soil and cumulative nitrous oxide emission from planted pots over 100 days. Soil concentration and cumulative gas emission quantify environmental properties; the gas measurements do not partition transformations within individual cells.

## Findings

### F1: Kleve growth-chamber grassland soil environmental outcomes are marked as cellular states

minor / open / confirmed; issue key: e9844fc187-soil-graph-measurement-types.

Knoblauch and colleagues measured extractable nitrogen concentrations in soil and cumulative nitrous oxide emission from planted pots over 100 days. Soil concentration and cumulative gas emission quantify environmental properties; the gas measurements do not partition transformations within individual cells. Reclassify kleve_chamber_soil_pools and kleve_chamber_soil_flux from STATE to ENVIRONMENTAL_PARAMETER.

## Recommended Actions And Acceptance Checks

### ACT1

Reclassify kleve_chamber_soil_pools and kleve_chamber_soil_flux from STATE to ENVIRONMENTAL_PARAMETER.

- Match each stable node identifier and its scientific meaning to the reviewed change.
- Reproduce the generated record with the native forced canary, append one revision event and history record, and verify that reverting just the reviewed edits and event restores the original record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum | supports | STATE is a cellular bioenergetic or molecular state. ENVIRONMENTAL_PARAMETER describes a physicochemical axis of a habitat. |
| E2 | curation/causal_graphs/soil__5aefc937.yaml; kleve_growth_chamber_grassland_soil_nitrogen_addition nodes kleve_chamber_soil_pools and kleve_chamber_soil_flux | supports | Both outcome nodes carry STATE in the examined overlay. |
| E3 | https://doi.org/10.3390/s17071483; Sections 2.1, 2.3–2.4 and 3.3, Figure 4A and Table 2, especially the table column headings and group letters. | supports | Knoblauch and colleagues measured extractable nitrogen concentrations in soil and cumulative nitrous oxide emission from planted pots over 100 days. Soil concentration and cumulative gas emission quantify environmental properties; the gas measurements do not partition transformations within individual cells. |
| E4 | reviews/structured/20261216T104625Z-growth-chamber-grassland-soil-nitrogen/review.yaml; 20261216T104625Z-growth-chamber-grassland-soil-nitrogen | supports | The pre-application study review documents the original study, its compartment and evidentiary limits. |

## Limits And Additional Notes

- This finding concerns the two measured endpoints in the selected study. Its evidence, experimental design, prior qualification and other graphs keep their existing scope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T111839Z-kleve-grassland-measurement-types
kind: record
repository: CultureBotAI/HabitatMech
title: Kleve growth-chamber grassland soil measurement node types
started_at: '2026-12-16T11:17:08.926069Z'
finished_at: '2026-12-16T11:18:39.272488Z'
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
summary: Knoblauch and colleagues measured extractable nitrogen concentrations in
  soil and cumulative nitrous oxide emission from planted pots over 100 days. Soil
  concentration and cumulative gas emission quantify environmental properties; the
  gas measurements do not partition transformations within individual cells. Reclassify
  kleve_chamber_soil_pools and kleve_chamber_soil_flux from STATE to ENVIRONMENTAL_PARAMETER.
source:
  git_revision: e75fa7634800af5a913e5444ad3a0503b2eb6b61
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil__5aefc937.yaml
    sha256: 8f8e49378c49b724284c9d441df42a3e1cc3dfb0307215ced793246a99a52abc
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
  - path: data/habitats/engineered/soil__5aefc937.yaml
    sha256: 4f538542dbdbcecfcbcae35960570a2f0b75e6751a3745c863a952994cd1a4b3
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T104625Z-growth-chamber-grassland-soil-nitrogen/review.yaml
    sha256: c281371b7213cade2ee32dec69ba0e5d3c90ce0357267e152d99ad721ece321d
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.e9844fc187
  label: plant growth chamber soil
  path: data/habitats/engineered/soil__5aefc937.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
    role: Authoritative causal graph overlay
scope:
  description: Review the two outcome node types in kleve_growth_chamber_grassland_soil_nitrogen_addition.
    Check that the study endpoints refer to bulk soil or a measured soil compartment.
  selection: The two STATE nodes in this study at the applied revision 50f17fe9cb5c07c007d9eb78c378c11c496a3b34.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e9844fc187
evidence:
- evidence_id: E1
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum
  support: supports
  summary: STATE is a cellular bioenergetic or molecular state. ENVIRONMENTAL_PARAMETER
    describes a physicochemical axis of a habitat.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
  accessed_at: '2026-12-16T11:18:39.272488Z'
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/soil__5aefc937.yaml
  locator: kleve_growth_chamber_grassland_soil_nitrogen_addition nodes kleve_chamber_soil_pools
    and kleve_chamber_soil_flux
  support: supports
  summary: Both outcome nodes carry STATE in the examined overlay.
  snapshot_sha256: 8f8e49378c49b724284c9d441df42a3e1cc3dfb0307215ced793246a99a52abc
  accessed_at: '2026-12-16T11:18:39.272488Z'
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/s17071483
  locator: Sections 2.1, 2.3–2.4 and 3.3, Figure 4A and Table 2, especially the table
    column headings and group letters.
  support: supports
  summary: Knoblauch and colleagues measured extractable nitrogen concentrations in
    soil and cumulative nitrous oxide emission from planted pots over 100 days. Soil
    concentration and cumulative gas emission quantify environmental properties; the
    gas measurements do not partition transformations within individual cells.
  snapshot_sha256: 19afb5f34ae03bce745b2615fc058d13e77cdfc3837c730132a4167eaecbaa43
  accessed_at: '2026-12-16T11:18:39.272488Z'
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261216T104625Z-growth-chamber-grassland-soil-nitrogen/review.yaml
  locator: 20261216T104625Z-growth-chamber-grassland-soil-nitrogen
  support: supports
  summary: The pre-application study review documents the original study, its compartment
    and evidentiary limits.
  snapshot_sha256: c281371b7213cade2ee32dec69ba0e5d3c90ce0357267e152d99ad721ece321d
  accessed_at: '2026-12-16T11:18:39.272488Z'
assessments:
- assessment_id: A1
  area: representation
  topic: Study outcomes and their measurement compartments
  outcome: concern
  target_ids:
  - habitatmech:GOLD.e9844fc187
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Knoblauch and colleagues measured extractable nitrogen concentrations in
    soil and cumulative nitrous oxide emission from planted pots over 100 days. Soil
    concentration and cumulative gas emission quantify environmental properties; the
    gas measurements do not partition transformations within individual cells.
findings:
- finding_id: F1
  issue_key: e9844fc187-soil-graph-measurement-types
  category: representation
  severity: minor
  certainty: confirmed
  status: open
  title: Kleve growth-chamber grassland soil environmental outcomes are marked as
    cellular states
  description: Knoblauch and colleagues measured extractable nitrogen concentrations
    in soil and cumulative nitrous oxide emission from planted pots over 100 days.
    Soil concentration and cumulative gas emission quantify environmental properties;
    the gas measurements do not partition transformations within individual cells.
    Reclassify kleve_chamber_soil_pools and kleve_chamber_soil_flux from STATE to
    ENVIRONMENTAL_PARAMETER.
  target_ids:
  - habitatmech:GOLD.e9844fc187
  field_paths:
  - causal_graphs.nodes.node_type
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: ACT1
  description: Reclassify kleve_chamber_soil_pools and kleve_chamber_soil_flux from
    STATE to ENVIRONMENTAL_PARAMETER.
  target_ids:
  - habitatmech:GOLD.e9844fc187
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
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
  - habitatmech:GOLD.e9844fc187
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
  - habitatmech:GOLD.e9844fc187
  summary: Inspected 2796 original-source and 3497 applied review bundles, including
    successor occurrences for this owner. The representation finding is new.
- check_id: C3
  name: Native candidate projection and validation
  command: seed.build_corpus, just validate-causal-all and just validate-strict
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9844fc187
  summary: The native projection preserves every other field, history entry, edge
    and source attribution in this record. The exact candidate overlay and projected
    record passed native checks.
limitations:
- This finding concerns the two measured endpoints in the selected study. Its evidence,
  experimental design, prior qualification and other graphs keep their existing scope.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T104625Z-growth-chamber-grassland-soil-nitrogen
  relationship: Earlier scientific assessment of this study and its evidence.
```
