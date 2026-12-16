# Water repellency of oil-contaminated Tabasco marsh clay after outdoor weathering

- Review: 20261216T135623Z-tabasco-crude-oil-clay-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:52:36.651137Z
- Finished UTC: 2026-12-16T13:56:23.449082Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 18 months in outdoor cells, unfertilized marsh clay initially dosed with heavy crude had longer water-drop penetration times and higher ethanol-drop molarity than clay dosed with the same mass of medium crude. Both outcomes were measured on dry soil.

## Scope And Provenance

Unfertilized outdoor treatment cells containing oil-dosed clay-textured marsh soil collected in Tabasco, Mexico.

Selection: The native GOLD path denotes oil-contaminated clay soil. The source provides a measured clay particle-size fraction and an imposed oil dose in a natural soil. The experiment exemplifies the class independently of the GOLD observations.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1987807a0b | data/habitats/terrestrial/oil_contaminated_clay_soil.yaml | generated | oil-contaminated clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1987807a0b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1987807a0b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1987807a0b | The native validation passed. |

## Scientific And Domain Assessments

### Crude oil grade and wettability of a clay-textured marsh soil

evidence: supported. Targets: habitatmech:GOLD.1987807a0b.

The investigators collected a Tabasco marsh Gleysol (52.8% clay, 25.8% sand and 21.3% silt), added either medium or heavy crude at 20,000 mg/kg and maintained the soils in outdoor cells for 18 months. This comparison uses the unfertilized cells. In the final dry-sample tests, the water-drop penetration time was 89.04 s for heavy crude and 12.83 s for medium crude. The clean Gleysol at baseline had admitted a drop in under 5 s. After 18 months without added fertilizer, the ethanol molarity required in the drop test was 0.62 M for heavy crude and 0.00 M for medium crude.

## Findings

### F1: A measured clay-textured Gleysol supplies direct evidence on dry-soil wettability after oil exposure

minor / open / confirmed; issue key: tabasco-crude-oil-clay-soil.

The investigators collected a Tabasco marsh Gleysol (52.8% clay, 25.8% sand and 21.3% silt), added either medium or heavy crude at 20,000 mg/kg and maintained the soils in outdoor cells for 18 months. This comparison uses the unfertilized cells. In the final dry-sample tests, the water-drop penetration time was 89.04 s for heavy crude and 12.83 s for medium crude. The clean Gleysol at baseline had admitted a drop in under 5 s. After 18 months without added fertilizer, the ethanol molarity required in the drop test was 0.62 M for heavy crude and 0.00 M for medium crude.

## Recommended Actions And Acceptance Checks

### ACT1

Add the treatment comparison and the two final dry-soil wettability measurements to the oil-contaminated clay soil record.

- Verify the clay percentage and starting water-drop result in Supplementary Table S1.
- Compare the two unfertilized Gleysol rows in Table 5 and Supplementary Table S5. Check whether the measurement used dry soil.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_clay_soil.yaml; Native identity and source attestation | supports | The native GOLD path denotes oil-contaminated clay soil. The source provides a measured clay particle-size fraction and an imposed oil dose in a natural soil. The experiment exemplifies the class independently of the GOLD observations. |
| E2 | https://doi.org/10.3390/ijerph17093213; Methods, study soils and treatment cells. Results, Table 5 and critical-moisture discussion. | supports | The investigators collected a Tabasco marsh Gleysol (52.8% clay, 25.8% sand and 21.3% silt), added either medium or heavy crude at 20,000 mg/kg and maintained the soils in outdoor cells for 18 months. This comparison uses the unfertilized cells. In the final dry-sample tests, the water-drop penetration time was 89.04 s for heavy crude and 12.83 s for medium crude. The clean Gleysol at baseline had admitted a drop in under 5 s. After 18 months without added fertilizer, the ethanol molarity required in the drop test was 0.62 M for heavy crude and 0.00 M for medium crude. |
| E3 | https://doi.org/10.3390/ijerph17093213; Supplementary Tables S1 and S5. Gleysol texture and baseline drop tests, followed by 18-month unfertilized Gleysol rows. | supports | The investigators collected a Tabasco marsh Gleysol (52.8% clay, 25.8% sand and 21.3% silt), added either medium or heavy crude at 20,000 mg/kg and maintained the soils in outdoor cells for 18 months. This comparison uses the unfertilized cells. In the final dry-sample tests, the water-drop penetration time was 89.04 s for heavy crude and 12.83 s for medium crude. The clean Gleysol at baseline had admitted a drop in under 5 s. After 18 months without added fertilizer, the ethanol molarity required in the drop test was 0.62 M for heavy crude and 0.00 M for medium crude. |

## Limits And Additional Notes

- The experimental cells were outdoors. A standardized measurement on dry soil cannot establish repellency in a naturally moist marsh.
- The reported values compare treatment groups. The graph carries neither a significance estimate for this pair nor a claim about the biochemical cause.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T135623Z-tabasco-crude-oil-clay-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Water repellency of oil-contaminated Tabasco marsh clay after outdoor weathering
started_at: '2026-12-16T13:52:36.651137Z'
finished_at: '2026-12-16T13:56:23.449082Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary article and its publisher supplement, checking
    texture and baseline wettability by soil column, the treatment design, and both
    measurements for the unfertilized Gleysol at 18 months.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 18 months in outdoor cells, unfertilized marsh clay initially dosed
  with heavy crude had longer water-drop penetration times and higher ethanol-drop
  molarity than clay dosed with the same mass of medium crude. Both outcomes were
  measured on dry soil.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
    sha256: 114c041c30ceb97adc3f27b3a3600e6683a08d9ac159a8bd1da24ba145325763
    role: target
  - path: reviews/structured/20261211T162129Z-oil-clay-soil-amended-matrix-treatment/review.yaml
    sha256: 44d2261a62e244af0371e24ea16be3b3f873be184d2140a7ae6c0122021e6f75
    role: context
