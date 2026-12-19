# One-year soil nutrient concentrations under olive-pomace compost in a Vila Flor Eutric Leptosol

- Review: 20261219T143413Z-vila-flor-eutric-leptosol-compost-and-nutrient-pools
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T14:32:03.307048Z
- Finished UTC: 2026-12-19T14:34:13.393651Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

All three high-dose rows had higher topsoil potassium than the untreated reference. The highest dose of compost C also had higher soil phosphorus and total nitrogen. Lower doses showed no detectable nutrient enrichment. A single row received each treatment.

## Scope And Provenance

The study compares surface soil from one sequentially assigned row for each treatment, one year after compost was applied to a Eutric Leptosol.

Selection: Both field reports identify the Vila Flor orchard soil as a Eutric Leptosol. Habitat acceptance rests on the published soil classification. The GOLD source mapping is independent of the trial.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dd89ced919c7f8f3adedd2139ca9dac277c64342.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bfd28de801 | data/habitats/terrestrial/eutric.yaml | generated | eutric leptosol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.bfd28de801 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.bfd28de801 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.bfd28de801 | The native validation passed. |

## Scientific And Domain Assessments

### Amendment-associated soil nitrogen, phosphorus and potassium concentrations

evidence: supported. Targets: habitatmech:GOLD.bfd28de801.

The authors identified the shallow mineral soil beneath an olive grove at Vila Flor in northeastern Portugal as a Eutric Leptosol. They applied three olive-pomace composts in March 2022. Each compost and dose combination occupied one sequentially assigned tree row. Three untreated reference points were sampled. Figure 1 places the three control points outside the nine amended strips. Composition and dose therefore coincide with row position. At one year, the main comparison used thirty 0–5 cm composites. Each of the nine amended rows supplied three spatial composites from separate eight-tree sections, with three additional composites from the untreated reference. Triplicate laboratory analyses yielded ninety determinations per analyte. The three composites per amended row describe variation within that treatment location. Control soil had 253.67 mg K/kg. At 40 tonnes of compost per hectare, the three amended rows averaged 708 to 760.67 mg K/kg. The authors reported that each high-dose row exceeded the control, with no detected contrast against control at 10 or 20 tonnes per hectare. One row received each type and dose. At the one-year topsoil sampling, compost C at 40 tonnes per hectare gave 47.33 mg P/kg, compared with 19.67 in the control samples. At this dose C exceeded the control and the other composts. The lower doses showed no detected difference from control. Table 3 labels P as total, while the soil methods describe nutrient availability. The measured soil P fraction remains uncertain. Total soil N was 1.70 g/kg in control soil and 3.07 g/kg in the row receiving 40 tonnes per hectare of compost C. At the highest dose, only C exceeded both the control and other formulations. The authors found no significant N effect at the two lower doses. These are soil concentrations after one year. Across the nine amended rows, Table 3 reports a dose-by-compost interaction for soil P (P = 0.003). The corresponding tests for total N (P = 0.472) and K (P = 0.538) were nonsignificant. These ANOVA results use within-row spatial composites and repeat analyses from a single orchard.

## Findings

### F1: The Eutric Leptosol graphs lack the Vila Flor compost and soil nutrient comparisons

minor / open / confirmed; issue key: vila-flor-eutric-leptosol-compost-and-nutrient-pools.

A field amendment study provides one-year measurements of nutrient concentrations directly in the Vila Flor Eutric Leptosol. This adds a setting and endpoints distinct from the existing denitrification, rainfall and forest carbon addition experiments.

## Recommended Actions And Acceptance Checks

### ACT1

Add the one-year Vila Flor topsoil nutrient comparisons, their field row allocation and the unresolved phosphorus fraction.

