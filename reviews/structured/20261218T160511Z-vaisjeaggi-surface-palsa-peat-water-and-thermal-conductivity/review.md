# Water content, freezing and heat transport in Vaisjeäggi surface palsa peat

- Review: 20261218T160511Z-vaisjeaggi-surface-palsa-peat-water-and-thermal-conductivity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T16:03:19.007403Z
- Finished UTC: 2026-12-18T16:05:11.022830Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Increasing the water content of two surface peat blocks raised their thermal conductivity. The increase was greater at −12 °C than at +20 °C. A separate frost-heave test on surface peat found no heave or internal ice lenses.

## Scope And Provenance

Laboratory heat transport and frost-heave measurements on surface palsa peat from one Finnish mire.

Selection: The GOLD peat palsa soil record describes the soil of a permafrost peat mound. Table 1 identifies blocks I and II as surface peat. The distinct palsa peat permafrost record already covers deep cores III and IV.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b6628c3cadf85ff1e432a8345dfdac10140f7503.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4ea90c256b | data/habitats/terrestrial/palsa__47f5bccc.yaml | generated | peat palsa soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |

## Scientific And Domain Assessments

### Water content, freezing and heat transport in Vaisjeäggi surface palsa peat

evidence: supported. Targets: habitatmech:GOLD.4ea90c256b.

The authors selected two winter surface blocks of sedge peat from a palsa at Vaisjeäggi mire in Utsjoki, Finland. Block I spanned 0–9 cm and block II spanned 0–10 cm. A thermal needle probe measured both blocks at +20 °C and −12 °C. Table 2 gives water content by volume in the unfrozen state. The lower water contents were 44% for I and 56% for II. Both saturated blocks held 65%. Raising volumetric water content to 65% increased conductivity at +20 °C from 0.28 to 0.41 W m⁻¹ K⁻¹ in block I and from 0.23 to 0.50 W m⁻¹ K⁻¹ in block II. At −12 °C the corresponding conductivities rose from 0.67 to 1.48 W m⁻¹ K⁻¹ in block I and from 0.43 to 1.49 W m⁻¹ K⁻¹ in block II. Both saturated blocks conducted more heat per unit thermal gradient when frozen. A separate frost-heave assay on surface peat kept the upper face at −3 °C and the lower face at +1.5 °C. The authors assessed four-day displacement, rate, heave ratio and segregation potential. Under the imposed temperature gradient the authors observed no frost heave and no ice lenses within the tested surface peat.

## Findings

### F1: Two surface peat specimens conducted heat more readily when wetted and frozen

minor / open / confirmed; issue key: vaisjeaggi-surface-palsa-peat-water-and-thermal-conductivity.

The authors selected two winter surface blocks of sedge peat from a palsa at Vaisjeäggi mire in Utsjoki, Finland. Block I spanned 0–9 cm and block II spanned 0–10 cm. A thermal needle probe measured both blocks at +20 °C and −12 °C. Table 2 gives water content by volume in the unfrozen state. The lower water contents were 44% for I and 56% for II. Both saturated blocks held 65%. Raising volumetric water content to 65% increased conductivity at +20 °C from 0.28 to 0.41 W m⁻¹ K⁻¹ in block I and from 0.23 to 0.50 W m⁻¹ K⁻¹ in block II. At −12 °C the corresponding conductivities rose from 0.67 to 1.48 W m⁻¹ K⁻¹ in block I and from 0.43 to 1.49 W m⁻¹ K⁻¹ in block II. Both saturated blocks conducted more heat per unit thermal gradient when frozen. A separate frost-heave assay on surface peat kept the upper face at −3 °C and the lower face at +1.5 °C. The authors assessed four-day displacement, rate, heave ratio and segregation potential. Under the imposed temperature gradient the authors observed no frost heave and no ice lenses within the tested surface peat.

## Recommended Actions And Acceptance Checks

### ACT1