targets:
- target_id: habitatmech:GOLD.1987807a0b
  label: oil-contaminated clay soil
  path: data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_clay_soil.yaml
    role: Authoritative study graph
scope:
  description: Unfertilized outdoor treatment cells containing oil-dosed clay-textured
    marsh soil collected in Tabasco, Mexico.
  selection: The native GOLD path denotes oil-contaminated clay soil. The source provides
    a measured clay particle-size fraction and an imposed oil dose in a natural soil.
    The experiment exemplifies the class independently of the GOLD observations.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1987807a0b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path denotes oil-contaminated clay soil. The source provides
    a measured clay particle-size fraction and an imposed oil dose in a natural soil.
    The experiment exemplifies the class independently of the GOLD observations.
  snapshot_sha256: 114c041c30ceb97adc3f27b3a3600e6683a08d9ac159a8bd1da24ba145325763
  accessed_at: '2026-12-16T13:56:23.449082Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph17093213
  locator: Methods, study soils and treatment cells. Results, Table 5 and critical-moisture
    discussion.
  summary: The investigators collected a Tabasco marsh Gleysol (52.8% clay, 25.8%
    sand and 21.3% silt), added either medium or heavy crude at 20,000 mg/kg and maintained
    the soils in outdoor cells for 18 months. This comparison uses the unfertilized
    cells. In the final dry-sample tests, the water-drop penetration time was 89.04
    s for heavy crude and 12.83 s for medium crude. The clean Gleysol at baseline
    had admitted a drop in under 5 s. After 18 months without added fertilizer, the
    ethanol molarity required in the drop test was 0.62 M for heavy crude and 0.00
    M for medium crude.
  snapshot_sha256: c36e2401a5df0243d41eb59a17f7bd9a4d03833260c0f903e29194839572010d
  accessed_at: '2026-12-16T13:56:23.449082Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph17093213
  locator: Supplementary Tables S1 and S5. Gleysol texture and baseline drop tests,
    followed by 18-month unfertilized Gleysol rows.
  summary: The investigators collected a Tabasco marsh Gleysol (52.8% clay, 25.8%
    sand and 21.3% silt), added either medium or heavy crude at 20,000 mg/kg and maintained
    the soils in outdoor cells for 18 months. This comparison uses the unfertilized
    cells. In the final dry-sample tests, the water-drop penetration time was 89.04
    s for heavy crude and 12.83 s for medium crude. The clean Gleysol at baseline
    had admitted a drop in under 5 s. After 18 months without added fertilizer, the
    ethanol molarity required in the drop test was 0.62 M for heavy crude and 0.00
    M for medium crude.
  snapshot_sha256: 9d9beb1b2e91000c4a6bf76555f537a45a24e2a0e86cd777108846cf824a63a1
  accessed_at: '2026-12-16T13:56:23.449082Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oil_contaminated_clay_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1987807a0b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/tabasco-crude-oil-clay-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1987807a0b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/tabasco-crude-oil-clay-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/tabasco-crude-oil-clay-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1987807a0b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Crude oil grade and wettability of a clay-textured marsh soil
  outcome: supported
  summary: The investigators collected a Tabasco marsh Gleysol (52.8% clay, 25.8%
    sand and 21.3% silt), added either medium or heavy crude at 20,000 mg/kg and maintained
    the soils in outdoor cells for 18 months. This comparison uses the unfertilized
    cells. In the final dry-sample tests, the water-drop penetration time was 89.04
    s for heavy crude and 12.83 s for medium crude. The clean Gleysol at baseline
    had admitted a drop in under 5 s. After 18 months without added fertilizer, the
    ethanol molarity required in the drop test was 0.62 M for heavy crude and 0.00
    M for medium crude.
  target_ids:
  - habitatmech:GOLD.1987807a0b
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: tabasco-crude-oil-clay-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A measured clay-textured Gleysol supplies direct evidence on dry-soil wettability
    after oil exposure
  description: The investigators collected a Tabasco marsh Gleysol (52.8% clay, 25.8%
    sand and 21.3% silt), added either medium or heavy crude at 20,000 mg/kg and maintained
    the soils in outdoor cells for 18 months. This comparison uses the unfertilized
    cells. In the final dry-sample tests, the water-drop penetration time was 89.04
    s for heavy crude and 12.83 s for medium crude. The clean Gleysol at baseline
    had admitted a drop in under 5 s. After 18 months without added fertilizer, the
    ethanol molarity required in the drop test was 0.62 M for heavy crude and 0.00
    M for medium crude.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.1987807a0b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_clay_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the treatment comparison and the two final dry-soil wettability
    measurements to the oil-contaminated clay soil record.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the clay percentage and starting water-drop result in Supplementary Table
    S1.
  - Compare the two unfertilized Gleysol rows in Table 5 and Supplementary Table S5.
    Check whether the measurement used dry soil.
  target_ids:
  - habitatmech:GOLD.1987807a0b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_clay_soil.yaml
    role: Authoritative study graph
limitations:
- The experimental cells were outdoors. A standardized measurement on dry soil cannot
  establish repellency in a naturally moist marsh.
- The reported values compare treatment groups. The graph carries neither a significance
  estimate for this pair nor a claim about the biochemical cause.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T162129Z-oil-clay-soil-amended-matrix-treatment
  relationship: The earlier Karamay study concerned a treatment on a mixture of oily
    clay, sandy soil and dung. The Tabasco measurements concern oil-dosed natural
    clay soil kept in outdoor cells.
```
