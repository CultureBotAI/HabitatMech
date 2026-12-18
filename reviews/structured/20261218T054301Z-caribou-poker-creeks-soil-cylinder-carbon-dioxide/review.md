# Review actual cylinder counts and cumulative CO₂–C from Caribou–Poker Creeks soil

- Review: 20261218T054301Z-caribou-poker-creeks-soil-cylinder-carbon-dioxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T05:41:34.581218Z
- Finished UTC: 2026-12-18T05:43:01.656680Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At 25 °C and 90% water-filled pore space, mean integrated CO₂–C was 708.88 µg per cylinder with 1% inlet oxygen and 1,299.28 with 20% oxygen (four cylinders each). The Figure 1 box medians reconstructed from the same data were 727.99 and 1,277.05 µg. At 25 °C and 15% water-filled pore space, mean integrated release in the same oxygen order was 355.40 and 529.72 µg. These are two within-moisture contrasts.

## Scope And Provenance

Sierra et al. used homogenized A-horizon soil from a black spruce forest at Caribou–Poker Creeks Research Watershed, Alaska. Each laboratory cylinder received 450 g of prepared soil. The experiment crossed two temperatures, four levels of water-filled pore space and two inlet oxygen concentrations. Two climate chambers provided the two temperatures. The authors describe four cylinders per combination. Their IncubationsAll.csv contains four distinct cylinders for each of 15 combinations and three for 35 °C, 90% water-filled pore space and 20% oxygen, totaling 63 cylinders. Each selected 25 °C group contributed four. The paper does not report independent replication of the field catchment, temperature chambers or gas manifolds.

Selection: The frozen drainage-basin bulk-soil path is represented by homogenized A-horizon soil collected from the Caribou–Poker Creeks Research Watershed.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3803ca49c8794b09c722d5fb5d9c2259d132717b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.48845e371f | data/habitats/terrestrial/bulk_soil__792eb6de.yaml | generated | drainage basin bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.48845e371f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.48845e371f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.48845e371f | The native validation passed. |

## Scientific And Domain Assessments

### Oxygen contrasts at matched moisture levels in a watershed-soil incubation

graph: concern. Targets: habitatmech:GOLD.48845e371f.

Sierra et al. used homogenized A-horizon soil from a black spruce forest at Caribou–Poker Creeks Research Watershed, Alaska. Each laboratory cylinder received 450 g of prepared soil. The experiment crossed two temperatures, four levels of water-filled pore space and two inlet oxygen concentrations. Two climate chambers provided the two temperatures. The authors describe four cylinders per combination. Their IncubationsAll.csv contains four distinct cylinders for each of 15 combinations and three for 35 °C, 90% water-filled pore space and 20% oxygen, totaling 63 cylinders. Each selected 25 °C group contributed four. The paper does not report independent replication of the field catchment, temperature chambers or gas manifolds. Outlet-minus-inlet CO₂ concentrations and air flow provided flux estimates for each cylinder. Eighteen visits were scheduled on odd-numbered days from 1 through 35. The archive contains 1,097 numerical rates and 37 missing values across 1,134 scheduled observations. For Figure 1 the investigators fitted a cubic spline to each cylinder’s available rates and integrated it from day 1 through day 35. The figure labels the result in µg CO₂–C per cylinder. Both the profile integration and the site of soil collection matter when interpreting this amount.

## Findings

### F1: The graph generalized four replicates to every treatment and gave no archive-backed contrast or measurement interval

minor / open / confirmed; issue key: caribou-poker-creeks-soil-cylinder-carbon-dioxide.

Sierra et al. used homogenized A-horizon soil from a black spruce forest at Caribou–Poker Creeks Research Watershed, Alaska. Each laboratory cylinder received 450 g of prepared soil. The experiment crossed two temperatures, four levels of water-filled pore space and two inlet oxygen concentrations. Two climate chambers provided the two temperatures. The authors describe four cylinders per combination. Their IncubationsAll.csv contains four distinct cylinders for each of 15 combinations and three for 35 °C, 90% water-filled pore space and 20% oxygen, totaling 63 cylinders. Each selected 25 °C group contributed four. The paper does not report independent replication of the field catchment, temperature chambers or gas manifolds. Outlet-minus-inlet CO₂ concentrations and air flow provided flux estimates for each cylinder. Eighteen visits were scheduled on odd-numbered days from 1 through 35. The archive contains 1,097 numerical rates and 37 missing values across 1,134 scheduled observations. For Figure 1 the investigators fitted a cubic spline to each cylinder’s available rates and integrated it from day 1 through day 35. The figure labels the result in µg CO₂–C per cylinder. Both the profile integration and the site of soil collection matter when interpreting this amount.

