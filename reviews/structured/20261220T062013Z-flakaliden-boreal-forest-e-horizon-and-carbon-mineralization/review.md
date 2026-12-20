# Flakaliden boreal E-horizon lipid abundance and laboratory carbon mineralization

- Review: 20261220T062013Z-flakaliden-boreal-forest-e-horizon-and-carbon-mineralization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T06:19:04.851440Z
- Finished UTC: 2026-12-20T06:20:13.409065Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Long-term field warming, nutrient fertigation and their combination each reduced the E-horizon total phospholipid fatty acid pool relative to irrigation alone. In the two field-unwarmed arms, laboratory carbon mineralization per gram of organic C was lower with prior fertigation at 2 and 5 °C. Table 1 detected no treatment difference at a common 15 °C.

## Scope And Provenance

Standing microbial lipid abundance in boreal E-horizon soil and CO₂-C release from the same treatment soils assayed at common laboratory temperatures.

Selection: Coucheney et al. separately sampled the upper 10 cm of the eluvial mineral E horizon of a boreal Norway spruce Haplic Podzol at Flakaliden, Sweden, in September 2009. Two field plots per treatment supplied three cores each. The control received irrigation. The other plots received growing-season warming, complete nutrient fertigation or both, with irrigation throughout.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8e5056a27ddcfa35842bb80a4e509554fd4f4fae.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7bbfe1f8d2 | data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml | generated | boreal forest soil E horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |

## Scientific And Domain Assessments

### How did field warming and nutrient fertigation affect lipid markers and carbon mineralization in the sampled E horizon?

evidence: supported. Targets: habitatmech:GOLD.7bbfe1f8d2.

Long-term field warming, nutrient fertigation and their combination each reduced the E-horizon total phospholipid fatty acid pool relative to irrigation alone. In the two field-unwarmed arms, laboratory carbon mineralization per gram of organic C was lower with prior fertigation at 2 and 5 °C. Table 1 detected no treatment difference at a common 15 °C.

## Findings

### F1: The boreal E-horizon record lacks the Flakaliden field-treatment measurements.

minor / open / confirmed; issue key: flakaliden-boreal-forest-e-horizon-and-carbon-mineralization.

The four existing studies cover a different isolate experiment, exposure of a mineral surface, marker and hydrolysis measurements near added minerals, and phosphate sorption. Coucheney et al. measured standing lipid abundance and laboratory CO₂-C release in an explicitly sampled boreal E horizon.

## Recommended Actions And Acceptance Checks

### ACT1

Add the controlled field-treatment lipid marker and subsequent E-horizon carbon mineralization comparisons.

- Verify the E horizon, two field replicates, three nested cores and the irrigated control.
- Keep field treatments separate from incubation temperatures and distinguish soil organic C from whole-soil mass.
- Keep the table-specific 15 °C null, Fig. 2B low-temperature contrasts and Fig. 4B marker pool in the sampled E horizon.
- Preserve the full four-graph predecessor and all older curation events.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml; Native boreal forest E-horizon identity, GOLD source path and four prior studies | supports | Standing microbial lipid abundance in boreal E-horizon soil and CO₂-C release from the same treatment soils assayed at common laboratory temperatures. |
| E2 | https://doi.org/10.1002/ece3.895; Methods, Experimental site and Soil sampling and organic matter analysis, September 2009 E-horizon cores | supports | Coucheney et al. separately sampled the upper 10 cm of the eluvial mineral E horizon of a boreal Norway spruce Haplic Podzol at Flakaliden, Sweden, in September 2009. Two field plots per treatment supplied three cores each. The control received irrigation. The other plots received growing-season warming, complete nutrient fertigation or both, with irrigation throughout. |
| E3 | https://doi.org/10.1002/ece3.895; Fig. 4B, total PLFA bars (WI, FI, WFI) and horizontal irrigation-only reference, Methods and Soil microbial community Results | supports | Figure 4B shows total phospholipid fatty acid abundance in the E horizon at approximately 0.52, 0.41 and 0.46 times the irrigation-only value under field warming, complete nutrient fertigation and their combination, respectively. Each contrast with irrigation alone is marked P &lt; 0.05. The extracted lipid pool serves as a microbial biomass marker. Two field plots per treatment supplied three cores each. |
| E4 | https://doi.org/10.1002/ece3.895; Fig. 2B, E horizon, coupled with Short-term incubation experiments and C mineralization and Statistical analysis | supports | Figure 2B compares E-horizon soil from the two field-unwarmed arms. After ten days of incubation, the nutrient-fertigated soil had lower CO₂-C per gram of soil organic C than the irrigation-only soil at 2 and 5 °C (P &lt; 0.05 at each). The comparisons at 10 and 15 °C have no significance marks. The authors used soil-free blanks. Fine roots smaller than 4 mm remained in the soil, and the assay did not partition the sources of CO₂. |
| E5 | https://doi.org/10.1002/ece3.895; Table 1, E horizon laboratory CO₂-C column at 15 °C, treatment letters, and Fig. 2B for the separately plotted heights | supports | At a common laboratory temperature of 15 °C, Table 1 gives E-horizon means of 689, 745, 653 and 764 µg CO₂-C per g soil organic C in the ten-day assay for irrigated, warmed-irrigated, nutrient-fertigated and combined plots, respectively. All four means share Tukey group a. Each mean pools three cores from each of two field plots. Figure 2B plots the two field-unwarmed means at different heights. The values here follow Table 1. |

