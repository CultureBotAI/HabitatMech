# Butler ryegrass pulse–chase measurement node types

- Review: 20261216T112508Z-ryegrass-rhizosphere-measurement-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T11:23:34.905384Z
- Finished UTC: 2026-12-16T11:25:08.794697Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Butler and colleagues measured carbon-13 enrichment of two phospholipid fatty acids extracted from root-adhering soil. The day-one enrichment and its decline by day eight are isotope-ratio measurements in a soil fraction; the assay does not resolve the physiological state of any individual cell. Reclassify ryegrass_rhizolipid_lipids and ryegrass_rhizolipid_change from STATE to ENVIRONMENTAL_PARAMETER.

## Scope And Provenance

Review the two outcome node types in ryegrass_rhizosphere_plant_carbon_into_soil_phospholipids. Check that the study endpoints refer to bulk soil or a measured soil compartment.

Selection: The two STATE nodes in this study at the applied revision 50f17fe9cb5c07c007d9eb78c378c11c496a3b34.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cdb531ab7475b738c01f01b2836d0dd0313d9eef.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.067f7f5e2a | data/habitats/host_associated/soil__1a78b418.yaml | generated | rhizosphere soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Scientific input and applied record agreement | passed | True | habitatmech:GOLD.067f7f5e2a | The original study record, overlay, prior review and source history match the applied 50f17fe9cb5c07c007d9eb78c378c11c496a3b34 tree. The native capture verifies each reviewed input against the named original study commit. |
| Observed native finding lineage | passed | True | habitatmech:GOLD.067f7f5e2a | Inspected 2796 original-source and 3497 applied review bundles, including successor occurrences for this owner. The representation finding is new. |
| Native candidate projection and validation | passed | True | habitatmech:GOLD.067f7f5e2a | The native projection preserves every other field, history entry, edge and source attribution in this record. The exact candidate overlay and projected record passed native checks. |

## Scientific And Domain Assessments

### Study outcomes and their measurement compartments

representation: concern. Targets: habitatmech:GOLD.067f7f5e2a.

Butler and colleagues measured carbon-13 enrichment of two phospholipid fatty acids extracted from root-adhering soil. The day-one enrichment and its decline by day eight are isotope-ratio measurements in a soil fraction; the assay does not resolve the physiological state of any individual cell.

## Findings

### F1: Butler ryegrass pulse–chase environmental outcomes are marked as cellular states

minor / open / confirmed; issue key: 067f7f5e2a-soil-graph-measurement-types.

Butler and colleagues measured carbon-13 enrichment of two phospholipid fatty acids extracted from root-adhering soil. The day-one enrichment and its decline by day eight are isotope-ratio measurements in a soil fraction; the assay does not resolve the physiological state of any individual cell. Reclassify ryegrass_rhizolipid_lipids and ryegrass_rhizolipid_change from STATE to ENVIRONMENTAL_PARAMETER.

## Recommended Actions And Acceptance Checks

### ACT1

Reclassify ryegrass_rhizolipid_lipids and ryegrass_rhizolipid_change from STATE to ENVIRONMENTAL_PARAMETER.

- Match each stable node identifier and its scientific meaning to the reviewed change.
- Reproduce the generated record with the native forced canary, append one revision event and history record, and verify that reverting just the reviewed edits and event restores the original record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum | supports | STATE is a cellular bioenergetic or molecular state. ENVIRONMENTAL_PARAMETER describes a physicochemical axis of a habitat. |
| E2 | curation/causal_graphs/soil__1a78b418.yaml; ryegrass_rhizosphere_plant_carbon_into_soil_phospholipids nodes ryegrass_rhizolipid_lipids and ryegrass_rhizolipid_change | supports | Both outcome nodes carry STATE in the examined overlay. |
| E3 | https://doi.org/10.1128/AEM.69.11.6793-6800.2003; Materials and Methods, soil separation and isotope labeling; Results, Figure 2a–b and its statistical annotations. | supports | Butler and colleagues measured carbon-13 enrichment of two phospholipid fatty acids extracted from root-adhering soil. The day-one enrichment and its decline by day eight are isotope-ratio measurements in a soil fraction; the assay does not resolve the physiological state of any individual cell. |
| E4 | reviews/structured/20261216T101824Z-ryegrass-rhizosphere-carbon-flow/review.yaml; 20261216T101824Z-ryegrass-rhizosphere-carbon-flow | supports | The pre-application study review documents the original study, its compartment and evidentiary limits. |

## Limits And Additional Notes

- This finding concerns the two measured endpoints in the selected study. Its evidence, experimental design, prior qualification and other graphs keep their existing scope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T112508Z-ryegrass-rhizosphere-measurement-types
kind: record
repository: CultureBotAI/HabitatMech
title: Butler ryegrass pulse–chase measurement node types
started_at: '2026-12-16T11:23:34.905384Z'
finished_at: '2026-12-16T11:25:08.794697Z'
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
summary: Butler and colleagues measured carbon-13 enrichment of two phospholipid fatty
  acids extracted from root-adhering soil. The day-one enrichment and its decline
  by day eight are isotope-ratio measurements in a soil fraction; the assay does not
  resolve the physiological state of any individual cell. Reclassify ryegrass_rhizolipid_lipids
  and ryegrass_rhizolipid_change from STATE to ENVIRONMENTAL_PARAMETER.
