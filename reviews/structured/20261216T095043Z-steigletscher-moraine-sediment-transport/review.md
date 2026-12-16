# Simulated rainfall generated overland flow and exported sediment from plots on Swiss moraines

- Review: 20261216T095043Z-steigletscher-moraine-sediment-transport
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T09:47:44.114941Z
- Finished UTC: 2026-12-16T09:50:43.322428Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On a footslope of the 1990 Steigletscher moraine, successive simulated rainfall events produced 1.4–3.6 mm of runoff and 1–46 g of exported sediment. Across experiments on both moraines, sediment yield and total overland flow covaried.

## Scope And Provenance

Maier, Lustenberger and van Meerveld studied five bounded plots on the 1860 and 1990 moraines below the Steigletscher in the Swiss Alps in 2018. They applied three successive rainfall treatments at each plot, measuring rainfall, overland flow and sediment leaving the downslope plot boundary.

Selection: The native record denotes a glacial debris landform. Both instrumented ridges were explicitly mapped and dated as moraines. Its single GOLD organism attestation provides no site or process evidence for these experiments.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000177 | data/habitats/terrestrial/moraine.yaml | generated | moraine |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000177 | The native validation passed. |
| overlay | passed | True | ENVO:00000177 | The native validation passed. |
| strict | passed | True | ENVO:00000177 | The native validation passed. |

## Scientific And Domain Assessments

### Field runoff and sediment export from experimentally wetted plots on two glacial moraines

evidence: supported. Targets: ENVO:00000177.

Maier, Lustenberger and van Meerveld studied five bounded plots on the 1860 and 1990 moraines below the Steigletscher in the Swiss Alps in 2018. They applied three successive rainfall treatments at each plot, measuring rainfall, overland flow and sediment leaving the downslope plot boundary. Table 2, plot 1990L at the foot of the younger moraine. The three treatments delivered total rainfall depths of 19, 30 and 32 mm at mean intensities of 15, 37 and 48 mm/h. The experiments ran in that order. Water collected as surface runoff amounted to 1.4, 3.1 and 3.6 mm, respectively. At 1990L, total sediment recovered at the outlet was 1, 28 and 46 g in the three successive rainfall experiments. The other footslope plot, 1990H, yielded 0, 6 and 15 g. Its overland-flow totals were similar across treatments (1.9, 1.6 and 1.8 mm). Table 2 gives event totals; Figure 6 also shows the amounts per unit of applied rainfall. Figure 7b and Results section 4.2. Across the fifteen experiments on the five plots, total overland flow and total sediment yield were positively associated (Spearman correlation 0.81, P = 0.0007). Some experiments had no detectable outlet flow or sediment yield. The plot comparison is distinct from the fluorescent particles imaged on the slope. The plots differed in slope position, rock cover, vegetation and other surface properties. Rainfall amount, intensity, duration and treatment order varied together. Neither the two moraine dates nor rainfall intensity alone explains all differences in sediment yield.

## Findings

### F1: Rainfall experiments directly measure the mobilization of sediment on two Swiss moraine landforms

minor / open / confirmed; issue key: steigletscher-moraine-sediment-transport.

Maier, Lustenberger and van Meerveld studied five bounded plots on the 1860 and 1990 moraines below the Steigletscher in the Swiss Alps in 2018. They applied three successive rainfall treatments at each plot, measuring rainfall, overland flow and sediment leaving the downslope plot boundary. Table 2, plot 1990L at the foot of the younger moraine. The three treatments delivered total rainfall depths of 19, 30 and 32 mm at mean intensities of 15, 37 and 48 mm/h. The experiments ran in that order. Water collected as surface runoff amounted to 1.4, 3.1 and 3.6 mm, respectively. At 1990L, total sediment recovered at the outlet was 1, 28 and 46 g in the three successive rainfall experiments. The other footslope plot, 1990H, yielded 0, 6 and 15 g. Its overland-flow totals were similar across treatments (1.9, 1.6 and 1.8 mm). Table 2 gives event totals; Figure 6 also shows the amounts per unit of applied rainfall. Figure 7b and Results section 4.2. Across the fifteen experiments on the five plots, total overland flow and total sediment yield were positively associated (Spearman correlation 0.81, P = 0.0007). Some experiments had no detectable outlet flow or sediment yield. The plot comparison is distinct from the fluorescent particles imaged on the slope. The plots differed in slope position, rock cover, vegetation and other surface properties. Rainfall amount, intensity, duration and treatment order varied together. Neither the two moraine dates nor rainfall intensity alone explains all differences in sediment yield.

