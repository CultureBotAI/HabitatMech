# Compost amendment and water retained by silt loam at 33 kPa

- Review: 20261215T142614Z-compost-silt-loam-field-capacity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T14:22:34.939259Z
- Finished UTC: 2026-12-15T14:26:14.968388Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In repacked silt loam columns receiving repeated wetting for six months, the 50%-by-volume compost treatment yielded a mean volumetric water content of 0.282 cm³/cm³ at 33 kPa, compared with 0.168 in soil-only controls. The response was measured in the recipient column material. Each mean pools six columns across the two compost-source series.

## Scope And Provenance

One controlled physical soil response to incorporation of compost material.

Selection: One ENVO compost owner and its two experimentally tested compost examples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002170 | data/habitats/engineered/compost.yaml | generated | compost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Existing record | passed | True | ENVO:00002170 | The native baseline record passed validation. |
| Proposed overlay | passed | True | ENVO:00002170 | The native overlay validator accepted both graphs together. |
| Strict projected record | passed | True | ENVO:00002170 | Zero strict errors in the projected record. |
| Full native projection | passed | True | ENVO:00002170 | Only one of 3,218 concepts changed. All locked paths and previous graph content were stable. |

## Scientific And Domain Assessments

### Compost amendment and soil receiving the treatment

identity: supported. Targets: ENVO:00002170.

The material used for the amendment is compost. The endpoint is volumetric water retained by samples of the final column mixtures. The study did not measure water retention in pure compost, and the source-site organisms are not linked to this experiment.

### Treatment, outcome and experimental unit

graph: supported. Targets: ENVO:00002170.

The 50% and unamended groups use twelve separate laboratory mesocosm columns. The field-capacity endpoint was measured once at the end of the study. The figure and two supplements report analyses and observations from that same experiment.

### Existing linked evidence and previous findings

provenance: supported. Targets: ENVO:00002170.

The five thermophilic-graph edges and their evidence remain as reviewed, with the earlier distinction between active composting and mature material. A physical soil endpoint supplies no new taxon evidence. Both earlier open families are independent.

## Findings

### F1: A replicated physical response to the compost amendment is missing

minor / open / confirmed; issue key: envo-00002170-silt-loam-field-capacity-response.

The 50% versus 0% incorporation comparison documents a measurable increase in water retained by a packed silt loam mixture at 33 kPa.

## Recommended Actions And Acceptance Checks

### ACT1

Add the controlled column comparison and its field-capacity response to the compost owner.

- Recalculate both pooled means from the twelve 33-kPa observations and compare the silt loam Tukey letters in Figure 4A.
- Inspect the forced canary and verify the complete prior graph, evidence and history as well as the new graph event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/compost.yaml; Definition, current graph, source attestations and history | supports | The compost material is harmonized from ENVIRONMENTS_TABLE, GOLD, MADIN and PREGO. The current graph has five edges about active thermophilic decomposition. Its first edge cites Richard et al. and the remaining four cite the Finore et al. review. |
| E2 | https://doi.org/10.1371/journal.pone.0355866; Islam, McLaughlin and Heitman (2026), Materials and methods pp. 3–5 and Table 1 | supports | The two tested composts combined food waste with either wood chips or poultry manure. Packed silt loam and clay loam columns were assigned a volumetric amendment rate. Three columns per soil, compost source and rate were positioned randomly. Soil-only controls were packed with the same method. |
| E3 | https://doi.org/10.1371/journal.pone.0355866; Water retention, pp. 5–6, and Figure 4A, p. 10 | supports | After six months of repeated wetting, the authors measured volumetric water content of the column material at 33 kPa. Saturated samples equilibrated on pressure plates for ten days. The measured gravimetric water content was converted using the final bulk density. Figure 4A distinguishes the 50% and 0% silt loam means by Tukey letters c and d at P ≤ 0.05. |
| E4 | https://doi.org/10.1371/journal.pone.0355866.s002; S1 File, FC-WP-PAW worksheet, silt loam IDs 1–3, 10–15 and 22–24, field fc | supports | The twelve selected fc values give means of 0.282 cm³/cm³ (50% compost) and 0.168 cm³/cm³ (0%). Each mean pools three columns from each of two compost-source series, as in Figure 4A. Source-specific means are 0.278 versus 0.164 for the wood-chip series and 0.286 versus 0.172 for the poultry-manure series. |
| E5 | https://doi.org/10.1371/journal.pone.0355866.s001; S1 Table, p. 1, three-way ANOVA, Field capacity column | supports | The authors report an effect of compost rate and a soil-by-rate interaction for the field-capacity endpoint. The pairwise claim here uses the displayed Figure 4A letters for the selected soil and rates. |
| E6 | reviews/structured/20261011T071204Z-compost/review.yaml; F1 and F2 | context_only | F1 concerns source-normalized taxon display labels and F2 concerns strain-origin provenance. The controlled retention experiment supplies no evidence on those subjects. |