- Verify the published soil identity and the single systematically assigned row per treatment.
- Read the separate K, P and total N results and their lower-dose nulls in section 3.3.4.
- Compare the N, P and K interaction entries in Table 3 and the phosphorus nomenclature in section 2.3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/eutric.yaml; Native identity and source attestation | supports | Both field reports identify the Vila Flor orchard soil as a Eutric Leptosol. Habitat acceptance rests on the published soil classification. The GOLD source mapping is independent of the trial. |
| E2 | https://doi.org/10.1111/sum.70276; Sections 2.1–2.2 and Figure 1, field site and allocation, pp. 2–4 | supports | The authors identified the shallow mineral soil beneath an olive grove at Vila Flor in northeastern Portugal as a Eutric Leptosol. They applied three olive-pomace composts in March 2022. Each compost and dose combination occupied one sequentially assigned tree row. Three untreated reference points were sampled. Figure 1 places the three control points outside the nine amended strips. Composition and dose therefore coincide with row position. |
| E3 | https://doi.org/10.1111/sum.70276; Sections 2.2–2.3, spatial sampling and laboratory replication, p. 4 | supports | At one year, the main comparison used thirty 0–5 cm composites. Each of the nine amended rows supplied three spatial composites from separate eight-tree sections, with three additional composites from the untreated reference. Triplicate laboratory analyses yielded ninety determinations per analyte. The three composites per amended row describe variation within that treatment location. |
| E4 | https://doi.org/10.1111/sum.70276; Section 3.3.4, soil K, p. 8 | supports | Control soil had 253.67 mg K/kg. At 40 tonnes of compost per hectare, the three amended rows averaged 708 to 760.67 mg K/kg. The authors reported that each high-dose row exceeded the control, with no detected contrast against control at 10 or 20 tonnes per hectare. One row received each type and dose. |
| E5 | https://doi.org/10.1111/sum.70276; Sections 2.3 and 3.3.4 and Table 3, soil P, pp. 4, 8–9 | supports | At the one-year topsoil sampling, compost C at 40 tonnes per hectare gave 47.33 mg P/kg, compared with 19.67 in the control samples. At this dose C exceeded the control and the other composts. The lower doses showed no detected difference from control. Table 3 labels P as total, while the soil methods describe nutrient availability. The measured soil P fraction remains uncertain. |
| E6 | https://doi.org/10.1111/sum.70276; Section 3.3.4, total N, p. 8 | supports | Total soil N was 1.70 g/kg in control soil and 3.07 g/kg in the row receiving 40 tonnes per hectare of compost C. At the highest dose, only C exceeded both the control and other formulations. The authors found no significant N effect at the two lower doses. These are soil concentrations after one year. |
| E7 | https://doi.org/10.1111/sum.70276; Table 3 and section 3.3.4, dose-by-compost interactions, pp. 8–9 | supports | Across the nine amended rows, Table 3 reports a dose-by-compost interaction for soil P (P = 0.003). The corresponding tests for total N (P = 0.472) and K (P = 0.538) were nonsignificant. These ANOVA results use within-row spatial composites and repeat analyses from a single orchard. |
| E8 | https://doi.org/10.19084/rca.38551; Earlier same-orchard field layout and soil analyses, pp. 32–33 | supports | The earlier Vila Flor report independently documents the Eutric Leptosol classification and a single row for each amended combination. Its sampling summary differs from the later publication. These reports overlap in orchard, treatments and sampling year. |

## Limits And Additional Notes

- One orchard supplied one systematically assigned row per compost type and dose. Three spatial composites within a row and laboratory repeat measurements do not independently replicate its assigned treatment.
- The measured nutrient concentrations are specific to the sampled upper 5 cm at one year. Nutrient uptake, leaching, microbial mineralization rates and biological carbon-use efficiency were not measured.
- The earlier report describes one untreated row while the 2026 map depicts three control positions outside the amended rows. The earlier report describes 57 soil samples at two depths. The 2026 article describes 48 across three depths, including 30 topsoil composites. Its topsoil design supplies the denominators for these comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T143413Z-vila-flor-eutric-leptosol-compost-and-nutrient-pools
kind: record
repository: CultureBotAI/HabitatMech
title: One-year soil nutrient concentrations under olive-pomace compost in a Vila
  Flor Eutric Leptosol
started_at: '2026-12-19T14:32:03.307048Z'
finished_at: '2026-12-19T14:34:13.393651Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I verified the Eutric classification in the Portuguese and English
    publications, checked the row allocation and triplicate laboratory measurements,
    and compared the reported nutrient estimates and factorial tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: All three high-dose rows had higher topsoil potassium than the untreated
  reference. The highest dose of compost C also had higher soil phosphorus and total
  nitrogen. Lower doses showed no detectable nutrient enrichment. A single row received
  each treatment.
source:
  git_revision: dd89ced919c7f8f3adedd2139ca9dac277c64342
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/eutric.yaml
    sha256: 96e130386f4bd7a6e76f491d27c9e69cc10edb4ab374e29c611f5b3413f40bab
    role: target
  - path: reviews/structured/20261217T172702Z-guizhou-karst-eutric-leptosol-carbon-additions/review.yaml
    sha256: b3ec9dbfbd319533909da7b925658d23572e4e401e2c23c79fbfec9e2e0870a5
    role: context
targets:
- target_id: habitatmech:GOLD.bfd28de801
  label: eutric leptosol
  path: data/habitats/terrestrial/eutric.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Authoritative study graph