Add the thermal conductivity contrasts and frost-heave observations in laboratory specimens of surface palsa peat from Vaisjeäggi.

- Verify the two surface intervals separately from the deep cores.
- Verify the eight entries at −12 and +20 °C in Table 2 and their units.
- Verify the frost-heave conditions and observed outcome, preserving the three previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/palsa__47f5bccc.yaml; Native identity and source attestation | supports | The GOLD peat palsa soil record describes the soil of a permafrost peat mound. Table 1 identifies blocks I and II as surface peat. The distinct palsa peat permafrost record already covers deep cores III and IV. |
| E2 | https://doi.org/10.1016/j.coldregions.2007.08.002; Methods §2 and Table 1, p. 409 | supports | The authors selected two winter surface blocks of sedge peat from a palsa at Vaisjeäggi mire in Utsjoki, Finland. Block I spanned 0–9 cm and block II spanned 0–10 cm. |
| E3 | https://doi.org/10.1016/j.coldregions.2007.08.002; Methods §§2.1 and 5, Table 2 | supports | A thermal needle probe measured both blocks at +20 °C and −12 °C. Table 2 gives water content by volume in the unfrozen state. The lower water contents were 44% for I and 56% for II. Both saturated blocks held 65%. |
| E4 | https://doi.org/10.1016/j.coldregions.2007.08.002; Table 2, surface samples I and II at +20 °C, p. 410 | supports | Raising volumetric water content to 65% increased conductivity at +20 °C from 0.28 to 0.41 W m⁻¹ K⁻¹ in block I and from 0.23 to 0.50 W m⁻¹ K⁻¹ in block II. |
| E5 | https://doi.org/10.1016/j.coldregions.2007.08.002; Table 2, surface samples I and II at −12 °C, p. 410 | supports | At −12 °C the corresponding conductivities rose from 0.67 to 1.48 W m⁻¹ K⁻¹ in block I and from 0.43 to 1.49 W m⁻¹ K⁻¹ in block II. Both saturated blocks conducted more heat per unit thermal gradient when frozen. |
| E6 | https://doi.org/10.1016/j.coldregions.2007.08.002; Methods §4 and Results §7 | supports | A separate frost-heave assay on surface peat kept the upper face at −3 °C and the lower face at +1.5 °C. The authors assessed four-day displacement, rate, heave ratio and segregation potential. |
| E7 | https://doi.org/10.1016/j.coldregions.2007.08.002; Abstract and Results §7, surface peat, p. 413 | supports | Under the imposed temperature gradient the authors observed no frost heave and no ice lenses within the tested surface peat. |

## Limits And Additional Notes

- The heat-transport comparisons use two blocks from one palsa mire. Repeated temperatures and water contents are within-block measurements.
- Water contents in Table 2 are volumetric on an unfrozen basis. The 79% water content in the field description uses total mass.
- The frost-heave assay reports an outcome for surface peat. It gives no block-specific estimates or landscape heave rate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T160511Z-vaisjeaggi-surface-palsa-peat-water-and-thermal-conductivity
kind: record
repository: CultureBotAI/HabitatMech
title: Water content, freezing and heat transport in Vaisjeäggi surface palsa peat
started_at: '2026-12-18T16:03:19.007403Z'
finished_at: '2026-12-18T16:05:11.022830Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked both surface block dimensions, the eight paired entries
    in Table 2 and the separate frost-heave result against the original article.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Increasing the water content of two surface peat blocks raised their thermal
  conductivity. The increase was greater at −12 °C than at +20 °C. A separate frost-heave
  test on surface peat found no heave or internal ice lenses.
source:
  git_revision: b6628c3cadf85ff1e432a8345dfdac10140f7503
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/palsa__47f5bccc.yaml
    sha256: ebf794d5d0281a2123f7cb8a533af43cc36da1216779f8c180fd86b48a9ed627
    role: target
  - path: reviews/structured/20261218T025329Z-stordalen-peat-palsa-litter-carbon-dioxide-units/review.yaml
    sha256: eeb5137c13f677759aaf65fcc117d5222f2bf26d00f5614db8e51c7349ed9530
    role: context