source:
  git_revision: cdb531ab7475b738c01f01b2836d0dd0313d9eef
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil__1a78b418.yaml
    sha256: 87312f2ca5a18617e2aa840fc08e460ce5db996e12f078ef0385cdaf20b52a65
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
  - path: data/habitats/host_associated/soil__1a78b418.yaml
    sha256: e25e99e7a056692aa198e5df56150c2681d52369042c2610c486ac281a8c42dd
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T101824Z-ryegrass-rhizosphere-carbon-flow/review.yaml
    sha256: d2fc8a83df0768896f202134826a0a2b40521f394be4c05bd61815bce343b6a0
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.067f7f5e2a
  label: rhizosphere soil
  path: data/habitats/host_associated/soil__1a78b418.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Authoritative causal graph overlay
scope:
  description: Review the two outcome node types in ryegrass_rhizosphere_plant_carbon_into_soil_phospholipids.
    Check that the study endpoints refer to bulk soil or a measured soil compartment.
  selection: The two STATE nodes in this study at the applied revision 50f17fe9cb5c07c007d9eb78c378c11c496a3b34.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.067f7f5e2a
evidence:
- evidence_id: E1
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum
  support: supports
  summary: STATE is a cellular bioenergetic or molecular state. ENVIRONMENTAL_PARAMETER
    describes a physicochemical axis of a habitat.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
  accessed_at: '2026-12-16T11:25:08.794697Z'
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/soil__1a78b418.yaml
  locator: ryegrass_rhizosphere_plant_carbon_into_soil_phospholipids nodes ryegrass_rhizolipid_lipids
    and ryegrass_rhizolipid_change
  support: supports
  summary: Both outcome nodes carry STATE in the examined overlay.
  snapshot_sha256: 87312f2ca5a18617e2aa840fc08e460ce5db996e12f078ef0385cdaf20b52a65
  accessed_at: '2026-12-16T11:25:08.794697Z'
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.11.6793-6800.2003
  locator: Materials and Methods, soil separation and isotope labeling; Results, Figure
    2a–b and its statistical annotations.
  support: supports
  summary: Butler and colleagues measured carbon-13 enrichment of two phospholipid
    fatty acids extracted from root-adhering soil. The day-one enrichment and its
    decline by day eight are isotope-ratio measurements in a soil fraction; the assay
    does not resolve the physiological state of any individual cell.
  snapshot_sha256: 1b5ea7d89871f8869c7b0c41def136d68b3d0a22a30c5139a33a94060dfbcf1f
  accessed_at: '2026-12-16T11:25:08.794697Z'
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261216T101824Z-ryegrass-rhizosphere-carbon-flow/review.yaml
  locator: 20261216T101824Z-ryegrass-rhizosphere-carbon-flow
  support: supports
  summary: The pre-application study review documents the original study, its compartment
    and evidentiary limits.
  snapshot_sha256: d2fc8a83df0768896f202134826a0a2b40521f394be4c05bd61815bce343b6a0
  accessed_at: '2026-12-16T11:25:08.794697Z'
assessments:
- assessment_id: A1
  area: representation
  topic: Study outcomes and their measurement compartments
  outcome: concern
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Butler and colleagues measured carbon-13 enrichment of two phospholipid
    fatty acids extracted from root-adhering soil. The day-one enrichment and its
    decline by day eight are isotope-ratio measurements in a soil fraction; the assay
    does not resolve the physiological state of any individual cell.
findings:
- finding_id: F1
  issue_key: 067f7f5e2a-soil-graph-measurement-types
  category: representation
  severity: minor
  certainty: confirmed
  status: open
  title: Butler ryegrass pulse–chase environmental outcomes are marked as cellular
    states
  description: Butler and colleagues measured carbon-13 enrichment of two phospholipid
    fatty acids extracted from root-adhering soil. The day-one enrichment and its
    decline by day eight are isotope-ratio measurements in a soil fraction; the assay
    does not resolve the physiological state of any individual cell. Reclassify ryegrass_rhizolipid_lipids
    and ryegrass_rhizolipid_change from STATE to ENVIRONMENTAL_PARAMETER.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  field_paths:
  - causal_graphs.nodes.node_type
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: ACT1
  description: Reclassify ryegrass_rhizolipid_lipids and ryegrass_rhizolipid_change
    from STATE to ENVIRONMENTAL_PARAMETER.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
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
  - habitatmech:GOLD.067f7f5e2a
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
  - habitatmech:GOLD.067f7f5e2a
  summary: Inspected 2796 original-source and 3497 applied review bundles, including
    successor occurrences for this owner. The representation finding is new.
- check_id: C3
  name: Native candidate projection and validation
  command: seed.build_corpus, just validate-causal-all and just validate-strict
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: The native projection preserves every other field, history entry, edge
    and source attribution in this record. The exact candidate overlay and projected
    record passed native checks.
limitations:
- This finding concerns the two measured endpoints in the selected study. Its evidence,
  experimental design, prior qualification and other graphs keep their existing scope.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T101824Z-ryegrass-rhizosphere-carbon-flow
  relationship: Earlier scientific assessment of this study and its evidence.
```