scope:
  description: The study compares surface soil from one sequentially assigned row
    for each treatment, one year after compost was applied to a Eutric Leptosol.
  selection: Both field reports identify the Vila Flor orchard soil as a Eutric Leptosol.
    Habitat acceptance rests on the published soil classification. The GOLD source
    mapping is independent of the trial.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bfd28de801
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/eutric.yaml
  locator: Native identity and source attestation
  summary: Both field reports identify the Vila Flor orchard soil as a Eutric Leptosol.
    Habitat acceptance rests on the published soil classification. The GOLD source
    mapping is independent of the trial.
  snapshot_sha256: 96e130386f4bd7a6e76f491d27c9e69cc10edb4ab374e29c611f5b3413f40bab
  accessed_at: '2026-12-19T14:34:13.393651Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/sum.70276
  locator: Sections 2.1–2.2 and Figure 1, field site and allocation, pp. 2–4
  summary: The authors identified the shallow mineral soil beneath an olive grove
    at Vila Flor in northeastern Portugal as a Eutric Leptosol. They applied three
    olive-pomace composts in March 2022. Each compost and dose combination occupied
    one sequentially assigned tree row. Three untreated reference points were sampled.
    Figure 1 places the three control points outside the nine amended strips. Composition
    and dose therefore coincide with row position.
  snapshot_sha256: 9607d540c50f4da39f9324d8bd6ee789b042c3891973b235c0ec262622aa5853
  accessed_at: '2026-12-19T14:34:13.393651Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/sum.70276
  locator: Sections 2.2–2.3, spatial sampling and laboratory replication, p. 4
  summary: At one year, the main comparison used thirty 0–5 cm composites. Each of
    the nine amended rows supplied three spatial composites from separate eight-tree
    sections, with three additional composites from the untreated reference. Triplicate
    laboratory analyses yielded ninety determinations per analyte. The three composites
    per amended row describe variation within that treatment location.
  snapshot_sha256: 9607d540c50f4da39f9324d8bd6ee789b042c3891973b235c0ec262622aa5853
  accessed_at: '2026-12-19T14:34:13.393651Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/sum.70276
  locator: Section 3.3.4, soil K, p. 8
  summary: Control soil had 253.67 mg K/kg. At 40 tonnes of compost per hectare, the
    three amended rows averaged 708 to 760.67 mg K/kg. The authors reported that each
    high-dose row exceeded the control, with no detected contrast against control
    at 10 or 20 tonnes per hectare. One row received each type and dose.
  snapshot_sha256: 9607d540c50f4da39f9324d8bd6ee789b042c3891973b235c0ec262622aa5853
  accessed_at: '2026-12-19T14:34:13.393651Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/sum.70276
  locator: Sections 2.3 and 3.3.4 and Table 3, soil P, pp. 4, 8–9
  summary: At the one-year topsoil sampling, compost C at 40 tonnes per hectare gave
    47.33 mg P/kg, compared with 19.67 in the control samples. At this dose C exceeded
    the control and the other composts. The lower doses showed no detected difference
    from control. Table 3 labels P as total, while the soil methods describe nutrient
    availability. The measured soil P fraction remains uncertain.
  snapshot_sha256: 9607d540c50f4da39f9324d8bd6ee789b042c3891973b235c0ec262622aa5853
  accessed_at: '2026-12-19T14:34:13.393651Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/sum.70276
  locator: Section 3.3.4, total N, p. 8
  summary: Total soil N was 1.70 g/kg in control soil and 3.07 g/kg in the row receiving
    40 tonnes per hectare of compost C. At the highest dose, only C exceeded both
    the control and other formulations. The authors found no significant N effect
    at the two lower doses. These are soil concentrations after one year.
  snapshot_sha256: 9607d540c50f4da39f9324d8bd6ee789b042c3891973b235c0ec262622aa5853
  accessed_at: '2026-12-19T14:34:13.393651Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1111/sum.70276
  locator: Table 3 and section 3.3.4, dose-by-compost interactions, pp. 8–9
  summary: Across the nine amended rows, Table 3 reports a dose-by-compost interaction
    for soil P (P = 0.003). The corresponding tests for total N (P = 0.472) and K
    (P = 0.538) were nonsignificant. These ANOVA results use within-row spatial composites
    and repeat analyses from a single orchard.
  snapshot_sha256: 9607d540c50f4da39f9324d8bd6ee789b042c3891973b235c0ec262622aa5853
  accessed_at: '2026-12-19T14:34:13.393651Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.19084/rca.38551
  locator: Earlier same-orchard field layout and soil analyses, pp. 32–33
  summary: The earlier Vila Flor report independently documents the Eutric Leptosol
    classification and a single row for each amended combination. Its sampling summary
    differs from the later publication. These reports overlap in orchard, treatments
    and sampling year.
  snapshot_sha256: 1fbbee7a81d58fad1e38f1a649bf4f4b25f20fb88f9bcf9d7a659efa6362ab35
  accessed_at: '2026-12-19T14:34:13.393651Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/eutric.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bfd28de801
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-vila-flor-leptosol/.temp/vila-flor-eutric-leptosol-compost-and-nutrient-pools/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bfd28de801
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-vila-flor-leptosol/.temp/vila-flor-eutric-leptosol-compost-and-nutrient-pools/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-vila-flor-leptosol/.temp/vila-flor-eutric-leptosol-compost-and-nutrient-pools/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bfd28de801
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Amendment-associated soil nitrogen, phosphorus and potassium concentrations
  outcome: supported
  summary: The authors identified the shallow mineral soil beneath an olive grove
    at Vila Flor in northeastern Portugal as a Eutric Leptosol. They applied three
    olive-pomace composts in March 2022. Each compost and dose combination occupied
    one sequentially assigned tree row. Three untreated reference points were sampled.
    Figure 1 places the three control points outside the nine amended strips. Composition
    and dose therefore coincide with row position. At one year, the main comparison
    used thirty 0–5 cm composites. Each of the nine amended rows supplied three spatial
    composites from separate eight-tree sections, with three additional composites
    from the untreated reference. Triplicate laboratory analyses yielded ninety determinations
    per analyte. The three composites per amended row describe variation within that
    treatment location. Control soil had 253.67 mg K/kg. At 40 tonnes of compost per
    hectare, the three amended rows averaged 708 to 760.67 mg K/kg. The authors reported
    that each high-dose row exceeded the control, with no detected contrast against
    control at 10 or 20 tonnes per hectare. One row received each type and dose. At
    the one-year topsoil sampling, compost C at 40 tonnes per hectare gave 47.33 mg
    P/kg, compared with 19.67 in the control samples. At this dose C exceeded the
    control and the other composts. The lower doses showed no detected difference
    from control. Table 3 labels P as total, while the soil methods describe nutrient
    availability. The measured soil P fraction remains uncertain. Total soil N was
    1.70 g/kg in control soil and 3.07 g/kg in the row receiving 40 tonnes per hectare
    of compost C. At the highest dose, only C exceeded both the control and other
    formulations. The authors found no significant N effect at the two lower doses.
    These are soil concentrations after one year. Across the nine amended rows, Table
    3 reports a dose-by-compost interaction for soil P (P = 0.003). The corresponding
    tests for total N (P = 0.472) and K (P = 0.538) were nonsignificant. These ANOVA
    results use within-row spatial composites and repeat analyses from a single orchard.
  target_ids:
  - habitatmech:GOLD.bfd28de801
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: vila-flor-eutric-leptosol-compost-and-nutrient-pools
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Eutric Leptosol graphs lack the Vila Flor compost and soil nutrient comparisons
  description: A field amendment study provides one-year measurements of nutrient
    concentrations directly in the Vila Flor Eutric Leptosol. This adds a setting
    and endpoints distinct from the existing denitrification, rainfall and forest
    carbon addition experiments.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  target_ids:
  - habitatmech:GOLD.bfd28de801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the one-year Vila Flor topsoil nutrient comparisons, their field
    row allocation and the unresolved phosphorus fraction.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the published soil identity and the single systematically assigned row
    per treatment.
  - Read the separate K, P and total N results and their lower-dose nulls in section
    3.3.4.
  - Compare the N, P and K interaction entries in Table 3 and the phosphorus nomenclature
    in section 2.3.
  target_ids:
  - habitatmech:GOLD.bfd28de801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/eutric.yaml
    role: Authoritative study graph
limitations:
- One orchard supplied one systematically assigned row per compost type and dose.
  Three spatial composites within a row and laboratory repeat measurements do not
  independently replicate its assigned treatment.
- The measured nutrient concentrations are specific to the sampled upper 5 cm at one
  year. Nutrient uptake, leaching, microbial mineralization rates and biological carbon-use
  efficiency were not measured.
- The earlier report describes one untreated row while the 2026 map depicts three
  control positions outside the amended rows. The earlier report describes 57 soil
  samples at two depths. The 2026 article describes 48 across three depths, including
  30 topsoil composites. Its topsoil design supplies the denominators for these comparisons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T172702Z-guizhou-karst-eutric-leptosol-carbon-additions
  relationship: The preceding review covers carbon additions to karst forest soil
    in Guizhou.
```
