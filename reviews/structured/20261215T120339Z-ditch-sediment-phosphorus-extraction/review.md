# Extractable phosphorus in agricultural drainage-ditch bed sediment

- Review: 20261215T120339Z-ditch-sediment-phosphorus-extraction
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:58:28Z
- Finished UTC: 2026-12-15T12:03:39.035182Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Acid ammonium oxalate extraction gave higher mean phosphorus yields than the water-extractable fraction at eight inland agricultural drainage-ditch sites. The experiment supports a comparison limited to the sediment analyses.

## Scope And Provenance

One qualified sediment record and the operational extraction comparison in field-collected channel bed material.

Selection: Graphless freshwater drainage-ditch sediment with an original material-matched environmental geochemistry study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c6f845a8b8 | data/habitats/aquatic/sediment__a36658ce.yaml | generated | Sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline closed-schema validation | passed | True | habitatmech:GOLD.c6f845a8b8 | The source record validates. |
| Baseline strict validation | passed | True | habitatmech:GOLD.c6f845a8b8 | The source record passes strict checks. |
| Authored candidate validation | passed | True | habitatmech:GOLD.c6f845a8b8 | The scoped analytical graph validates. |
| Native projection and strict validation | passed | True | habitatmech:GOLD.c6f845a8b8 | Of 3218 concepts, only the target changes. Its graph-free content equals the baseline record. |

## Scientific And Domain Assessments

### Collected channel-bed material

identity: supported. Targets: habitatmech:GOLD.c6f845a8b8.

The experimental material fits the narrow sediment source. The row for the water-collecting ditch is a separate target.

### Direct comparison of operationally defined phosphorus fractions

evidence: supported. Targets: habitatmech:GOLD.c6f845a8b8.

Every site mean shows a larger phosphorus yield for the acid oxalate method. Each measurement depends on its own extraction and analytical procedure.

### Source-supported case for the graphless sediment record

graph: concern. Targets: habitatmech:GOLD.c6f845a8b8.

The current owner can represent a measured sediment geochemistry result through site-specific examples and a scoped laboratory comparison.

## Findings

### F1: Directly measured sediment phosphorus fractions are available

minor / open / confirmed; issue key: drainage-ditch-sediment-extractable-phosphorus.

The source-qualified record lacks a graph. Kröger and Moore measured the phosphorus yields of two laboratory procedures on sediment from agricultural drainage ditches at eight locations.

## Recommended Actions And Acceptance Checks

### A1

Add the scoped comparison of phosphorus extraction yields in drainage-ditch sediment.

- Check site labels and units against the original Table 1 and methods.
- Validate the graph, regenerate a forced canary and retain every pre-existing record field and history event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/sediment__a36658ce.yaml; Entire aquatic sediment record and attestation | supports | The GOLD source path qualifies this sediment by freshwater drainage-ditch origin. It contributes eight ORGANISM assertions. The record contains no mechanism graph. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Exact five-level sediment row and four-level drainage ditch row | supports | Node 7924 supplies the sediment occurrence count. Nodes 7922 and 7923 represent the containing drainage ditch separately. |
| E3 | reviews/structured/20261012T125037Z-sediment__a36658ce/review.yaml; F1 and F2 | context_only | The prior review recorded open findings for the NARROW mapping endpoint and the ditch context parent. The current graph assessment is independent of both findings. |
| E4 | https://doi.org/10.1016/j.ecoleng.2011.06.042; Kröger and Moore (2011), section 2.1 and Figure 1 | supports | Eight inland row-crop locations supplied bed sediment from three drainage ditches apiece. The authors describe upper 15 cm channel-bed sampling across four quarterly visits in 2008. They report 261 sediment samples in total. |
| E5 | https://doi.org/10.1016/j.ecoleng.2011.06.042; Sections 2.1 and 2.2, sediment preparation and phosphorus analyses | supports | The authors applied acid ammonium oxalate extraction to dry sieved sediment and measured phosphorus by ICP-MS. They also measured the water-extractable phosphorus control of the sorption assay as dissolved inorganic phosphorus by molybdenum-blue colorimetry. The two procedures operationally define the measured fractions. |
| E6 | https://doi.org/10.1016/j.ecoleng.2011.06.042; Section 3 and Table 1, site rows and caption, p. 1907 | supports | The eight site means for acid oxalate-extractable phosphorus all exceed the corresponding water-extractable means. Jonesboro values are 0.10 ± 0.02 versus 0.004 ± 0.003 mg P/g. Portageville values are 0.61 ± 0.09 versus 0.033 ± 0.010 mg P/g. These are means and standard deviations across quarterly periods. |

