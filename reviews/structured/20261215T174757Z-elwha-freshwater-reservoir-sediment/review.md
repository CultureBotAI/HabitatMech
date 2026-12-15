# Sediment erosion during drawdown of the Elwha River reservoirs

- Review: 20261215T174757Z-elwha-freshwater-reservoir-sediment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T17:41:38Z
- Finished UTC: 2026-12-15T17:47:57.048604Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Field surveys estimated net loss of 23% of the sediment initially stored in Lake Aldwell and 37% in Lake Mills during the first two years of dam removal.

## Scope And Provenance

Previously impounded sediment at Lake Aldwell and Lake Mills during the first two years of removal on the Elwha River.

Selection: Graphless freshwater reservoir sediment source path and repeated field surveys of the named reservoir deposits.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d0138ba7be | data/habitats/aquatic/sediment__a4ddb224.yaml | generated | Sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Original record validation | passed | True | habitatmech:GOLD.d0138ba7be | The original record passed native closed-schema validation. |
| Original strict validation | passed | True | habitatmech:GOLD.d0138ba7be | The original record passed strict validation. |
| Proposed graph validation | passed | True | habitatmech:GOLD.d0138ba7be | The proposed overlay passed native schema validation. |
| Prospective regeneration and strict validation | passed | True | habitatmech:GOLD.d0138ba7be | Native projection compared 3,218 owners and changed only this record. Its projected record passed strict validation. |

## Scientific And Domain Assessments

### Reservoir sediment as the studied material

identity: supported. Targets: habitatmech:GOLD.d0138ba7be.

The material is sediment deposited in two freshwater impoundments of the Elwha River. Stored material is distinct from the reservoir water or downstream river bed.

### Survey-based net sediment loss

evidence: supported. Targets: habitatmech:GOLD.d0138ba7be.

The field estimates compare original sediment storage with storage during drawdown. Annual maps record both erosion and internal redeposition.

### Field perturbation and its limits

graph: supported. Targets: habitatmech:GOLD.d0138ba7be.

Phased reservoir lowering contributed to net sediment erosion. Both sites were treated, with different sediment inventories, discharges and geometries. The reported changes do not isolate those contributing factors.

## Findings

### F1: Reservoir sediment has a measured field erosion response to phased drawdown

minor / open / confirmed; issue key: freshwater-reservoir-sediment-elwha-drawdown-erosion.

Repeated surveys support a material-scoped graph for the loss of sediment stored in two freshwater Elwha River impoundments during the first two years of dam removal.

## Recommended Actions And Acceptance Checks

### A1

Add measured net sediment erosion from the Aldwell and Mills reservoirs during phased water-level lowering.

- Verify the two original volumetric estimates, uncertainties, units, inventory fractions and study period.
- Run the forced identifier canary, preserve the frozen attestation and earlier findings, and validate the graph, generated record and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/sediment__a4ddb224.yaml; Complete original generated record, parents and attestation | supports | The graphless native record is sediment within a freshwater reservoir setting. Its GOLD attestation carries 13 organism assertions. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Environmental &gt; Aquatic &gt; Freshwater &gt; Reservoir &gt; Sediment, node 8063 | supports | The frozen inventory has 13 organism assertions and zero study or BioSample assertions on this path. This inventory does not identify either field reservoir as an individual assertion. |
| E3 | reviews/structured/20261012T125037Z-sediment__a4ddb224/review.yaml; F1 and F2, original scope and recommendations | supports | The earlier review separately questioned the mapping endpoint and the artificial waterbody as a material parent. |
| E4 | https://doi.org/10.1016/j.geomorph.2014.12.045; Randle et al., Geomorphology 246, 709–728 (2015), abstract and reservoir erosion results | supports | Sediment inventories declined 1.12 ± 0.07 million m³ at Lake Aldwell and 5.95 ± 0.12 million m³ at Lake Mills in the first two years, equivalent to 23% and 37% of the initial deposits. |
| E5 | https://www.graie.org/ISRivers/docs/papers/2A32-52785RAN.pdf; Randle, Bountry and Ritchie, I.S.Rivers 2015, pp. 1–2, Methods and Results | supports | Terrestrial and bathymetric surveys and topographic mapping documented channel incision, erosion, delta progradation and redeposition during drawdown. The investigators also considered river discharge and sediment cohesion. |
| E6 | https://doi.org/10.1038/s41598-018-30817-8; Ritchie et al. (2018), Figure 2a–b, original reservoir maps and accompanying Results; Methods on sediment budgets | supports | Repeat topographic surveys distinguish local erosion from deposition elsewhere within each reservoir. Differencing survey-derived surfaces informed the volume estimates. |