## Limits And Additional Notes

- One forest supplied two field replicate plots per treatment. Three cores within each plot contributed to the reported six-sample summaries.
- The ten-day CO₂ assay retained fine roots. It does not apportion microbial respiration, identify a responsible taxon or quantify field surface flux. Figure 4B measures a standing lipid pool.
- Figure 2B uses CO₂-C per g soil C. The Results separately describe a 19% increase with fertilization on a per-g-soil basis. The values depend on their denominator.
- The 15 °C heights in Figure 2B differ from the corresponding Table 1 means. Table 1 calls its parentheses SD whereas Statistical analysis says tables and figures use SE, so only the table means and grouping are used.
- Table 2 Q₁₀ values are fitted laboratory temperature sensitivities. The study does not test lipid abundance as a mediator of the CO₂ difference.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T062013Z-flakaliden-boreal-forest-e-horizon-and-carbon-mineralization
kind: record
repository: CultureBotAI/HabitatMech
title: Flakaliden boreal E-horizon lipid abundance and laboratory carbon mineralization
started_at: '2026-12-20T06:19:04.851440Z'
finished_at: '2026-12-20T06:20:13.409065Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original scientific article, Figures 2B and 4B and
    Table 1. Checked the sample hierarchy and treatment structure against the original
    and an independent quantitative reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Long-term field warming, nutrient fertigation and their combination each
  reduced the E-horizon total phospholipid fatty acid pool relative to irrigation
  alone. In the two field-unwarmed arms, laboratory carbon mineralization per gram
  of organic C was lower with prior fertigation at 2 and 5 °C. Table 1 detected no
  treatment difference at a common 15 °C.
source:
  git_revision: 8e5056a27ddcfa35842bb80a4e509554fd4f4fae
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
    sha256: 9f2e474643e025659f605e0d23f57ee1b4e91b28bd9540e079fbd86ffca5227d
    role: target
  - path: reviews/structured/20261218T120310Z-ruovesi-boreal-e-horizon-phosphate-loading/review.yaml
    sha256: d8cb683939276302c9fc96ac52e8c4d74ef1caed64ce71a1bc83519ef4d92011
    role: context
targets:
- target_id: habitatmech:GOLD.7bbfe1f8d2
  label: boreal forest soil E horizon
  path: data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