targets:
- target_id: habitatmech:GOLD.4ea90c256b
  label: peat palsa soil
  path: data/habitats/terrestrial/palsa__47f5bccc.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
scope:
  description: Laboratory heat transport and frost-heave measurements on surface palsa
    peat from one Finnish mire.
  selection: The GOLD peat palsa soil record describes the soil of a permafrost peat
    mound. Table 1 identifies blocks I and II as surface peat. The distinct palsa
    peat permafrost record already covers deep cores III and IV.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4ea90c256b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/palsa__47f5bccc.yaml
  locator: Native identity and source attestation
  summary: The GOLD peat palsa soil record describes the soil of a permafrost peat
    mound. Table 1 identifies blocks I and II as surface peat. The distinct palsa
    peat permafrost record already covers deep cores III and IV.
  snapshot_sha256: ebf794d5d0281a2123f7cb8a533af43cc36da1216779f8c180fd86b48a9ed627
  accessed_at: '2026-12-18T16:05:11.022830Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.coldregions.2007.08.002
  locator: Methods §2 and Table 1, p. 409
  summary: The authors selected two winter surface blocks of sedge peat from a palsa
    at Vaisjeäggi mire in Utsjoki, Finland. Block I spanned 0–9 cm and block II spanned
    0–10 cm.
  snapshot_sha256: a5bb394f43da2147e9170df87f943511adbd6070765a80457cb763d82be60c1d
  accessed_at: '2026-12-18T16:05:11.022830Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.coldregions.2007.08.002
  locator: Methods §§2.1 and 5, Table 2
  summary: A thermal needle probe measured both blocks at +20 °C and −12 °C. Table
    2 gives water content by volume in the unfrozen state. The lower water contents
    were 44% for I and 56% for II. Both saturated blocks held 65%.
  snapshot_sha256: a5bb394f43da2147e9170df87f943511adbd6070765a80457cb763d82be60c1d
  accessed_at: '2026-12-18T16:05:11.022830Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.coldregions.2007.08.002
  locator: Table 2, surface samples I and II at +20 °C, p. 410
  summary: Raising volumetric water content to 65% increased conductivity at +20 °C
    from 0.28 to 0.41 W m⁻¹ K⁻¹ in block I and from 0.23 to 0.50 W m⁻¹ K⁻¹ in block
    II.
  snapshot_sha256: a5bb394f43da2147e9170df87f943511adbd6070765a80457cb763d82be60c1d
  accessed_at: '2026-12-18T16:05:11.022830Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.coldregions.2007.08.002
  locator: Table 2, surface samples I and II at −12 °C, p. 410
  summary: At −12 °C the corresponding conductivities rose from 0.67 to 1.48 W m⁻¹
    K⁻¹ in block I and from 0.43 to 1.49 W m⁻¹ K⁻¹ in block II. Both saturated blocks
    conducted more heat per unit thermal gradient when frozen.
  snapshot_sha256: a5bb394f43da2147e9170df87f943511adbd6070765a80457cb763d82be60c1d
  accessed_at: '2026-12-18T16:05:11.022830Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.coldregions.2007.08.002
  locator: Methods §4 and Results §7
  summary: A separate frost-heave assay on surface peat kept the upper face at −3
    °C and the lower face at +1.5 °C. The authors assessed four-day displacement,
    rate, heave ratio and segregation potential.
  snapshot_sha256: a5bb394f43da2147e9170df87f943511adbd6070765a80457cb763d82be60c1d
  accessed_at: '2026-12-18T16:05:11.022830Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1016/j.coldregions.2007.08.002
  locator: Abstract and Results §7, surface peat, p. 413
  summary: Under the imposed temperature gradient the authors observed no frost heave
    and no ice lenses within the tested surface peat.
  snapshot_sha256: a5bb394f43da2147e9170df87f943511adbd6070765a80457cb763d82be60c1d
  accessed_at: '2026-12-18T16:05:11.022830Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/palsa__47f5bccc.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/vaisjeaggi-surface-palsa-peat-water-and-thermal-conductivity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/vaisjeaggi-surface-palsa-peat-water-and-thermal-conductivity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/vaisjeaggi-surface-palsa-peat-water-and-thermal-conductivity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water content, freezing and heat transport in Vaisjeäggi surface palsa peat
  outcome: supported
  summary: The authors selected two winter surface blocks of sedge peat from a palsa
    at Vaisjeäggi mire in Utsjoki, Finland. Block I spanned 0–9 cm and block II spanned
    0–10 cm. A thermal needle probe measured both blocks at +20 °C and −12 °C. Table
    2 gives water content by volume in the unfrozen state. The lower water contents
    were 44% for I and 56% for II. Both saturated blocks held 65%. Raising volumetric
    water content to 65% increased conductivity at +20 °C from 0.28 to 0.41 W m⁻¹
    K⁻¹ in block I and from 0.23 to 0.50 W m⁻¹ K⁻¹ in block II. At −12 °C the corresponding
    conductivities rose from 0.67 to 1.48 W m⁻¹ K⁻¹ in block I and from 0.43 to 1.49
    W m⁻¹ K⁻¹ in block II. Both saturated blocks conducted more heat per unit thermal
    gradient when frozen. A separate frost-heave assay on surface peat kept the upper
    face at −3 °C and the lower face at +1.5 °C. The authors assessed four-day displacement,
    rate, heave ratio and segregation potential. Under the imposed temperature gradient
    the authors observed no frost heave and no ice lenses within the tested surface
    peat.
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: vaisjeaggi-surface-palsa-peat-water-and-thermal-conductivity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Two surface peat specimens conducted heat more readily when wetted and frozen
  description: The authors selected two winter surface blocks of sedge peat from a
    palsa at Vaisjeäggi mire in Utsjoki, Finland. Block I spanned 0–9 cm and block
    II spanned 0–10 cm. A thermal needle probe measured both blocks at +20 °C and
    −12 °C. Table 2 gives water content by volume in the unfrozen state. The lower
    water contents were 44% for I and 56% for II. Both saturated blocks held 65%.
    Raising volumetric water content to 65% increased conductivity at +20 °C from
    0.28 to 0.41 W m⁻¹ K⁻¹ in block I and from 0.23 to 0.50 W m⁻¹ K⁻¹ in block II.
    At −12 °C the corresponding conductivities rose from 0.67 to 1.48 W m⁻¹ K⁻¹ in
    block I and from 0.43 to 1.49 W m⁻¹ K⁻¹ in block II. Both saturated blocks conducted
    more heat per unit thermal gradient when frozen. A separate frost-heave assay
    on surface peat kept the upper face at −3 °C and the lower face at +1.5 °C. The
    authors assessed four-day displacement, rate, heave ratio and segregation potential.
    Under the imposed temperature gradient the authors observed no frost heave and
    no ice lenses within the tested surface peat.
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
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the thermal conductivity contrasts and frost-heave observations
    in laboratory specimens of surface palsa peat from Vaisjeäggi.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the two surface intervals separately from the deep cores.
  - Verify the eight entries at −12 and +20 °C in Table 2 and their units.
  - Verify the frost-heave conditions and observed outcome, preserving the three previous
    graphs.
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
limitations:
- The heat-transport comparisons use two blocks from one palsa mire. Repeated temperatures
  and water contents are within-block measurements.
- Water contents in Table 2 are volumetric on an unfrozen basis. The 79% water content
  in the field description uses total mass.
- The frost-heave assay reports an outcome for surface peat. It gives no block-specific
  estimates or landscape heave rate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T025329Z-stordalen-peat-palsa-litter-carbon-dioxide-units
  relationship: follows_up
```
