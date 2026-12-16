# Foot traffic and surface-soil penetration resistance at Tocil Wood

- Review: 20261216T174302Z-tocil-urban-forest-trampling
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T17:41:41.269907Z
- Finished UTC: 2026-12-16T17:43:02.431419Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The final journal article reports that 500 passes increased mean surface-soil penetration resistance by 1.4 kg cm⁻² immediately after trampling. The starting mean was 1.3 kg cm⁻². Two years later the 500-pass lanes still averaged 0.5 kg cm⁻² above untrampled controls. The Methods define the response as the mean resistance in trampled quadrats minus the mean in controls.

## Scope And Provenance

Assess the immediate and two-year physical soil response to the 500-pass treatment in the Tocil Wood bluebell stand.

Selection: GOLD places two classification nodes on Environmental &gt; Terrestrial &gt; Soil &gt; Urban forest. The frozen path lists zero organisms, studies and biosamples. The owner denotes soil in an urban woodland. The field site was Tocil Wood, a bluebell stand on Shifnall-series brown earth on the urban fringe of Coventry. The Warwickshire Wildlife Trust locates the wood within the University of Warwick campus.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.47755865da | data/habitats/terrestrial/urban_forest.yaml | generated | urban forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.47755865da | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.47755865da | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.47755865da | The native validation passed. |

## Scientific And Domain Assessments

### Randomized trampling and repeated soil resistance measurements

evidence: supported. Targets: habitatmech:GOLD.47755865da.

In April 1996 the investigators randomly assigned 0, 5, 25, 75, 200 or 500 walking passes to six lanes in each of four replicate sets within the Tocil Wood stand. Each 1.5 × 0.5 m lane contained two adjacent 30 × 50 cm sampling quadrats. A hand penetrometer provided five readings at random positions in each quadrat. The final journal article reports that 500 passes increased mean surface-soil penetration resistance by 1.4 kg cm⁻² immediately after trampling. The starting mean was 1.3 kg cm⁻². Two years later the 500-pass lanes still averaged 0.5 kg cm⁻² above untrampled controls. The Methods define the response as the mean resistance in trampled quadrats minus the mean in controls.

## Findings

### F1: Urban forest soil lacks the measured physical response to foot traffic at Tocil Wood

minor / open / confirmed; issue key: tocil-urban-forest-trampling.

The two existing graphs report a Baltimore nitrogen-tracer field study and a Florence amendment and respiration study. The missing outcome is the measured resistance of surface urban woodland soil to penetration after a randomized foot-traffic treatment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the immediate and two-year penetration-resistance contrasts for the 500-pass lanes and their untrampled controls at Tocil Wood.

- Preserve both existing studies, prior history and the resolved source-citation finding.
- Verify urban woodland position, soil identity, lane allocation, control calculation and both dated outcomes.
- Confirm native projection, schema, evidence and independent output readback.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/urban_forest.yaml; Native soil definition and GOLD source path | supports | GOLD places two classification nodes on Environmental &gt; Terrestrial &gt; Soil &gt; Urban forest. The frozen path lists zero organisms, studies and biosamples. The owner denotes soil in an urban woodland. The field site was Tocil Wood, a bluebell stand on Shifnall-series brown earth on the urban fringe of Coventry. The Warwickshire Wildlife Trust locates the wood within the University of Warwick campus. |
| E2 | reviews/structured/20261211T004851Z-urban-forest-soil-applied-field-graphs/review.yaml; Previous field graphs and resolved citation finding | supports | The two existing graphs report a Baltimore nitrogen-tracer field study and a Florence amendment and respiration study. The missing outcome is the measured resistance of surface urban woodland soil to penetration after a randomized foot-traffic treatment. |
| E3 | https://doi.org/10.1023/A:1025639828427; Littlemore and Barker, pp. 259–261 and 270–271, including Figure 5 | supports | In April 1996 the investigators randomly assigned 0, 5, 25, 75, 200 or 500 walking passes to six lanes in each of four replicate sets within the Tocil Wood stand. Each 1.5 × 0.5 m lane contained two adjacent 30 × 50 cm sampling quadrats. A hand penetrometer provided five readings at random positions in each quadrat. The final journal article reports that 500 passes increased mean surface-soil penetration resistance by 1.4 kg cm⁻² immediately after trampling. The starting mean was 1.3 kg cm⁻². Two years later the 500-pass lanes still averaged 0.5 kg cm⁻² above untrampled controls. The Methods define the response as the mean resistance in trampled quadrats minus the mean in controls. |
| E4 | https://www.academia.edu/78992582/The_ecological_response_of_forest_ground_flora_and_soils_to_experimental_trampling_in_British_urban_woodlands; Second reading of the final published Methods and soil results | supports | An independent reader checked the journal Methods and soil results for the Tocil stand, the randomized lane assignments, the treatment-minus-control calculation, and both dates for the 500-pass comparison. The one-year curve is a fitted model. |
| E5 | https://wrap.warwick.ac.uk/id/eprint/56202/; Littlemore dissertation, Chapter 3, §§3.2.4.1.4 and 3.3.5, pp. 133–134 | supports | Littlemore’s earlier dissertation, Chapter 3, §3.3.5, p. 133, gives the same immediate 1.4 kg cm⁻² increase but describes the two-year difference as 1.80 kg cm⁻². Its Figure 3.6 and the later journal paper distinguish a control-referenced difference from an absolute penetrometer reading. The graph uses the final journal article for both reported differences. The dissertation documents the same field trial. |

