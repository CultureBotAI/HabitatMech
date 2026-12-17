# Drentsche Aa meadow soil measurement node types

- Review: 20261216T111830Z-drentsche-meadow-measurement-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T11:17:08.926069Z
- Finished UTC: 2026-12-16T11:18:30.156924Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Schrama and colleagues estimated the soil air-filled pore fraction by standardized compression and measured redox potential at 5 and 10 cm. The smaller estimated pore fraction under machine mowing and the lower redox potential in the organic field describe soil physical and chemical conditions. Reclassify drentsche_aa_meadow_pores and drentsche_aa_meadow_redox from STATE to ENVIRONMENTAL_PARAMETER.

## Scope And Provenance

Review the two outcome node types in drentsche_aa_meadow_soil_mowing_regime_pore_air_and_redox. Check that the study endpoints refer to bulk soil or a measured soil compartment.

Selection: The two STATE nodes in this study at the applied revision 50f17fe9cb5c07c007d9eb78c378c11c496a3b34.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2fa979ff07ec96f3bbd99b3b37925f0559bb6fce.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c2022a596f | data/habitats/terrestrial/meadow__e0d5e5ec.yaml | generated | nature reserve meadow soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Scientific input and applied record agreement | passed | True | habitatmech:GOLD.c2022a596f | The original study record, overlay, prior review and source history match the applied 50f17fe9cb5c07c007d9eb78c378c11c496a3b34 tree. The native capture verifies each reviewed input against the named original study commit. |
| Observed native finding lineage | passed | True | habitatmech:GOLD.c2022a596f | Inspected 2796 original-source and 3497 applied review bundles, including successor occurrences for this owner. The representation finding is new. |
| Native candidate projection and validation | passed | True | habitatmech:GOLD.c2022a596f | The native projection preserves every other field, history entry, edge and source attribution in this record. The exact candidate overlay and projected record passed native checks. |

## Scientific And Domain Assessments

### Study outcomes and their measurement compartments

representation: concern. Targets: habitatmech:GOLD.c2022a596f.

Schrama and colleagues estimated the soil air-filled pore fraction by standardized compression and measured redox potential at 5 and 10 cm. The smaller estimated pore fraction under machine mowing and the lower redox potential in the organic field describe soil physical and chemical conditions.

## Findings

### F1: Drentsche Aa meadow soil environmental outcomes are marked as cellular states

minor / open / confirmed; issue key: c2022a596f-soil-graph-measurement-types.

Schrama and colleagues estimated the soil air-filled pore fraction by standardized compression and measured redox potential at 5 and 10 cm. The smaller estimated pore fraction under machine mowing and the lower redox potential in the organic field describe soil physical and chemical conditions. Reclassify drentsche_aa_meadow_pores and drentsche_aa_meadow_redox from STATE to ENVIRONMENTAL_PARAMETER.

## Recommended Actions And Acceptance Checks

### ACT1

Reclassify drentsche_aa_meadow_pores and drentsche_aa_meadow_redox from STATE to ENVIRONMENTAL_PARAMETER.

- Match each stable node identifier and its scientific meaning to the reviewed change.
- Reproduce the generated record with the native forced canary, append one revision event and history record, and verify that reverting just the reviewed edits and event restores the original record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum | supports | STATE is a cellular bioenergetic or molecular state. ENVIRONMENTAL_PARAMETER describes a physicochemical axis of a habitat. |
| E2 | curation/causal_graphs/meadow__e0d5e5ec.yaml; drentsche_aa_meadow_soil_mowing_regime_pore_air_and_redox nodes drentsche_aa_meadow_pores and drentsche_aa_meadow_redox | supports | Both outcome nodes carry STATE in the examined overlay. |
| E3 | https://doi.org/10.1007/s11104-012-1435-9; Study site and treatments, methods on soil physical properties and redox, Table 1 on page 407, and Results on soil properties. | supports | Schrama and colleagues estimated the soil air-filled pore fraction by standardized compression and measured redox potential at 5 and 10 cm. The smaller estimated pore fraction under machine mowing and the lower redox potential in the organic field describe soil physical and chemical conditions. |
| E4 | reviews/structured/20261216T104912Z-drentse-aa-meadow-soil-mowing/review.yaml; 20261216T104912Z-drentse-aa-meadow-soil-mowing | supports | The pre-application study review documents the original study, its compartment and evidentiary limits. |

## Limits And Additional Notes

- This finding concerns the two measured endpoints in the selected study. Its evidence, experimental design, prior qualification and other graphs keep their existing scope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T111830Z-drentsche-meadow-measurement-types
kind: record
repository: CultureBotAI/HabitatMech
title: Drentsche Aa meadow soil measurement node types
started_at: '2026-12-16T11:17:08.926069Z'
finished_at: '2026-12-16T11:18:30.156924Z'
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
summary: Schrama and colleagues estimated the soil air-filled pore fraction by standardized
  compression and measured redox potential at 5 and 10 cm. The smaller estimated pore
  fraction under machine mowing and the lower redox potential in the organic field
  describe soil physical and chemical conditions. Reclassify drentsche_aa_meadow_pores
  and drentsche_aa_meadow_redox from STATE to ENVIRONMENTAL_PARAMETER.