## Limits And Additional Notes

- The tested mixtures used repacked silt loam and a high compost rate. The six-month result establishes a property of the tested columns. It gives no field-scale or long-term prediction.
- The contrast pools the two source series. It does not isolate an individual compost ingredient or establish equivalent performance across compost products.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T142614Z-compost-silt-loam-field-capacity
kind: record
repository: CultureBotAI/HabitatMech
title: Compost amendment and water retained by silt loam at 33 kPa
started_at: '2026-12-15T14:22:34.939259Z'
finished_at: '2026-12-15T14:26:14.968388Z'
reviewer:
  identity: codex-gpt-6
  model: gpt-6
  kind: agent
  independence: self_review
  independence_basis: The curator read the study, inspected Figure 4A and the ANOVA
    supplement, recomputed means from the authors’ spreadsheet and checked the prior
    owner and finding families.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In repacked silt loam columns receiving repeated wetting for six months,
  the 50%-by-volume compost treatment yielded a mean volumetric water content of 0.282
  cm³/cm³ at 33 kPa, compared with 0.168 in soil-only controls. The response was measured
  in the recipient column material. Each mean pools six columns across the two compost-source
  series.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/compost.yaml
    sha256: e0fd3ae54311115939f07ba1f3f158c5c44353bd0fab1dcdc1a9292ff0ad1de5
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/engineered/compost.yaml
    sha256: ac7f1e3a3e8ca2e751b14d0cabcbefa461bf4ff72183e74650dacc79c62531b9
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261011T071204Z-compost/review.yaml
    sha256: a45ef17bca3b51aafaefb67ac482f56d487d289641460c0dce15f22f60ac60e5
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00002170
  label: compost
  path: data/habitats/engineered/compost.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost.yaml
    role: Causal graph overlay
scope:
  description: One controlled physical soil response to incorporation of compost material.
  selection: One ENVO compost owner and its two experimentally tested compost examples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002170
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/compost.yaml
  locator: Definition, current graph, source attestations and history
  accessed_at: '2026-12-15T14:26:14.968388Z'
  support: supports
  summary: The compost material is harmonized from ENVIRONMENTS_TABLE, GOLD, MADIN
    and PREGO. The current graph has five edges about active thermophilic decomposition.
    Its first edge cites Richard et al. and the remaining four cite the Finore et
    al. review.
  snapshot_sha256: ac7f1e3a3e8ca2e751b14d0cabcbefa461bf4ff72183e74650dacc79c62531b9
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0355866
  locator: Islam, McLaughlin and Heitman (2026), Materials and methods pp. 3–5 and
    Table 1
  accessed_at: '2026-12-15T14:26:14.968388Z'
  support: supports
  summary: The two tested composts combined food waste with either wood chips or poultry
    manure. Packed silt loam and clay loam columns were assigned a volumetric amendment
    rate. Three columns per soil, compost source and rate were positioned randomly.
    Soil-only controls were packed with the same method.
  snapshot_sha256: 7334e264d673602f36f0c0a30ebe3a1910c14d350c536db4c4f56a28bd34378a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0355866
  locator: Water retention, pp. 5–6, and Figure 4A, p. 10
  accessed_at: '2026-12-15T14:26:14.968388Z'
  support: supports
  summary: After six months of repeated wetting, the authors measured volumetric water
    content of the column material at 33 kPa. Saturated samples equilibrated on pressure
    plates for ten days. The measured gravimetric water content was converted using
    the final bulk density. Figure 4A distinguishes the 50% and 0% silt loam means
    by Tukey letters c and d at P ≤ 0.05.
  snapshot_sha256: 7334e264d673602f36f0c0a30ebe3a1910c14d350c536db4c4f56a28bd34378a
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0355866.s002
  locator: S1 File, FC-WP-PAW worksheet, silt loam IDs 1–3, 10–15 and 22–24, field
    fc
  accessed_at: '2026-12-15T14:26:14.968388Z'
  support: supports
  summary: The twelve selected fc values give means of 0.282 cm³/cm³ (50% compost)
    and 0.168 cm³/cm³ (0%). Each mean pools three columns from each of two compost-source
    series, as in Figure 4A. Source-specific means are 0.278 versus 0.164 for the
    wood-chip series and 0.286 versus 0.172 for the poultry-manure series.
  snapshot_sha256: b08b7340093488700c73c6bc0372e5d1a8a4c59c68c893d49a22f3793c9fbd7f
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0355866.s001
  locator: S1 Table, p. 1, three-way ANOVA, Field capacity column
  accessed_at: '2026-12-15T14:26:14.968388Z'
  support: supports
  summary: The authors report an effect of compost rate and a soil-by-rate interaction
    for the field-capacity endpoint. The pairwise claim here uses the displayed Figure
    4A letters for the selected soil and rates.
  snapshot_sha256: 0694d259aaa6100ccbebbb0838b75c005feefc66eb42c40b132746a356ecb2a9
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261011T071204Z-compost/review.yaml
  locator: F1 and F2
  accessed_at: '2026-12-15T14:26:14.968388Z'
  support: context_only
  summary: F1 concerns source-normalized taxon display labels and F2 concerns strain-origin
    provenance. The controlled retention experiment supplies no evidence on those
    subjects.
  snapshot_sha256: a45ef17bca3b51aafaefb67ac482f56d487d289641460c0dce15f22f60ac60e5