## Recommended Actions And Acceptance Checks

### ACT1

Add the experimentally observed runoff and sediment yields from the Swiss moraines, together with the reported event-level association.

- Verify positions, measured intensities, applied amounts, runoff and sediment yields against Table 2 and the reported relationship against Figure 7b.
- Keep the original Svalbard soil-incubation graph and the GOLD till/moraine membership.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/moraine.yaml; Native identity and source attestation | supports | The native record denotes a glacial debris landform. Both instrumented ridges were explicitly mapped and dated as moraines. Its single GOLD organism attestation provides no site or process evidence for these experiments. |
| E2 | https://doi.org/10.5194/hess-27-4609-2023; Site and experimental design in Sections 2 and 3. Results Section 4.2, Table 2 (plot values) and Figure 7b (across-experiment relationship). | supports | The authors report measured rainfall intensities, total surface runoff and sediment recoveries for all fifteen plot experiments. |

## Limits And Additional Notes

- The plots differed in slope position, rock cover, vegetation and other surface properties. Rainfall amount, intensity, duration and treatment order varied together. Neither the two moraine dates nor rainfall intensity alone explains all differences in sediment yield.
- Export from a bounded plot and displacement of individual particles within that plot are separate endpoints. These results do not estimate whole-moraine erosion rates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T095043Z-steigletscher-moraine-sediment-transport
kind: record
repository: CultureBotAI/HabitatMech
title: Simulated rainfall generated overland flow and exported sediment from plots
  on Swiss moraines
started_at: '2026-12-16T09:47:44.114941Z'
finished_at: '2026-12-16T09:50:43.322428Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher PDF and checked plot geometry, rainfall and
    event totals, the separate tracer measurements, and the nonmonotonic runoff in
    the higher-complexity footslope plot.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On a footslope of the 1990 Steigletscher moraine, successive simulated rainfall
  events produced 1.4–3.6 mm of runoff and 1–46 g of exported sediment. Across experiments
  on both moraines, sediment yield and total overland flow covaried.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/moraine.yaml
    sha256: 04f2d6819da5c3c992cc5c09804e51784df66916b55a36d9145fc94581c0bcb1
    role: target
  - path: reviews/structured/20261211T223954Z-moraine-parent-soil-component-response/review.yaml
    sha256: 786c6306a0a29468634cfdd7d5a93e3c85e525155ebde486e1ba24a49a38001a
    role: context
targets:
- target_id: ENVO:00000177
  label: moraine
  path: data/habitats/terrestrial/moraine.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/moraine.yaml
    role: Authoritative study graph
