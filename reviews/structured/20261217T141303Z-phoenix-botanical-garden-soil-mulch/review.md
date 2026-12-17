# Organic mulch moderated summer soil temperatures in a Phoenix botanical garden

- Review: 20261217T141303Z-phoenix-botanical-garden-soil-mulch
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:11:40.375870Z
- Finished UTC: 2026-12-17T14:13:03.836672Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a randomized Arizona field experiment, soil beneath composted pine residue or shredded tree trimmings stayed cooler than bare soil or soil beneath decomposing granite. The soil-temperature contrast extended to 30 cm. Monthly shallow volumetric water content showed no significant difference by cover.

## Scope And Provenance

Singer and Martin’s Experiment 1 randomized mulches among fourteen 9 × 9 m plots of Rillito gravelly loam. Their companion poster locates these 14 plots at the Desert Botanical Gardens research site. The field soil was measured at depth, separately from the surface of the mulch.

Selection: The GOLD source identifies soil located within a botanical garden. The existing Amacker inoculum comparison and Craiova cover-crop soil measurements are retained. The Phoenix experiment uses independent plots, site and treatment. It does not establish the provenance of an original GOLD occurrence.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f2a761d43ef94bdbb331dec215d5821004492790.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d47196cd59 | data/habitats/terrestrial/botanical_garden_soil.yaml | generated | botanical garden soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d47196cd59 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d47196cd59 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d47196cd59 | The native validation passed. |

## Scientific And Domain Assessments

### Field soil temperature at two depths and shallow water content

evidence: supported. Targets: habitatmech:GOLD.d47196cd59.

At 5 cm depth in the randomized plots, mean bare-soil temperatures exceeded 40 °C for about 12 hours of the August 2004 daily cycle and 9 hours in July 2005. Soil beneath granite exceeded 40 °C for about 10 and 9 hours, respectively. Neither organic cover exceeded 40 °C in those mean cycles (Experiment 1 Results and Fig. 2). Bare soil reached about 54 °C around 16:00 in August. At 30 cm in the same plots, the authors reported soil beneath decomposing granite or bare soil was about 8–10 °C warmer than under either composted ponderosa pine residue or tree trimmings during the selected summer cycles. The organic-cover means were roughly 28–32 °C with little diurnal change (Fig. 2 and Experiment 1 Results). Monthly readings in the upper 5 cm showed no significant effect of mulch type on volumetric soil water content during Experiment 1. The authors report a site mean of about 20% in March 2005, following a wet winter, and about 6% in the hot, dry summer months. Those two seasonal values are aggregated across covers. The paper supplies no moisture means by treatment and no exact P value.

## Findings

### F1: Organic mulch moderated summer soil temperatures in a Phoenix botanical garden

minor / open / confirmed; issue key: phoenix-botanical-garden-soil-mulch.

In a randomized Arizona field experiment, soil beneath composted pine residue or shredded tree trimmings stayed cooler than bare soil or soil beneath decomposing granite. The soil-temperature contrast extended to 30 cm. Monthly shallow volumetric water content showed no significant difference by cover.

## Recommended Actions And Acceptance Checks

### ACT1

Add the three field soil observations from the Phoenix surface-mulch trial.