## Limits And Additional Notes

- The two study reservoirs were drawn down during the same restoration. River discharge, deposit characteristics and site geometry also affected erosion.
- The authors report volume uncertainties without specifying a confidence level in the short report. Surveyed net sediment loss excludes internal redistribution and does not establish final downstream deposition.
- The 13 frozen GOLD organism assertions are independent of this field study. Both pre-existing October findings remain open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T174757Z-elwha-freshwater-reservoir-sediment
kind: record
repository: CultureBotAI/HabitatMech
title: Sediment erosion during drawdown of the Elwha River reservoirs
started_at: '2026-12-15T17:41:38Z'
finished_at: '2026-12-15T17:47:57.048604Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the authors’ 2015 field results and the
    subsequent original survey maps. A second reader independently checked the two
    site estimates and survey scope.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/reservoir.yaml
    sha256: 2a18d123e7eee324934711a0d19b728f47fc3cdd8522176d72a9b9662a70ddfb
    role: context
  - path: data/habitats/aquatic/sediment__a4ddb224.yaml
    sha256: 259650c07ed028932f7f8fad4254ee739da2b0076b6c054e511c3a825b95a602
    role: target
  - path: data/habitats/terrestrial/sediment.yaml
    sha256: e241f7e4ccd54662559df33e5234a2f05c6a7b02fa44e9721772dc5d7917b8a5
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261012T125037Z-sediment__a4ddb224/review.yaml
    sha256: 25cd25a2442d3a29f8a2c1079ffdf5b4586fc56cfe707e8093e2dc4cd2462239
    role: context
targets:
- target_id: habitatmech:GOLD.d0138ba7be
  path: data/habitats/aquatic/sediment__a4ddb224.yaml
  kind: generated
  label: Sediment
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a4ddb224.yaml
    role: Freshwater reservoir sediment causal graph overlay
scope:
  description: Previously impounded sediment at Lake Aldwell and Lake Mills during
    the first two years of removal on the Elwha River.
  selection: Graphless freshwater reservoir sediment source path and repeated field
    surveys of the named reservoir deposits.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d0138ba7be
summary: Field surveys estimated net loss of 23% of the sediment initially stored
  in Lake Aldwell and 37% in Lake Mills during the first two years of dam removal.
checks:
- check_id: C1
  name: Original record validation
  command: just validate data/habitats/aquatic/sediment__a4ddb224.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d0138ba7be
  summary: The original record passed native closed-schema validation.
- check_id: C2
  name: Original strict validation
  command: just validate-strict data/habitats/aquatic/sediment__a4ddb224.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d0138ba7be
  summary: The original record passed strict validation.
- check_id: C3
  name: Proposed graph validation
  command: just validate-causal .temp/elwha-reservoir-sediment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d0138ba7be
  summary: The proposed overlay passed native schema validation.
- check_id: C4
  name: Prospective regeneration and strict validation
  command: just validate-strict .temp/elwha-reservoir-sediment/sediment__a4ddb224.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d0138ba7be
  summary: Native projection compared 3,218 owners and changed only this record. Its
    projected record passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/sediment__a4ddb224.yaml
  locator: Complete original generated record, parents and attestation
  summary: The graphless native record is sediment within a freshwater reservoir setting.
    Its GOLD attestation carries 13 organism assertions.
  support: supports
  accessed_at: '2026-12-15T17:47:57.019492Z'
  snapshot_sha256: 259650c07ed028932f7f8fad4254ee739da2b0076b6c054e511c3a825b95a602
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Environmental > Aquatic > Freshwater > Reservoir > Sediment, node 8063
  summary: The frozen inventory has 13 organism assertions and zero study or BioSample
    assertions on this path. This inventory does not identify either field reservoir
    as an individual assertion.
  support: supports
  accessed_at: '2026-12-15T17:47:57.019492Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261012T125037Z-sediment__a4ddb224/review.yaml
  locator: F1 and F2, original scope and recommendations
  summary: The earlier review separately questioned the mapping endpoint and the artificial
    waterbody as a material parent.
  support: supports
  accessed_at: '2026-12-15T17:47:57.019492Z'
  snapshot_sha256: 25cd25a2442d3a29f8a2c1079ffdf5b4586fc56cfe707e8093e2dc4cd2462239
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.geomorph.2014.12.045
  locator: Randle et al., Geomorphology 246, 709–728 (2015), abstract and reservoir
    erosion results
  summary: Sediment inventories declined 1.12 ± 0.07 million m³ at Lake Aldwell and
    5.95 ± 0.12 million m³ at Lake Mills in the first two years, equivalent to 23%
    and 37% of the initial deposits.
  support: supports
  accessed_at: '2026-12-15T17:47:57.019492Z'