scope:
  description: Standing microbial lipid abundance in boreal E-horizon soil and CO₂-C
    release from the same treatment soils assayed at common laboratory temperatures.
  selection: Coucheney et al. separately sampled the upper 10 cm of the eluvial mineral
    E horizon of a boreal Norway spruce Haplic Podzol at Flakaliden, Sweden, in September
    2009. Two field plots per treatment supplied three cores each. The control received
    irrigation. The other plots received growing-season warming, complete nutrient
    fertigation or both, with irrigation throughout.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
  locator: Native boreal forest E-horizon identity, GOLD source path and four prior
    studies
  summary: Standing microbial lipid abundance in boreal E-horizon soil and CO₂-C release
    from the same treatment soils assayed at common laboratory temperatures.
  snapshot_sha256: 9f2e474643e025659f605e0d23f57ee1b4e91b28bd9540e079fbd86ffca5227d
  accessed_at: '2026-12-20T06:20:13.409065Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/ece3.895
  locator: Methods, Experimental site and Soil sampling and organic matter analysis,
    September 2009 E-horizon cores
  summary: Coucheney et al. separately sampled the upper 10 cm of the eluvial mineral
    E horizon of a boreal Norway spruce Haplic Podzol at Flakaliden, Sweden, in September
    2009. Two field plots per treatment supplied three cores each. The control received
    irrigation. The other plots received growing-season warming, complete nutrient
    fertigation or both, with irrigation throughout.
  snapshot_sha256: cf69c881aa4f5d07c08fdb9b9a24904ba262b524d26a49e05e8a158a820e7864
  accessed_at: '2026-12-20T06:20:13.409065Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/ece3.895
  locator: Fig. 4B, total PLFA bars (WI, FI, WFI) and horizontal irrigation-only reference,
    Methods and Soil microbial community Results
  summary: Figure 4B shows total phospholipid fatty acid abundance in the E horizon
    at approximately 0.52, 0.41 and 0.46 times the irrigation-only value under field
    warming, complete nutrient fertigation and their combination, respectively. Each
    contrast with irrigation alone is marked P < 0.05. The extracted lipid pool serves
    as a microbial biomass marker. Two field plots per treatment supplied three cores
    each.
  snapshot_sha256: cf69c881aa4f5d07c08fdb9b9a24904ba262b524d26a49e05e8a158a820e7864
  accessed_at: '2026-12-20T06:20:13.409065Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/ece3.895
  locator: Fig. 2B, E horizon, coupled with Short-term incubation experiments and
    C mineralization and Statistical analysis
  summary: Figure 2B compares E-horizon soil from the two field-unwarmed arms. After
    ten days of incubation, the nutrient-fertigated soil had lower CO₂-C per gram
    of soil organic C than the irrigation-only soil at 2 and 5 °C (P < 0.05 at each).
    The comparisons at 10 and 15 °C have no significance marks. The authors used soil-free
    blanks. Fine roots smaller than 4 mm remained in the soil, and the assay did not
    partition the sources of CO₂.
  snapshot_sha256: cf69c881aa4f5d07c08fdb9b9a24904ba262b524d26a49e05e8a158a820e7864
  accessed_at: '2026-12-20T06:20:13.409065Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/ece3.895
  locator: Table 1, E horizon laboratory CO₂-C column at 15 °C, treatment letters,
    and Fig. 2B for the separately plotted heights
  summary: At a common laboratory temperature of 15 °C, Table 1 gives E-horizon means
    of 689, 745, 653 and 764 µg CO₂-C per g soil organic C in the ten-day assay for
    irrigated, warmed-irrigated, nutrient-fertigated and combined plots, respectively.
    All four means share Tukey group a. Each mean pools three cores from each of two
    field plots. Figure 2B plots the two field-unwarmed means at different heights.
    The values here follow Table 1.
  snapshot_sha256: cf69c881aa4f5d07c08fdb9b9a24904ba262b524d26a49e05e8a158a820e7864
  accessed_at: '2026-12-20T06:20:13.409065Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/flakaliden-boreal-forest-e-horizon-and-carbon-mineralization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/flakaliden-boreal-forest-e-horizon-and-carbon-mineralization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/flakaliden-boreal-forest-e-horizon-and-carbon-mineralization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did field warming and nutrient fertigation affect lipid markers and carbon
    mineralization in the sampled E horizon?
  outcome: supported
  summary: Long-term field warming, nutrient fertigation and their combination each
    reduced the E-horizon total phospholipid fatty acid pool relative to irrigation
    alone. In the two field-unwarmed arms, laboratory carbon mineralization per gram
    of organic C was lower with prior fertigation at 2 and 5 °C. Table 1 detected
    no treatment difference at a common 15 °C.
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: flakaliden-boreal-forest-e-horizon-and-carbon-mineralization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The boreal E-horizon record lacks the Flakaliden field-treatment measurements.
  description: The four existing studies cover a different isolate experiment, exposure
    of a mineral surface, marker and hydrolysis measurements near added minerals,
    and phosphate sorption. Coucheney et al. measured standing lipid abundance and
    laboratory CO₂-C release in an explicitly sampled boreal E horizon.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the controlled field-treatment lipid marker and subsequent E-horizon
    carbon mineralization comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the E horizon, two field replicates, three nested cores and the irrigated
    control.
  - Keep field treatments separate from incubation temperatures and distinguish soil
    organic C from whole-soil mass.
  - Keep the table-specific 15 °C null, Fig. 2B low-temperature contrasts and Fig.
    4B marker pool in the sampled E horizon.
  - Preserve the full four-graph predecessor and all older curation events.
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
limitations:
- One forest supplied two field replicate plots per treatment. Three cores within
  each plot contributed to the reported six-sample summaries.
- The ten-day CO₂ assay retained fine roots. It does not apportion microbial respiration,
  identify a responsible taxon or quantify field surface flux. Figure 4B measures
  a standing lipid pool.
- Figure 2B uses CO₂-C per g soil C. The Results separately describe a 19% increase
  with fertilization on a per-g-soil basis. The values depend on their denominator.
- The 15 °C heights in Figure 2B differ from the corresponding Table 1 means. Table
  1 calls its parentheses SD whereas Statistical analysis says tables and figures
  use SE, so only the table means and grouping are used.
- Table 2 Q₁₀ values are fitted laboratory temperature sensitivities. The study does
  not test lipid abundance as a mediator of the CO₂ difference.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T120310Z-ruovesi-boreal-e-horizon-phosphate-loading
  relationship: follows_up
```