## Limits And Additional Notes

- The result concerns analytical recovery from dried sediment. Different extractants and detectors preclude attribution to a single reagent effect. The data do not establish field retention, runoff export, biological uptake, a phosphorus mineral or binding to a particular metal.
- Site means and standard deviations do not establish that every individual sediment sample shared the ordering. The study did not report a paired significance test for this comparison.
- The original USDA-hosted author copy carries an all-rights-reserved notice and remains local. The measurements in the paper are independent of the GOLD organism assertions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T120339Z-ditch-sediment-phosphorus-extraction
kind: record
repository: CultureBotAI/HabitatMech
title: Extractable phosphorus in agricultural drainage-ditch bed sediment
started_at: '2026-12-15T11:58:28Z'
finished_at: '2026-12-15T12:03:39.035182Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator examined the source record and prior findings, read
    the original methods and results, verified the table from the publisher-formatted
    personal copy and prepared the candidate.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: data/habitats/aquatic/drainage_ditch.yaml
    sha256: 4cd9104f15f7225f123c47ab7eae51828ec541abf8499f02136b81003e417ff1
    role: context
  - path: data/habitats/aquatic/sediment__a36658ce.yaml
    sha256: c25d0cafc464027c37e9e3aecfdcd4a5ded287d44bfe4e56e2da2f4df2fe3071
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261012T125037Z-sediment__a36658ce/review.yaml
    sha256: d6249959b97223d7ef6f7c6c9167865d75ce0ee1a6a35803f187e3869cdcb747
    role: context
targets:
- target_id: habitatmech:GOLD.c6f845a8b8
  path: data/habitats/aquatic/sediment__a36658ce.yaml
  kind: generated
  label: Sediment
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a36658ce.yaml
    role: Native graph for the source-qualified sediment
summary: Acid ammonium oxalate extraction gave higher mean phosphorus yields than
  the water-extractable fraction at eight inland agricultural drainage-ditch sites.
  The experiment supports a comparison limited to the sediment analyses.
scope:
  description: One qualified sediment record and the operational extraction comparison
    in field-collected channel bed material.
  selection: Graphless freshwater drainage-ditch sediment with an original material-matched
    environmental geochemistry study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c6f845a8b8
checks:
- check_id: C1
  name: Baseline closed-schema validation
  command: just validate data/habitats/aquatic/sediment__a36658ce.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  summary: The source record validates.
- check_id: C2
  name: Baseline strict validation
  command: just validate-strict data/habitats/aquatic/sediment__a36658ce.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  summary: The source record passes strict checks.
- check_id: C3
  name: Authored candidate validation
  command: just validate-causal .temp/ditch-work/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  summary: The scoped analytical graph validates.