## Limits And Additional Notes

- Four replicate lanes per treatment were sampled in one woodland stand. The probe readings and repeated visits were subsamples. The paper gives neither a numerical penetration depth nor a 500-pass pairwise P value. The directly observed endpoint was penetrometer resistance. The one-year polynomial, bulk density, infiltration and visitor carrying capacity supply no additional measured endpoint for this comparison.
- Littlemore’s earlier dissertation, Chapter 3, §3.3.5, p. 133, gives the same immediate 1.4 kg cm⁻² increase but describes the two-year difference as 1.80 kg cm⁻². Its Figure 3.6 and the later journal paper distinguish a control-referenced difference from an absolute penetrometer reading. The graph uses the final journal article for both reported differences. The dissertation documents the same field trial.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T174302Z-tocil-urban-forest-trampling
kind: record
repository: CultureBotAI/HabitatMech
title: Foot traffic and surface-soil penetration resistance at Tocil Wood
started_at: '2026-12-16T17:41:41.269907Z'
finished_at: '2026-12-16T17:43:02.431419Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: An independent reader checked the journal Methods and soil results
    for the Tocil stand, the randomized lane assignments, the treatment-minus-control
    calculation, and both dates for the 500-pass comparison. The one-year curve is
    a fitted model.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The final journal article reports that 500 passes increased mean surface-soil
  penetration resistance by 1.4 kg cm⁻² immediately after trampling. The starting
  mean was 1.3 kg cm⁻². Two years later the 500-pass lanes still averaged 0.5 kg cm⁻²
  above untrampled controls. The Methods define the response as the mean resistance
  in trampled quadrats minus the mean in controls.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/urban_forest.yaml
    sha256: 86dd7d2cff2d5b5f2ae28700626ca7df998ceada4f0553362df63a58b1249c5f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T003317Z-urban-forest-soil-field-audit/review.yaml
    sha256: 503f176dca2f340eb848e8ce14350e41ac6e4d2bc51fe9ebb3a5fb712948f097
    role: context
  - path: reviews/structured/20261211T004851Z-urban-forest-soil-applied-field-graphs/review.yaml
    sha256: 16b47d19e9bde27f67069ed26cf7173c18949c7f66c5ac6fd4d0ef9d112dd5a8
    role: context
targets:
- target_id: habitatmech:GOLD.47755865da
  label: urban forest soil
  path: data/habitats/terrestrial/urban_forest.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/urban_forest.yaml
    role: Authoritative study graph