scope:
  description: Maier, Lustenberger and van Meerveld studied five bounded plots on
    the 1860 and 1990 moraines below the Steigletscher in the Swiss Alps in 2018.
    They applied three successive rainfall treatments at each plot, measuring rainfall,
    overland flow and sediment leaving the downslope plot boundary.
  selection: The native record denotes a glacial debris landform. Both instrumented
    ridges were explicitly mapped and dated as moraines. Its single GOLD organism
    attestation provides no site or process evidence for these experiments.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000177
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/moraine.yaml
  locator: Native identity and source attestation
  summary: The native record denotes a glacial debris landform. Both instrumented
    ridges were explicitly mapped and dated as moraines. Its single GOLD organism
    attestation provides no site or process evidence for these experiments.
  snapshot_sha256: 04f2d6819da5c3c992cc5c09804e51784df66916b55a36d9145fc94581c0bcb1
  accessed_at: '2026-12-16T09:50:43.322428Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/hess-27-4609-2023
  locator: Site and experimental design in Sections 2 and 3. Results Section 4.2,
    Table 2 (plot values) and Figure 7b (across-experiment relationship).
  summary: The authors report measured rainfall intensities, total surface runoff
    and sediment recoveries for all fifteen plot experiments.
  snapshot_sha256: ead3016ebada4c9cd4ae05e7c54630de85b97a6b6f73bf67a1eaaca389334960
  accessed_at: '2026-12-16T09:50:43.322428Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/moraine.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000177
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/steigletscher-moraine-sediment-transport/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000177
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/steigletscher-moraine-sediment-transport/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/steigletscher-moraine-sediment-transport/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000177
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field runoff and sediment export from experimentally wetted plots on two
    glacial moraines
  outcome: supported
  summary: Maier, Lustenberger and van Meerveld studied five bounded plots on the
    1860 and 1990 moraines below the Steigletscher in the Swiss Alps in 2018. They
    applied three successive rainfall treatments at each plot, measuring rainfall,
    overland flow and sediment leaving the downslope plot boundary. Table 2, plot
    1990L at the foot of the younger moraine. The three treatments delivered total
    rainfall depths of 19, 30 and 32 mm at mean intensities of 15, 37 and 48 mm/h.
    The experiments ran in that order. Water collected as surface runoff amounted
    to 1.4, 3.1 and 3.6 mm, respectively. At 1990L, total sediment recovered at the
    outlet was 1, 28 and 46 g in the three successive rainfall experiments. The other
    footslope plot, 1990H, yielded 0, 6 and 15 g. Its overland-flow totals were similar
    across treatments (1.9, 1.6 and 1.8 mm). Table 2 gives event totals; Figure 6
    also shows the amounts per unit of applied rainfall. Figure 7b and Results section
    4.2. Across the fifteen experiments on the five plots, total overland flow and
    total sediment yield were positively associated (Spearman correlation 0.81, P
    = 0.0007). Some experiments had no detectable outlet flow or sediment yield. The
    plot comparison is distinct from the fluorescent particles imaged on the slope.
    The plots differed in slope position, rock cover, vegetation and other surface
    properties. Rainfall amount, intensity, duration and treatment order varied together.
    Neither the two moraine dates nor rainfall intensity alone explains all differences
    in sediment yield.
  target_ids:
  - ENVO:00000177
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: steigletscher-moraine-sediment-transport
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Rainfall experiments directly measure the mobilization of sediment on two
    Swiss moraine landforms
  description: Maier, Lustenberger and van Meerveld studied five bounded plots on
    the 1860 and 1990 moraines below the Steigletscher in the Swiss Alps in 2018.
    They applied three successive rainfall treatments at each plot, measuring rainfall,
    overland flow and sediment leaving the downslope plot boundary. Table 2, plot
    1990L at the foot of the younger moraine. The three treatments delivered total
    rainfall depths of 19, 30 and 32 mm at mean intensities of 15, 37 and 48 mm/h.
    The experiments ran in that order. Water collected as surface runoff amounted
    to 1.4, 3.1 and 3.6 mm, respectively. At 1990L, total sediment recovered at the
    outlet was 1, 28 and 46 g in the three successive rainfall experiments. The other
    footslope plot, 1990H, yielded 0, 6 and 15 g. Its overland-flow totals were similar
    across treatments (1.9, 1.6 and 1.8 mm). Table 2 gives event totals; Figure 6
    also shows the amounts per unit of applied rainfall. Figure 7b and Results section
    4.2. Across the fifteen experiments on the five plots, total overland flow and
    total sediment yield were positively associated (Spearman correlation 0.81, P
    = 0.0007). Some experiments had no detectable outlet flow or sediment yield. The
    plot comparison is distinct from the fluorescent particles imaged on the slope.
    The plots differed in slope position, rock cover, vegetation and other surface
    properties. Rainfall amount, intensity, duration and treatment order varied together.
    Neither the two moraine dates nor rainfall intensity alone explains all differences
    in sediment yield.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:00000177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/moraine.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the experimentally observed runoff and sediment yields from the
    Swiss moraines, together with the reported event-level association.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify positions, measured intensities, applied amounts, runoff and sediment yields
    against Table 2 and the reported relationship against Figure 7b.
  - Keep the original Svalbard soil-incubation graph and the GOLD till/moraine membership.
  target_ids:
  - ENVO:00000177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/moraine.yaml
    role: Authoritative study graph
limitations:
- The plots differed in slope position, rock cover, vegetation and other surface properties.
  Rainfall amount, intensity, duration and treatment order varied together. Neither
  the two moraine dates nor rainfall intensity alone explains all differences in sediment
  yield.
- Export from a bounded plot and displacement of individual particles within that
  plot are separate endpoints. These results do not estimate whole-moraine erosion
  rates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T223954Z-moraine-parent-soil-component-response
  relationship: The prior review established a nutrient-amendment response of the
    soil component of one Arctic moraine. These Swiss measurements concern physical
    transport on the moraine landform.
```