- Keep the original soil graphs and history unchanged.
- Identify the garden soil, assigned plot numbers and genuine treatment comparators.
- Retain the shallow water-content null and keep the separate experiments out of the graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/botanical_garden_soil.yaml; Definition, GOLD source and both existing graphs | supports | The GOLD source identifies soil located within a botanical garden. The existing Amacker inoculum comparison and Craiova cover-crop soil measurements are retained. The Phoenix experiment uses independent plots, site and treatment. It does not establish the provenance of an original GOLD occurrence. |
| E2 | DOI:10.48044/jauf.2008.031; Experiment 1 Methods and Results, pp. 230–234 | supports | Singer and Martin’s Experiment 1 randomized mulches among fourteen 9 × 9 m plots of Rillito gravelly loam. Their companion poster locates these 14 plots at the Desert Botanical Gardens research site. The field soil was measured at depth, separately from the surface of the mulch. At 5 cm depth in the randomized plots, mean bare-soil temperatures exceeded 40 °C for about 12 hours of the August 2004 daily cycle and 9 hours in July 2005. Soil beneath granite exceeded 40 °C for about 10 and 9 hours, respectively. Neither organic cover exceeded 40 °C in those mean cycles (Experiment 1 Results and Fig. 2). Bare soil reached about 54 °C around 16:00 in August. |
| E3 | DOI:10.48044/jauf.2008.031; Figure 2 and written depth descriptions | supports | At 30 cm in the same plots, the authors reported soil beneath decomposing granite or bare soil was about 8–10 °C warmer than under either composted ponderosa pine residue or tree trimmings during the selected summer cycles. The organic-cover means were roughly 28–32 °C with little diurnal change (Fig. 2 and Experiment 1 Results). Monthly readings in the upper 5 cm showed no significant effect of mulch type on volumetric soil water content during Experiment 1. The authors report a site mean of about 20% in March 2005, following a wet winter, and about 6% in the hot, dry summer months. Those two seasonal values are aggregated across covers. The paper supplies no moisture means by treatment and no exact P value. |
| E4 | https://globalfutures.asu.edu/caplter/wp-content/uploads/sites/33/2024/07/Singer_Martin.pdf; Original investigators’ poster, Materials and Methods | supports | The poster identifies the Desert Botanical Gardens study site, April 2004 start, 14 plots and three mulch treatments with a bare comparison. Its other turf plots were at a separate site. |
| E5 | reviews/structured/20261215T215006Z-craiova-botanical-garden-soil/review.yaml; Craiova site-specific source review | supports | The GOLD source identifies soil located within a botanical garden. The existing Amacker inoculum comparison and Craiova cover-crop soil measurements are retained. The Phoenix experiment uses independent plots, site and treatment. It does not establish the provenance of an original GOLD occurrence. |

## Limits And Additional Notes

- Singer and Martin’s Experiment 1 randomized mulches among fourteen 9 × 9 m plots of Rillito gravelly loam. Their companion poster locates these 14 plots at the Desert Botanical Gardens research site. The field soil was measured at depth, separately from the surface of the mulch.
- The GOLD source identifies soil located within a botanical garden. The existing Amacker inoculum comparison and Craiova cover-crop soil measurements are retained. The Phoenix experiment uses independent plots, site and treatment. It does not establish the provenance of an original GOLD occurrence.
- The researchers assigned four plots to each of the three mulches and two to bare soil. Sensors recorded soil temperature every two hours from January 2004. Mulches were installed in April 2004. Figure 2 shows mean daily patterns for two summer months after installation. The experiment does not report a quantified change from the January baseline for these endpoints.
- Figure 2’s caption gives n=4 and ±SE. The Methods explicitly specify only two bare plots. The caption and Results also differ in their assignment of the two middle panels. Depth-specific numerical contrasts follow the written Results. The paper reports no separate pairwise P for the stated 8–10 °C difference.
- Greenhouse mulch thermal conductivity, surface infrared temperature and the separate evaporation experiment in containers at Mesa are distinct from the field soil measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T141303Z-phoenix-botanical-garden-soil-mulch
kind: record
repository: CultureBotAI/HabitatMech
title: Organic mulch moderated summer soil temperatures in a Phoenix botanical garden
started_at: '2026-12-17T14:11:40.375870Z'
finished_at: '2026-12-17T14:13:03.836672Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the original field Methods, Results and figure with
    the same investigators’ poster identifying the garden. A second reader checked
    allocation, soil depths, temperature series and water-content null.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a randomized Arizona field experiment, soil beneath composted pine residue
  or shredded tree trimmings stayed cooler than bare soil or soil beneath decomposing
  granite. The soil-temperature contrast extended to 30 cm. Monthly shallow volumetric
  water content showed no significant difference by cover.
source:
  git_revision: f2a761d43ef94bdbb331dec215d5821004492790
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/botanical_garden_soil.yaml
    sha256: 871bd7b2c26a222b289b85c0593c512a3f077e58cb0795f494b178ede6e80924
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261215T215006Z-craiova-botanical-garden-soil/review.yaml
    sha256: 02ace31c067c91bdc6066d6a38e0fb1a5f7e9eea3cce538347f68933e2437dba
    role: context