- evidence_id: E5
  kind: primary_source
  reference: https://www.graie.org/ISRivers/docs/papers/2A32-52785RAN.pdf
  locator: Randle, Bountry and Ritchie, I.S.Rivers 2015, pp. 1–2, Methods and Results
  summary: Terrestrial and bathymetric surveys and topographic mapping documented
    channel incision, erosion, delta progradation and redeposition during drawdown.
    The investigators also considered river discharge and sediment cohesion.
  support: supports
  accessed_at: '2026-12-15T17:47:57.019492Z'
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-30817-8
  locator: Ritchie et al. (2018), Figure 2a–b, original reservoir maps and accompanying
    Results; Methods on sediment budgets
  summary: Repeat topographic surveys distinguish local erosion from deposition elsewhere
    within each reservoir. Differencing survey-derived surfaces informed the volume
    estimates.
  support: supports
  accessed_at: '2026-12-15T17:47:57.019492Z'
  snapshot_sha256: 077a0c621e04c89b4c8a25f68ae5bdded486f4067684f56787f7af65b9bd8743
assessments:
- assessment_id: A1
  area: identity
  topic: Reservoir sediment as the studied material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d0138ba7be
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: The material is sediment deposited in two freshwater impoundments of the
    Elwha River. Stored material is distinct from the reservoir water or downstream
    river bed.
- assessment_id: A2
  area: evidence
  topic: Survey-based net sediment loss
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d0138ba7be
  evidence_ids:
  - E4
  - E5
  - E6
  summary: The field estimates compare original sediment storage with storage during
    drawdown. Annual maps record both erosion and internal redeposition.
- assessment_id: A3
  area: graph
  topic: Field perturbation and its limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d0138ba7be
  evidence_ids:
  - E4
  - E5
  summary: Phased reservoir lowering contributed to net sediment erosion. Both sites
    were treated, with different sediment inventories, discharges and geometries.
    The reported changes do not isolate those contributing factors.
findings:
- finding_id: F1
  issue_key: freshwater-reservoir-sediment-elwha-drawdown-erosion
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Reservoir sediment has a measured field erosion response to phased drawdown
  description: Repeated surveys support a material-scoped graph for the loss of sediment
    stored in two freshwater Elwha River impoundments during the first two years of
    dam removal.
  target_ids:
  - habitatmech:GOLD.d0138ba7be
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a4ddb224.yaml
    role: Freshwater reservoir sediment causal graph overlay
actions:
- action_id: A1
  description: Add measured net sediment erosion from the Aldwell and Mills reservoirs
    during phased water-level lowering.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.d0138ba7be
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a4ddb224.yaml
    role: Freshwater reservoir sediment causal graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the two original volumetric estimates, uncertainties, units, inventory
    fractions and study period.
  - Run the forced identifier canary, preserve the frozen attestation and earlier
    findings, and validate the graph, generated record and history.
limitations:
- The two study reservoirs were drawn down during the same restoration. River discharge,
  deposit characteristics and site geometry also affected erosion.
- The authors report volume uncertainties without specifying a confidence level in
  the short report. Surveyed net sediment loss excludes internal redistribution and
  does not establish final downstream deposition.
- The 13 frozen GOLD organism assertions are independent of this field study. Both
  pre-existing October findings remain open.
```