scope:
  description: Assess the immediate and two-year physical soil response to the 500-pass
    treatment in the Tocil Wood bluebell stand.
  selection: GOLD places two classification nodes on Environmental > Terrestrial >
    Soil > Urban forest. The frozen path lists zero organisms, studies and biosamples.
    The owner denotes soil in an urban woodland. The field site was Tocil Wood, a
    bluebell stand on Shifnall-series brown earth on the urban fringe of Coventry.
    The Warwickshire Wildlife Trust locates the wood within the University of Warwick
    campus.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.47755865da
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/urban_forest.yaml
  locator: Native soil definition and GOLD source path
  summary: GOLD places two classification nodes on Environmental > Terrestrial > Soil
    > Urban forest. The frozen path lists zero organisms, studies and biosamples.
    The owner denotes soil in an urban woodland. The field site was Tocil Wood, a
    bluebell stand on Shifnall-series brown earth on the urban fringe of Coventry.
    The Warwickshire Wildlife Trust locates the wood within the University of Warwick
    campus.
  snapshot_sha256: 86dd7d2cff2d5b5f2ae28700626ca7df998ceada4f0553362df63a58b1249c5f
  accessed_at: '2026-12-16T17:43:02.431419Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261211T004851Z-urban-forest-soil-applied-field-graphs/review.yaml
  locator: Previous field graphs and resolved citation finding
  summary: The two existing graphs report a Baltimore nitrogen-tracer field study
    and a Florence amendment and respiration study. The missing outcome is the measured
    resistance of surface urban woodland soil to penetration after a randomized foot-traffic
    treatment.
  snapshot_sha256: 16b47d19e9bde27f67069ed26cf7173c18949c7f66c5ac6fd4d0ef9d112dd5a8
  accessed_at: '2026-12-16T17:43:02.431419Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1023/A:1025639828427
  locator: Littlemore and Barker, pp. 259–261 and 270–271, including Figure 5
  summary: In April 1996 the investigators randomly assigned 0, 5, 25, 75, 200 or
    500 walking passes to six lanes in each of four replicate sets within the Tocil
    Wood stand. Each 1.5 × 0.5 m lane contained two adjacent 30 × 50 cm sampling quadrats.
    A hand penetrometer provided five readings at random positions in each quadrat.
    The final journal article reports that 500 passes increased mean surface-soil
    penetration resistance by 1.4 kg cm⁻² immediately after trampling. The starting
    mean was 1.3 kg cm⁻². Two years later the 500-pass lanes still averaged 0.5 kg
    cm⁻² above untrampled controls. The Methods define the response as the mean resistance
    in trampled quadrats minus the mean in controls.
  snapshot_sha256: d9e9c7b393b6785fb42697168a15b4ec62197884f59af45eee659a12bf8723a5
  accessed_at: '2026-12-16T17:43:02.431419Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.academia.edu/78992582/The_ecological_response_of_forest_ground_flora_and_soils_to_experimental_trampling_in_British_urban_woodlands
  locator: Second reading of the final published Methods and soil results
  summary: An independent reader checked the journal Methods and soil results for
    the Tocil stand, the randomized lane assignments, the treatment-minus-control
    calculation, and both dates for the 500-pass comparison. The one-year curve is
    a fitted model.
  snapshot_sha256: 1d9c2a830861c96e499d068cae40906d0899b39f01768dbb3e4951644a0dd747
  accessed_at: '2026-12-16T17:43:02.431419Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://wrap.warwick.ac.uk/id/eprint/56202/
  locator: Littlemore dissertation, Chapter 3, §§3.2.4.1.4 and 3.3.5, pp. 133–134
  summary: Littlemore’s earlier dissertation, Chapter 3, §3.3.5, p. 133, gives the
    same immediate 1.4 kg cm⁻² increase but describes the two-year difference as 1.80
    kg cm⁻². Its Figure 3.6 and the later journal paper distinguish a control-referenced
    difference from an absolute penetrometer reading. The graph uses the final journal
    article for both reported differences. The dissertation documents the same field
    trial.
  snapshot_sha256: 4f4a7be290dea85f471a7a93cd665eda645b98e21bb75a7a0e49659336cecdec
  accessed_at: '2026-12-16T17:43:02.431419Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/urban_forest.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.47755865da
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/tocil-urban-forest-trampling/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.47755865da
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/tocil-urban-forest-trampling/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/tocil-urban-forest-trampling/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.47755865da
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Randomized trampling and repeated soil resistance measurements
  outcome: supported
  summary: In April 1996 the investigators randomly assigned 0, 5, 25, 75, 200 or
    500 walking passes to six lanes in each of four replicate sets within the Tocil
    Wood stand. Each 1.5 × 0.5 m lane contained two adjacent 30 × 50 cm sampling quadrats.
    A hand penetrometer provided five readings at random positions in each quadrat.
    The final journal article reports that 500 passes increased mean surface-soil
    penetration resistance by 1.4 kg cm⁻² immediately after trampling. The starting
    mean was 1.3 kg cm⁻². Two years later the 500-pass lanes still averaged 0.5 kg
    cm⁻² above untrampled controls. The Methods define the response as the mean resistance
    in trampled quadrats minus the mean in controls.
  target_ids:
  - habitatmech:GOLD.47755865da
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: tocil-urban-forest-trampling
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Urban forest soil lacks the measured physical response to foot traffic at
    Tocil Wood
  description: The two existing graphs report a Baltimore nitrogen-tracer field study
    and a Florence amendment and respiration study. The missing outcome is the measured
    resistance of surface urban woodland soil to penetration after a randomized foot-traffic
    treatment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.47755865da
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/urban_forest.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the immediate and two-year penetration-resistance contrasts for
    the 500-pass lanes and their untrampled controls at Tocil Wood.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both existing studies, prior history and the resolved source-citation
    finding.
  - Verify urban woodland position, soil identity, lane allocation, control calculation
    and both dated outcomes.
  - Confirm native projection, schema, evidence and independent output readback.
  target_ids:
  - habitatmech:GOLD.47755865da
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/urban_forest.yaml
    role: Authoritative study graph
limitations:
- Four replicate lanes per treatment were sampled in one woodland stand. The probe
  readings and repeated visits were subsamples. The paper gives neither a numerical
  penetration depth nor a 500-pass pairwise P value. The directly observed endpoint
  was penetrometer resistance. The one-year polynomial, bulk density, infiltration
  and visitor carrying capacity supply no additional measured endpoint for this comparison.
- Littlemore’s earlier dissertation, Chapter 3, §3.3.5, p. 133, gives the same immediate
  1.4 kg cm⁻² increase but describes the two-year difference as 1.80 kg cm⁻². Its
  Figure 3.6 and the later journal paper distinguish a control-referenced difference
  from an absolute penetrometer reading. The graph uses the final journal article
  for both reported differences. The dissertation documents the same field trial.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T004851Z-urban-forest-soil-applied-field-graphs
  relationship: The previous review verified the nitrogen and amendment studies and
    resolved the legacy source-citation issue.
```