- check_id: C4
  name: Native projection and strict validation
  command: just validate-strict .temp/ditch-work/sediment__a36658ce.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  summary: Of 3218 concepts, only the target changes. Its graph-free content equals
    the baseline record.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/sediment__a36658ce.yaml
  locator: Entire aquatic sediment record and attestation
  summary: The GOLD source path qualifies this sediment by freshwater drainage-ditch
    origin. It contributes eight ORGANISM assertions. The record contains no mechanism
    graph.
  support: supports
  accessed_at: '2026-12-15T12:03:39.022032Z'
  snapshot_sha256: c25d0cafc464027c37e9e3aecfdcd4a5ded287d44bfe4e56e2da2f4df2fe3071
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Exact five-level sediment row and four-level drainage ditch row
  summary: Node 7924 supplies the sediment occurrence count. Nodes 7922 and 7923 represent
    the containing drainage ditch separately.
  support: supports
  accessed_at: '2026-12-15T12:03:39.022032Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261012T125037Z-sediment__a36658ce/review.yaml
  locator: F1 and F2
  summary: The prior review recorded open findings for the NARROW mapping endpoint
    and the ditch context parent. The current graph assessment is independent of both
    findings.
  support: context_only
  accessed_at: '2026-12-15T12:03:39.022032Z'
  snapshot_sha256: d6249959b97223d7ef6f7c6c9167865d75ce0ee1a6a35803f187e3869cdcb747
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.ecoleng.2011.06.042
  locator: Kröger and Moore (2011), section 2.1 and Figure 1
  summary: Eight inland row-crop locations supplied bed sediment from three drainage
    ditches apiece. The authors describe upper 15 cm channel-bed sampling across four
    quarterly visits in 2008. They report 261 sediment samples in total.
  support: supports
  accessed_at: '2026-12-15T12:03:39.022032Z'
  snapshot_sha256: 898e823515cdb87d7c7a60c698b3ef0536130132b00d23f90270b32f797326bb
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.ecoleng.2011.06.042
  locator: Sections 2.1 and 2.2, sediment preparation and phosphorus analyses
  summary: The authors applied acid ammonium oxalate extraction to dry sieved sediment
    and measured phosphorus by ICP-MS. They also measured the water-extractable phosphorus
    control of the sorption assay as dissolved inorganic phosphorus by molybdenum-blue
    colorimetry. The two procedures operationally define the measured fractions.
  support: supports
  accessed_at: '2026-12-15T12:03:39.022032Z'
  snapshot_sha256: 898e823515cdb87d7c7a60c698b3ef0536130132b00d23f90270b32f797326bb
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.ecoleng.2011.06.042
  locator: Section 3 and Table 1, site rows and caption, p. 1907
  summary: The eight site means for acid oxalate-extractable phosphorus all exceed
    the corresponding water-extractable means. Jonesboro values are 0.10 ± 0.02 versus
    0.004 ± 0.003 mg P/g. Portageville values are 0.61 ± 0.09 versus 0.033 ± 0.010
    mg P/g. These are means and standard deviations across quarterly periods.
  support: supports
  accessed_at: '2026-12-15T12:03:39.022032Z'
  snapshot_sha256: 898e823515cdb87d7c7a60c698b3ef0536130132b00d23f90270b32f797326bb
assessments:
- assessment_id: A1
  area: identity
  topic: Collected channel-bed material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The experimental material fits the narrow sediment source. The row for
    the water-collecting ditch is a separate target.
- assessment_id: A2
  area: evidence
  topic: Direct comparison of operationally defined phosphorus fractions
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  evidence_ids:
  - E4
  - E5
  - E6
  summary: Every site mean shows a larger phosphorus yield for the acid oxalate method.
    Each measurement depends on its own extraction and analytical procedure.
- assessment_id: A3
  area: graph
  topic: Source-supported case for the graphless sediment record
  outcome: concern
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  summary: The current owner can represent a measured sediment geochemistry result
    through site-specific examples and a scoped laboratory comparison.
findings:
- finding_id: F1
  issue_key: drainage-ditch-sediment-extractable-phosphorus
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Directly measured sediment phosphorus fractions are available
  description: The source-qualified record lacks a graph. Kröger and Moore measured
    the phosphorus yields of two laboratory procedures on sediment from agricultural
    drainage ditches at eight locations.
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a36658ce.yaml
    role: Native graph for the source-qualified sediment
actions:
- action_id: A1
  description: Add the scoped comparison of phosphorus extraction yields in drainage-ditch
    sediment.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a36658ce.yaml
    role: Native graph for the source-qualified sediment
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check site labels and units against the original Table 1 and methods.
  - Validate the graph, regenerate a forced canary and retain every pre-existing record
    field and history event.
limitations:
- The result concerns analytical recovery from dried sediment. Different extractants
  and detectors preclude attribution to a single reagent effect. The data do not establish
  field retention, runoff export, biological uptake, a phosphorus mineral or binding
  to a particular metal.
- Site means and standard deviations do not establish that every individual sediment
  sample shared the ordering. The study did not report a paired significance test
  for this comparison.
- The original USDA-hosted author copy carries an all-rights-reserved notice and remains
  local. The measurements in the paper are independent of the GOLD organism assertions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T125037Z-sediment__a36658ce
  relationship: Existing findings F1 (mapping endpoint) and F2 (ditch context parent)
    remain open and outside the graph action.
```