checks:
- check_id: C1
  name: Existing record
  command: just validate data/habitats/engineered/compost.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002170
  summary: The native baseline record passed validation.
- check_id: C2
  name: Proposed overlay
  command: just validate-causal .temp/compost/candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002170
  summary: The native overlay validator accepted both graphs together.
- check_id: C3
  name: Strict projected record
  command: just validate-strict .temp/compost/projected.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002170
  summary: Zero strict errors in the projected record.
- check_id: C4
  name: Full native projection
  command: python .temp/compost/project.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002170
  summary: Only one of 3,218 concepts changed. All locked paths and previous graph
    content were stable.
assessments:
- assessment_id: A1
  area: identity
  topic: Compost amendment and soil receiving the treatment
  outcome: supported
  target_ids:
  - ENVO:00002170
  summary: The material used for the amendment is compost. The endpoint is volumetric
    water retained by samples of the final column mixtures. The study did not measure
    water retention in pure compost, and the source-site organisms are not linked
    to this experiment.
  evidence_ids:
  - E1
  - E2
  - E3
- assessment_id: A2
  area: graph
  topic: Treatment, outcome and experimental unit
  outcome: supported
  target_ids:
  - ENVO:00002170
  summary: The 50% and unamended groups use twelve separate laboratory mesocosm columns.
    The field-capacity endpoint was measured once at the end of the study. The figure
    and two supplements report analyses and observations from that same experiment.
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
- assessment_id: A3
  area: provenance
  topic: Existing linked evidence and previous findings
  outcome: supported
  target_ids:
  - ENVO:00002170
  summary: The five thermophilic-graph edges and their evidence remain as reviewed,
    with the earlier distinction between active composting and mature material. A
    physical soil endpoint supplies no new taxon evidence. Both earlier open families
    are independent.
  evidence_ids:
  - E1
  - E6
findings:
- finding_id: F1
  issue_key: envo-00002170-silt-loam-field-capacity-response
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A replicated physical response to the compost amendment is missing
  description: The 50% versus 0% incorporation comparison documents a measurable increase
    in water retained by a packed silt loam mixture at 33 kPa.
  target_ids:
  - ENVO:00002170
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost.yaml
    role: Causal graph overlay
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Add the controlled column comparison and its field-capacity response
    to the compost owner.
  target_ids:
  - ENVO:00002170
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost.yaml
    role: Causal graph overlay
  acceptance_checks:
  - Recalculate both pooled means from the twelve 33-kPa observations and compare
    the silt loam Tukey letters in Figure 4A.
  - Inspect the forced canary and verify the complete prior graph, evidence and history
    as well as the new graph event.
limitations:
- The tested mixtures used repacked silt loam and a high compost rate. The six-month
  result establishes a property of the tested columns. It gives no field-scale or
  long-term prediction.
- The contrast pools the two source series. It does not isolate an individual compost
  ingredient or establish equivalent performance across compost products.
```