source:
  git_revision: 2fa979ff07ec96f3bbd99b3b37925f0559bb6fce
  state: git_commit
  inputs:
  - path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    sha256: 64414a22d8d82cbf361976f0a568c9df62418551b803f865cb93205b3bbf53af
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
  - path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
    sha256: e952ef6a1bed88ce76fad0b091c87ca0cfa22ea6c01dc3d7eb8c4f480050e73b
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T104912Z-drentse-aa-meadow-soil-mowing/review.yaml
    sha256: 7d6d35236988e12d2812d7967b02e6afa0e14b3a243a7a5ec15e80f1cf89f0dc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.c2022a596f
  label: nature reserve meadow soil
  path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Authoritative causal graph overlay
scope:
  description: Review the two outcome node types in drentsche_aa_meadow_soil_mowing_regime_pore_air_and_redox.
    Check that the study endpoints refer to bulk soil or a measured soil compartment.
  selection: The two STATE nodes in this study at the applied revision 50f17fe9cb5c07c007d9eb78c378c11c496a3b34.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c2022a596f
evidence:
- evidence_id: E1
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum
  support: supports
  summary: STATE is a cellular bioenergetic or molecular state. ENVIRONMENTAL_PARAMETER
    describes a physicochemical axis of a habitat.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
  accessed_at: '2026-12-16T11:18:30.156924Z'
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/meadow__e0d5e5ec.yaml
  locator: drentsche_aa_meadow_soil_mowing_regime_pore_air_and_redox nodes drentsche_aa_meadow_pores
    and drentsche_aa_meadow_redox
  support: supports
  summary: Both outcome nodes carry STATE in the examined overlay.
  snapshot_sha256: 64414a22d8d82cbf361976f0a568c9df62418551b803f865cb93205b3bbf53af
  accessed_at: '2026-12-16T11:18:30.156924Z'
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-012-1435-9
  locator: Study site and treatments, methods on soil physical properties and redox,
    Table 1 on page 407, and Results on soil properties.
  support: supports
  summary: Schrama and colleagues estimated the soil air-filled pore fraction by standardized
    compression and measured redox potential at 5 and 10 cm. The smaller estimated
    pore fraction under machine mowing and the lower redox potential in the organic
    field describe soil physical and chemical conditions.
  snapshot_sha256: 21897f597fc56ca79dd4dffe6299815a6f69ecdd04a04deb616784ce50d2b2ab
  accessed_at: '2026-12-16T11:18:30.156924Z'
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261216T104912Z-drentse-aa-meadow-soil-mowing/review.yaml
  locator: 20261216T104912Z-drentse-aa-meadow-soil-mowing
  support: supports
  summary: The pre-application study review documents the original study, its compartment
    and evidentiary limits.
  snapshot_sha256: 7d6d35236988e12d2812d7967b02e6afa0e14b3a243a7a5ec15e80f1cf89f0dc
  accessed_at: '2026-12-16T11:18:30.156924Z'
assessments:
- assessment_id: A1
  area: representation
  topic: Study outcomes and their measurement compartments
  outcome: concern
  target_ids:
  - habitatmech:GOLD.c2022a596f
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Schrama and colleagues estimated the soil air-filled pore fraction by standardized
    compression and measured redox potential at 5 and 10 cm. The smaller estimated
    pore fraction under machine mowing and the lower redox potential in the organic
    field describe soil physical and chemical conditions.
findings:
- finding_id: F1
  issue_key: c2022a596f-soil-graph-measurement-types
  category: representation
  severity: minor
  certainty: confirmed
  status: open
  title: Drentsche Aa meadow soil environmental outcomes are marked as cellular states
  description: Schrama and colleagues estimated the soil air-filled pore fraction
    by standardized compression and measured redox potential at 5 and 10 cm. The smaller
    estimated pore fraction under machine mowing and the lower redox potential in
    the organic field describe soil physical and chemical conditions. Reclassify drentsche_aa_meadow_pores
    and drentsche_aa_meadow_redox from STATE to ENVIRONMENTAL_PARAMETER.
  target_ids:
  - habitatmech:GOLD.c2022a596f
  field_paths:
  - causal_graphs.nodes.node_type
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: ACT1
  description: Reclassify drentsche_aa_meadow_pores and drentsche_aa_meadow_redox
    from STATE to ENVIRONMENTAL_PARAMETER.
  target_ids:
  - habitatmech:GOLD.c2022a596f
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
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
  - habitatmech:GOLD.c2022a596f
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
  - habitatmech:GOLD.c2022a596f
  summary: Inspected 2796 original-source and 3497 applied review bundles, including
    successor occurrences for this owner. The representation finding is new.
- check_id: C3
  name: Native candidate projection and validation
  command: seed.build_corpus, just validate-causal-all and just validate-strict
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: The native projection preserves every other field, history entry, edge
    and source attribution in this record. The exact candidate overlay and projected
    record passed native checks.
limitations:
- This finding concerns the two measured endpoints in the selected study. Its evidence,
  experimental design, prior qualification and other graphs keep their existing scope.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T104912Z-drentse-aa-meadow-soil-mowing
  relationship: Earlier scientific assessment of this study and its evidence.
```