## Recommended Actions And Acceptance Checks

### ACT1

Record the actual 63 cylinders, the three-cylinder cell, the interpolation interval and the oxygen means and medians for matched soil water conditions.

- Check the treatment identity of the three-cylinder cell against all 63 archived column IDs.
- Reproduce the two 25 °C contrasts from the authors’ original measured time series.
- Preserve the prior Falls Brook and Fernow studies and source history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.5194/bg-14-703-2017; Sections 2.1–2.2 and Results, pp. 704–705 | supports | Sierra et al. used homogenized A-horizon soil from a black spruce forest at Caribou–Poker Creeks Research Watershed, Alaska. Each laboratory cylinder received 450 g of prepared soil. The experiment crossed two temperatures, four levels of water-filled pore space and two inlet oxygen concentrations. Two climate chambers provided the two temperatures. The authors describe four cylinders per combination. Their IncubationsAll.csv contains four distinct cylinders for each of 15 combinations and three for 35 °C, 90% water-filled pore space and 20% oxygen, totaling 63 cylinders. Each selected 25 °C group contributed four. The paper does not report independent replication of the field catchment, temperature chambers or gas manifolds. Outlet-minus-inlet CO₂ concentrations and air flow provided flux estimates for each cylinder. Eighteen visits were scheduled on odd-numbered days from 1 through 35. The archive contains 1,097 numerical rates and 37 missing values across 1,134 scheduled observations. For Figure 1 the investigators fitted a cubic spline to each cylinder’s available rates and integrated it from day 1 through day 35. The figure labels the result in µg CO₂–C per cylinder. Both the profile integration and the site of soil collection matter when interpreting this amount. |
| E2 | DOI:10.5194/bg-14-703-2017; Figure 1 on p. 705, 25 °C, 15 and 90% WFPS | supports | At 25 °C and 90% water-filled pore space, mean integrated CO₂–C was 708.88 µg per cylinder with 1% inlet oxygen and 1,299.28 with 20% oxygen (four cylinders each). The Figure 1 box medians reconstructed from the same data were 727.99 and 1,277.05 µg. At 25 °C and 15% water-filled pore space, mean integrated release in the same oxygen order was 355.40 and 529.72 µg. These are two within-moisture contrasts. The study reports P &lt; 0.001 for the moisture-by-oxygen interaction. The archived analysis treats moisture as a numeric predictor. Its three-way temperature-by-moisture-by-oxygen term gives P = 0.0505. Neither test provides a pair-specific P value for the 25 °C comparisons. |
| E3 | DOI:10.5194/bg-14-703-2017-supplement; IncubationsAll.csv, all 1,134 scheduled observations, and TWO_reproducibility.R, spline fitting and integration block | supports | Sierra et al. used homogenized A-horizon soil from a black spruce forest at Caribou–Poker Creeks Research Watershed, Alaska. Each laboratory cylinder received 450 g of prepared soil. The experiment crossed two temperatures, four levels of water-filled pore space and two inlet oxygen concentrations. Two climate chambers provided the two temperatures. The authors describe four cylinders per combination. Their IncubationsAll.csv contains four distinct cylinders for each of 15 combinations and three for 35 °C, 90% water-filled pore space and 20% oxygen, totaling 63 cylinders. Each selected 25 °C group contributed four. The paper does not report independent replication of the field catchment, temperature chambers or gas manifolds. At 25 °C and 90% water-filled pore space, mean integrated CO₂–C was 708.88 µg per cylinder with 1% inlet oxygen and 1,299.28 with 20% oxygen (four cylinders each). The Figure 1 box medians reconstructed from the same data were 727.99 and 1,277.05 µg. At 25 °C and 15% water-filled pore space, mean integrated release in the same oxygen order was 355.40 and 529.72 µg. These are two within-moisture contrasts. |