targets:
- target_id: habitatmech:GOLD.d47196cd59
  label: botanical garden soil
  path: data/habitats/terrestrial/botanical_garden_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Authoritative study graph
scope:
  description: Singer and Martin’s Experiment 1 randomized mulches among fourteen
    9 × 9 m plots of Rillito gravelly loam. Their companion poster locates these 14
    plots at the Desert Botanical Gardens research site. The field soil was measured
    at depth, separately from the surface of the mulch.
  selection: The GOLD source identifies soil located within a botanical garden. The
    existing Amacker inoculum comparison and Craiova cover-crop soil measurements
    are retained. The Phoenix experiment uses independent plots, site and treatment.
    It does not establish the provenance of an original GOLD occurrence.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d47196cd59
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/botanical_garden_soil.yaml
  locator: Definition, GOLD source and both existing graphs
  summary: The GOLD source identifies soil located within a botanical garden. The
    existing Amacker inoculum comparison and Craiova cover-crop soil measurements
    are retained. The Phoenix experiment uses independent plots, site and treatment.
    It does not establish the provenance of an original GOLD occurrence.
  snapshot_sha256: 871bd7b2c26a222b289b85c0593c512a3f077e58cb0795f494b178ede6e80924
  accessed_at: '2026-12-17T14:13:03.836672Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.48044/jauf.2008.031
  locator: Experiment 1 Methods and Results, pp. 230–234
  summary: Singer and Martin’s Experiment 1 randomized mulches among fourteen 9 ×
    9 m plots of Rillito gravelly loam. Their companion poster locates these 14 plots
    at the Desert Botanical Gardens research site. The field soil was measured at
    depth, separately from the surface of the mulch. At 5 cm depth in the randomized
    plots, mean bare-soil temperatures exceeded 40 °C for about 12 hours of the August
    2004 daily cycle and 9 hours in July 2005. Soil beneath granite exceeded 40 °C
    for about 10 and 9 hours, respectively. Neither organic cover exceeded 40 °C in
    those mean cycles (Experiment 1 Results and Fig. 2). Bare soil reached about 54
    °C around 16:00 in August.
  snapshot_sha256: a6776ac584fc3c7175cd98d5b16612c67cb8fc8771facdef805ede595d149924
  accessed_at: '2026-12-17T14:13:03.836672Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.48044/jauf.2008.031
  locator: Figure 2 and written depth descriptions
  summary: At 30 cm in the same plots, the authors reported soil beneath decomposing
    granite or bare soil was about 8–10 °C warmer than under either composted ponderosa
    pine residue or tree trimmings during the selected summer cycles. The organic-cover
    means were roughly 28–32 °C with little diurnal change (Fig. 2 and Experiment
    1 Results). Monthly readings in the upper 5 cm showed no significant effect of
    mulch type on volumetric soil water content during Experiment 1. The authors report
    a site mean of about 20% in March 2005, following a wet winter, and about 6% in
    the hot, dry summer months. Those two seasonal values are aggregated across covers.
    The paper supplies no moisture means by treatment and no exact P value.
  snapshot_sha256: 5c1ba09064043767ec1796dae753a88f440b15f757633961258b81741eeabbfc
  accessed_at: '2026-12-17T14:13:03.836672Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://globalfutures.asu.edu/caplter/wp-content/uploads/sites/33/2024/07/Singer_Martin.pdf
  locator: Original investigators’ poster, Materials and Methods
  summary: The poster identifies the Desert Botanical Gardens study site, April 2004
    start, 14 plots and three mulch treatments with a bare comparison. Its other turf
    plots were at a separate site.
  snapshot_sha256: 221a44b264056c1f6ef01037eeb31138b12b9d4019e8de352309f64a7d3ec9fd
  accessed_at: '2026-12-17T14:13:03.836672Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261215T215006Z-craiova-botanical-garden-soil/review.yaml
  locator: Craiova site-specific source review
  summary: The GOLD source identifies soil located within a botanical garden. The
    existing Amacker inoculum comparison and Craiova cover-crop soil measurements
    are retained. The Phoenix experiment uses independent plots, site and treatment.
    It does not establish the provenance of an original GOLD occurrence.
  snapshot_sha256: 02ace31c067c91bdc6066d6a38e0fb1a5f7e9eea3cce538347f68933e2437dba
  accessed_at: '2026-12-17T14:13:03.836672Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/botanical_garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/phoenix-botanical-garden-soil-mulch/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/phoenix-botanical-garden-soil-mulch/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/phoenix-botanical-garden-soil-mulch/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field soil temperature at two depths and shallow water content
  outcome: supported
  summary: At 5 cm depth in the randomized plots, mean bare-soil temperatures exceeded
    40 °C for about 12 hours of the August 2004 daily cycle and 9 hours in July 2005.
    Soil beneath granite exceeded 40 °C for about 10 and 9 hours, respectively. Neither
    organic cover exceeded 40 °C in those mean cycles (Experiment 1 Results and Fig.
    2). Bare soil reached about 54 °C around 16:00 in August. At 30 cm in the same
    plots, the authors reported soil beneath decomposing granite or bare soil was
    about 8–10 °C warmer than under either composted ponderosa pine residue or tree
    trimmings during the selected summer cycles. The organic-cover means were roughly
    28–32 °C with little diurnal change (Fig. 2 and Experiment 1 Results). Monthly
    readings in the upper 5 cm showed no significant effect of mulch type on volumetric
    soil water content during Experiment 1. The authors report a site mean of about
    20% in March 2005, following a wet winter, and about 6% in the hot, dry summer
    months. Those two seasonal values are aggregated across covers. The paper supplies
    no moisture means by treatment and no exact P value.
  target_ids:
  - habitatmech:GOLD.d47196cd59
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: phoenix-botanical-garden-soil-mulch
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Organic mulch moderated summer soil temperatures in a Phoenix botanical garden
  description: In a randomized Arizona field experiment, soil beneath composted pine
    residue or shredded tree trimmings stayed cooler than bare soil or soil beneath
    decomposing granite. The soil-temperature contrast extended to 30 cm. Monthly
    shallow volumetric water content showed no significant difference by cover.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.d47196cd59
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the three field soil observations from the Phoenix surface-mulch
    trial.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the original soil graphs and history unchanged.
  - Identify the garden soil, assigned plot numbers and genuine treatment comparators.
  - Retain the shallow water-content null and keep the separate experiments out of
    the graph.
  target_ids:
  - habitatmech:GOLD.d47196cd59
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Authoritative study graph
limitations:
- Singer and Martin’s Experiment 1 randomized mulches among fourteen 9 × 9 m plots
  of Rillito gravelly loam. Their companion poster locates these 14 plots at the Desert
  Botanical Gardens research site. The field soil was measured at depth, separately
  from the surface of the mulch.
- The GOLD source identifies soil located within a botanical garden. The existing
  Amacker inoculum comparison and Craiova cover-crop soil measurements are retained.
  The Phoenix experiment uses independent plots, site and treatment. It does not establish
  the provenance of an original GOLD occurrence.
- The researchers assigned four plots to each of the three mulches and two to bare
  soil. Sensors recorded soil temperature every two hours from January 2004. Mulches
  were installed in April 2004. Figure 2 shows mean daily patterns for two summer
  months after installation. The experiment does not report a quantified change from
  the January baseline for these endpoints.
- Figure 2’s caption gives n=4 and ±SE. The Methods explicitly specify only two bare
  plots. The caption and Results also differ in their assignment of the two middle
  panels. Depth-specific numerical contrasts follow the written Results. The paper
  reports no separate pairwise P for the stated 8–10 °C difference.
- Greenhouse mulch thermal conductivity, surface infrared temperature and the separate
  evaporation experiment in containers at Mesa are distinct from the field soil measurements.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T215006Z-craiova-botanical-garden-soil
  relationship: Adds a separate randomized soil study. The earlier Craiova cover-crop
    study and Amacker inoculum comparison are retained.
```