## Limits And Additional Notes

- Outlet-minus-inlet CO₂ concentrations and air flow provided flux estimates for each cylinder. Eighteen visits were scheduled on odd-numbered days from 1 through 35. The archive contains 1,097 numerical rates and 37 missing values across 1,134 scheduled observations. For Figure 1 the investigators fitted a cubic spline to each cylinder’s available rates and integrated it from day 1 through day 35. The figure labels the result in µg CO₂–C per cylinder. Both the profile integration and the site of soil collection matter when interpreting this amount.
- The study reports P &lt; 0.001 for the moisture-by-oxygen interaction. The archived analysis treats moisture as a numeric predictor. Its three-way temperature-by-moisture-by-oxygen term gives P = 0.0505. Neither test provides a pair-specific P value for the 25 °C comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T054301Z-caribou-poker-creeks-soil-cylinder-carbon-dioxide
kind: record
repository: CultureBotAI/HabitatMech
title: Review actual cylinder counts and cumulative CO₂–C from Caribou–Poker Creeks
  soil
started_at: '2026-12-18T05:41:34.581218Z'
finished_at: '2026-12-18T05:43:01.656680Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Reproduced the original Fig. 1 column integrals from IncubationsAll.csv
    using the investigators’ R calculation. Checked per-cell counts, actual observations,
    missing values, units and the study-wide statistical tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At 25 °C and 90% water-filled pore space, mean integrated CO₂–C was 708.88
  µg per cylinder with 1% inlet oxygen and 1,299.28 with 20% oxygen (four cylinders
  each). The Figure 1 box medians reconstructed from the same data were 727.99 and
  1,277.05 µg. At 25 °C and 15% water-filled pore space, mean integrated release in
  the same oxygen order was 355.40 and 529.72 µg. These are two within-moisture contrasts.
source:
  git_revision: 3803ca49c8794b09c722d5fb5d9c2259d132717b
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__792eb6de.yaml
    sha256: 7d63f04860699d1b18e27411734a9e62f1d80282abd525d183b699e683134048
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/bulk_soil__792eb6de.yaml
    sha256: d86a714cc9b50e36f3cdcfaf9e180965cdd4b6dc9611079ee37f8b3d58aa124b
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261217T172058Z-fernow-bulk-mineral-soil-enzyme-activities/review.yaml
    sha256: 1bab3c32104425ecdbb414c011b1e13ebfe57f0b0132fa49d7ff8a2c0a9d235a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.48845e371f
  label: drainage basin bulk soil
  path: data/habitats/terrestrial/bulk_soil__792eb6de.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__792eb6de.yaml
    role: Authoritative study graph
scope:
  description: Sierra et al. used homogenized A-horizon soil from a black spruce forest
    at Caribou–Poker Creeks Research Watershed, Alaska. Each laboratory cylinder received
    450 g of prepared soil. The experiment crossed two temperatures, four levels of
    water-filled pore space and two inlet oxygen concentrations. Two climate chambers
    provided the two temperatures. The authors describe four cylinders per combination.
    Their IncubationsAll.csv contains four distinct cylinders for each of 15 combinations
    and three for 35 °C, 90% water-filled pore space and 20% oxygen, totaling 63 cylinders.
    Each selected 25 °C group contributed four. The paper does not report independent
    replication of the field catchment, temperature chambers or gas manifolds.
  selection: The frozen drainage-basin bulk-soil path is represented by homogenized
    A-horizon soil collected from the Caribou–Poker Creeks Research Watershed.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.48845e371f
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.5194/bg-14-703-2017
  locator: Sections 2.1–2.2 and Results, pp. 704–705
  summary: Sierra et al. used homogenized A-horizon soil from a black spruce forest
    at Caribou–Poker Creeks Research Watershed, Alaska. Each laboratory cylinder received
    450 g of prepared soil. The experiment crossed two temperatures, four levels of
    water-filled pore space and two inlet oxygen concentrations. Two climate chambers
    provided the two temperatures. The authors describe four cylinders per combination.
    Their IncubationsAll.csv contains four distinct cylinders for each of 15 combinations
    and three for 35 °C, 90% water-filled pore space and 20% oxygen, totaling 63 cylinders.
    Each selected 25 °C group contributed four. The paper does not report independent
    replication of the field catchment, temperature chambers or gas manifolds. Outlet-minus-inlet
    CO₂ concentrations and air flow provided flux estimates for each cylinder. Eighteen
    visits were scheduled on odd-numbered days from 1 through 35. The archive contains
    1,097 numerical rates and 37 missing values across 1,134 scheduled observations.
    For Figure 1 the investigators fitted a cubic spline to each cylinder’s available
    rates and integrated it from day 1 through day 35. The figure labels the result
    in µg CO₂–C per cylinder. Both the profile integration and the site of soil collection
    matter when interpreting this amount.
  snapshot_sha256: b12d6d0ea96941759b23b37757adfd764c9f03b2ac0fc22a2a6cfe015ae59eca
  accessed_at: '2026-12-18T05:43:01.656680Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.5194/bg-14-703-2017
  locator: Figure 1 on p. 705, 25 °C, 15 and 90% WFPS
  summary: At 25 °C and 90% water-filled pore space, mean integrated CO₂–C was 708.88
    µg per cylinder with 1% inlet oxygen and 1,299.28 with 20% oxygen (four cylinders
    each). The Figure 1 box medians reconstructed from the same data were 727.99 and
    1,277.05 µg. At 25 °C and 15% water-filled pore space, mean integrated release
    in the same oxygen order was 355.40 and 529.72 µg. These are two within-moisture
    contrasts. The study reports P < 0.001 for the moisture-by-oxygen interaction.
    The archived analysis treats moisture as a numeric predictor. Its three-way temperature-by-moisture-by-oxygen
    term gives P = 0.0505. Neither test provides a pair-specific P value for the 25
    °C comparisons.
  snapshot_sha256: d021d519ea7a3940298430f962031ba89b033b8f5b17383158a25452b7aef85f
  accessed_at: '2026-12-18T05:43:01.656680Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.5194/bg-14-703-2017-supplement
  locator: IncubationsAll.csv, all 1,134 scheduled observations, and TWO_reproducibility.R,
    spline fitting and integration block
  summary: Sierra et al. used homogenized A-horizon soil from a black spruce forest
    at Caribou–Poker Creeks Research Watershed, Alaska. Each laboratory cylinder received
    450 g of prepared soil. The experiment crossed two temperatures, four levels of
    water-filled pore space and two inlet oxygen concentrations. Two climate chambers
    provided the two temperatures. The authors describe four cylinders per combination.
    Their IncubationsAll.csv contains four distinct cylinders for each of 15 combinations
    and three for 35 °C, 90% water-filled pore space and 20% oxygen, totaling 63 cylinders.
    Each selected 25 °C group contributed four. The paper does not report independent
    replication of the field catchment, temperature chambers or gas manifolds. At
    25 °C and 90% water-filled pore space, mean integrated CO₂–C was 708.88 µg per
    cylinder with 1% inlet oxygen and 1,299.28 with 20% oxygen (four cylinders each).
    The Figure 1 box medians reconstructed from the same data were 727.99 and 1,277.05
    µg. At 25 °C and 15% water-filled pore space, mean integrated release in the same
    oxygen order was 355.40 and 529.72 µg. These are two within-moisture contrasts.
  snapshot_sha256: 2e59751963fbd9a3af5d6c1fad6ce10c313cd6c6bcc2e9a95ca93aebd980ae74
  accessed_at: '2026-12-18T05:43:01.656680Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__792eb6de.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.48845e371f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/caribou-poker-creeks-soil-cylinder-carbon-dioxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.48845e371f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/caribou-poker-creeks-soil-cylinder-carbon-dioxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/caribou-poker-creeks-soil-cylinder-carbon-dioxide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.48845e371f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Oxygen contrasts at matched moisture levels in a watershed-soil incubation
  outcome: concern
  summary: Sierra et al. used homogenized A-horizon soil from a black spruce forest
    at Caribou–Poker Creeks Research Watershed, Alaska. Each laboratory cylinder received
    450 g of prepared soil. The experiment crossed two temperatures, four levels of
    water-filled pore space and two inlet oxygen concentrations. Two climate chambers
    provided the two temperatures. The authors describe four cylinders per combination.
    Their IncubationsAll.csv contains four distinct cylinders for each of 15 combinations
    and three for 35 °C, 90% water-filled pore space and 20% oxygen, totaling 63 cylinders.
    Each selected 25 °C group contributed four. The paper does not report independent
    replication of the field catchment, temperature chambers or gas manifolds. Outlet-minus-inlet
    CO₂ concentrations and air flow provided flux estimates for each cylinder. Eighteen
    visits were scheduled on odd-numbered days from 1 through 35. The archive contains
    1,097 numerical rates and 37 missing values across 1,134 scheduled observations.
    For Figure 1 the investigators fitted a cubic spline to each cylinder’s available
    rates and integrated it from day 1 through day 35. The figure labels the result
    in µg CO₂–C per cylinder. Both the profile integration and the site of soil collection
    matter when interpreting this amount.
  target_ids:
  - habitatmech:GOLD.48845e371f
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: caribou-poker-creeks-soil-cylinder-carbon-dioxide
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The graph generalized four replicates to every treatment and gave no archive-backed
    contrast or measurement interval
  description: Sierra et al. used homogenized A-horizon soil from a black spruce forest
    at Caribou–Poker Creeks Research Watershed, Alaska. Each laboratory cylinder received
    450 g of prepared soil. The experiment crossed two temperatures, four levels of
    water-filled pore space and two inlet oxygen concentrations. Two climate chambers
    provided the two temperatures. The authors describe four cylinders per combination.
    Their IncubationsAll.csv contains four distinct cylinders for each of 15 combinations
    and three for 35 °C, 90% water-filled pore space and 20% oxygen, totaling 63 cylinders.
    Each selected 25 °C group contributed four. The paper does not report independent
    replication of the field catchment, temperature chambers or gas manifolds. Outlet-minus-inlet
    CO₂ concentrations and air flow provided flux estimates for each cylinder. Eighteen
    visits were scheduled on odd-numbered days from 1 through 35. The archive contains
    1,097 numerical rates and 37 missing values across 1,134 scheduled observations.
    For Figure 1 the investigators fitted a cubic spline to each cylinder’s available
    rates and integrated it from day 1 through day 35. The figure labels the result
    in µg CO₂–C per cylinder. Both the profile integration and the site of soil collection
    matter when interpreting this amount.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.48845e371f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__792eb6de.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the actual 63 cylinders, the three-cylinder cell, the interpolation
    interval and the oxygen means and medians for matched soil water conditions.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the treatment identity of the three-cylinder cell against all 63 archived
    column IDs.
  - Reproduce the two 25 °C contrasts from the authors’ original measured time series.
  - Preserve the prior Falls Brook and Fernow studies and source history.
  target_ids:
  - habitatmech:GOLD.48845e371f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__792eb6de.yaml
    role: Authoritative study graph
limitations:
- Outlet-minus-inlet CO₂ concentrations and air flow provided flux estimates for each
  cylinder. Eighteen visits were scheduled on odd-numbered days from 1 through 35.
  The archive contains 1,097 numerical rates and 37 missing values across 1,134 scheduled
  observations. For Figure 1 the investigators fitted a cubic spline to each cylinder’s
  available rates and integrated it from day 1 through day 35. The figure labels the
  result in µg CO₂–C per cylinder. Both the profile integration and the site of soil
  collection matter when interpreting this amount.
- The study reports P < 0.001 for the moisture-by-oxygen interaction. The archived
  analysis treats moisture as a numeric predictor. Its three-way temperature-by-moisture-by-oxygen
  term gives P = 0.0505. Neither test provides a pair-specific P value for the 25
  °C comparisons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T172058Z-fernow-bulk-mineral-soil-enzyme-activities
  relationship: Preserves the field studies at Falls Brook and at Fernow and the prior
    review of the Sierra experiment.
```
