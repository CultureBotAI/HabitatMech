# Review phosphate availability and microbial nutrient residence in botanical garden soil

- Review: 20261217T212705Z-bayreuth-botanical-garden-soil-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T21:25:45.617216Z
- Finished UTC: 2026-12-17T21:27:05.990701Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In incubated garden soil, the highest phosphate addition increased water-extractable inorganic phosphorus 4.6-fold relative to the control. Estimated phosphorus residence time declined from 39.0 to 18.1 days. Microbial biomass carbon and phosphorus and estimated carbon residence time showed no significant treatment effect.

## Scope And Provenance

Soil phosphate availability and whole-community biomass pools following a laboratory treatment of botanical garden soil.

Selection: Spohn and Widdig collected mineral soil from the A horizon of a mesic grassland within the University of Bayreuth Botanical Garden, Germany. They classified the soil as a Cambisol. The frozen GOLD path identifies botanical garden soil independently of this field study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 824fb4773f7f54c2c8f0d8a794398bf49646894a.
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

### Phosphate availability and microbial nutrient residence in Bayreuth botanical garden soil

evidence: supported. Targets: habitatmech:GOLD.d47196cd59.

Spohn and Widdig collected mineral soil from the A horizon of a mesic grassland within the University of Bayreuth Botanical Garden, Germany. They classified the soil as a Cambisol. The frozen GOLD path identifies botanical garden soil independently of this field study. The laboratory experiment used root-removed field soil in 15 bottles. Each of five phosphate additions (0, 20, 40, 60 or 80 µg P per g dry soil) had three bottles. After 19 days, subsamples from each bottle supplied separate 24 h phosphorus and carbon tracer assays. The bottles are the experimental units. The source gives one field location. The mean water-extractable inorganic P concentration at the highest phosphate addition was 4.6 times the control mean. Table 1 labels these two groups separately at P&lt;0.05 (three bottles per level, means and SD). The published Results give the highest addition as 80 µg P per g soil. Treatment effects on soil microbial biomass carbon and phosphorus were nonsignificant across the five additions (P&gt;0.05, published Results and Table 1). The high-dose to control ratios of the displayed means were 1.18 for biomass C and 1.02 for biomass P. These biomass estimates came from fumigation and extraction. Mean phosphorus residence time estimated from phosphate tracer incorporation into microbial DNA decreased from 39.0 days in control soil to 18.1 days at the highest P addition (Fig. 1B, three bottles per level, P&lt;0.05). The authors used the DNA-derived estimate to represent the soil microbial biomass pool. Estimated carbon residence time showed no significant treatment effect (P&gt;0.05). The estimates depended on the proportion of water-extractable organic carbon assumed as available as the glucose tracer. Assuming 5%, 10% or 15% gave across-treatment means of 149.2, 74.6 or 49.7 days, respectively (Fig. 2 and Results). The publisher gives µg P per g soil for the highest addition. The author’s dissertation Table 1 labels the five additions and several soil pools in mg per g. The graph reports the published addition, dimensionless ratios from values measured on a common scale, and the calculated times in days. All treatments were applied to portions of soil from one field location. The field sampling design supplies no replicate gardens. Residence times depend on tracer incorporation, pool-size assumptions and extrapolation from DNA to microbial biomass. The carbon-availability scenarios describe alternative calculations for the same bottles.

## Findings

### F1: A laboratory phosphate experiment directly measures a nutrient response in botanical garden soil

minor / open / confirmed; issue key: bayreuth-botanical-garden-soil-phosphorus.

In incubated garden soil, the highest phosphate addition increased water-extractable inorganic phosphorus 4.6-fold relative to the control. Estimated phosphorus residence time declined from 39.0 to 18.1 days. Microbial biomass carbon and phosphorus and estimated carbon residence time showed no significant treatment effect.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Bayreuth botanical garden soil phosphate study, documenting measured pools and tracer-derived residence times.

- Preserve the three existing studies and the exact GOLD source.
- Retain three laboratory bottles per level and distinguish source soil from manipulated units.
- Preserve the reported null biomass and carbon-residence outcomes and identify the assumptions of the turnover calculations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.d47196cd59; GOLD botanical garden soil and three existing experimental graphs. | supports | Spohn and Widdig collected mineral soil from the A horizon of a mesic grassland within the University of Bayreuth Botanical Garden, Germany. They classified the soil as a Cambisol. The frozen GOLD path identifies botanical garden soil independently of this field study. |
| E2 | DOI:10.1016/j.soilbio.2017.05.017; Journal Methods and Study II §2.2.2. | supports | The laboratory experiment used root-removed field soil in 15 bottles. Each of five phosphate additions (0, 20, 40, 60 or 80 µg P per g dry soil) had three bottles. After 19 days, subsamples from each bottle supplied separate 24 h phosphorus and carbon tracer assays. The bottles are the experimental units. The source gives one field location. |
| E3 | DOI:10.1016/j.soilbio.2017.05.017; Table 1 and published Results. | supports | The mean water-extractable inorganic P concentration at the highest phosphate addition was 4.6 times the control mean. Table 1 labels these two groups separately at P&lt;0.05 (three bottles per level, means and SD). The published Results give the highest addition as 80 µg P per g soil. Treatment effects on soil microbial biomass carbon and phosphorus were nonsignificant across the five additions (P&gt;0.05, published Results and Table 1). The high-dose to control ratios of the displayed means were 1.18 for biomass C and 1.02 for biomass P. These biomass estimates came from fumigation and extraction. The publisher gives µg P per g soil for the highest addition. The author’s dissertation Table 1 labels the five additions and several soil pools in mg per g. The graph reports the published addition, dimensionless ratios from values measured on a common scale, and the calculated times in days. |
| E4 | DOI:10.1016/j.soilbio.2017.05.017; Figs. 1–2, legends, equations and Results. | supports | Mean phosphorus residence time estimated from phosphate tracer incorporation into microbial DNA decreased from 39.0 days in control soil to 18.1 days at the highest P addition (Fig. 1B, three bottles per level, P&lt;0.05). The authors used the DNA-derived estimate to represent the soil microbial biomass pool. Estimated carbon residence time showed no significant treatment effect (P&gt;0.05). The estimates depended on the proportion of water-extractable organic carbon assumed as available as the glucose tracer. Assuming 5%, 10% or 15% gave across-treatment means of 149.2, 74.6 or 49.7 days, respectively (Fig. 2 and Results). All treatments were applied to portions of soil from one field location. The field sampling design supplies no replicate gardens. Residence times depend on tracer incorporation, pool-size assumptions and extrapolation from DNA to microbial biomass. The carbon-availability scenarios describe alternative calculations for the same bottles. |

## Limits And Additional Notes

- The publisher gives µg P per g soil for the highest addition. The author’s dissertation Table 1 labels the five additions and several soil pools in mg per g. The graph reports the published addition, dimensionless ratios from values measured on a common scale, and the calculated times in days.
- All treatments were applied to portions of soil from one field location. The field sampling design supplies no replicate gardens. Residence times depend on tracer incorporation, pool-size assumptions and extrapolation from DNA to microbial biomass. The carbon-availability scenarios describe alternative calculations for the same bottles.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T212705Z-bayreuth-botanical-garden-soil-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Review phosphate availability and microbial nutrient residence in botanical
  garden soil
started_at: '2026-12-17T21:25:45.617216Z'
finished_at: '2026-12-17T21:27:05.990701Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the published Methods, Results and abstract, the author’s
    study tables and figures, and the native owner. An independent reader checked
    the allocation, numerical comparisons, calculated endpoints and conflicting unit
    labels.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In incubated garden soil, the highest phosphate addition increased water-extractable
  inorganic phosphorus 4.6-fold relative to the control. Estimated phosphorus residence
  time declined from 39.0 to 18.1 days. Microbial biomass carbon and phosphorus and
  estimated carbon residence time showed no significant treatment effect.
source:
  git_revision: 824fb4773f7f54c2c8f0d8a794398bf49646894a
  state: git_commit
  inputs:
  - path: curation/causal_graphs/botanical_garden_soil.yaml
    sha256: 590ddbaee81908564330ba96188008f13ace46dbed96c17ab264ecdc73743db9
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
  - path: data/habitats/terrestrial/botanical_garden_soil.yaml
    sha256: 36cabbdfedfd5d3c0e1dd29d7b3538822491f51e10bba485f206e457b40728bd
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
  - path: reviews/structured/20261217T141303Z-phoenix-botanical-garden-soil-mulch/review.yaml
    sha256: 6bd1a7be941890c986d88697e60f6497f1a7119d83a3ccd885bda3c2422ca9c6
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  description: Soil phosphate availability and whole-community biomass pools following
    a laboratory treatment of botanical garden soil.
  selection: Spohn and Widdig collected mineral soil from the A horizon of a mesic
    grassland within the University of Bayreuth Botanical Garden, Germany. They classified
    the soil as a Cambisol. The frozen GOLD path identifies botanical garden soil
    independently of this field study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d47196cd59
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.d47196cd59
  locator: GOLD botanical garden soil and three existing experimental graphs.
  summary: Spohn and Widdig collected mineral soil from the A horizon of a mesic grassland
    within the University of Bayreuth Botanical Garden, Germany. They classified the
    soil as a Cambisol. The frozen GOLD path identifies botanical garden soil independently
    of this field study.
  snapshot_sha256: 36cabbdfedfd5d3c0e1dd29d7b3538822491f51e10bba485f206e457b40728bd
  accessed_at: '2026-12-17T21:27:05.990701Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2017.05.017
  locator: Journal Methods and Study II §2.2.2.
  summary: The laboratory experiment used root-removed field soil in 15 bottles. Each
    of five phosphate additions (0, 20, 40, 60 or 80 µg P per g dry soil) had three
    bottles. After 19 days, subsamples from each bottle supplied separate 24 h phosphorus
    and carbon tracer assays. The bottles are the experimental units. The source gives
    one field location.
  snapshot_sha256: aaa558782b736a92d8e0c1b5c20465677b00915ccce60958c32c8c98bbefaa1a
  accessed_at: '2026-12-17T21:27:05.990701Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2017.05.017
  locator: Table 1 and published Results.
  summary: The mean water-extractable inorganic P concentration at the highest phosphate
    addition was 4.6 times the control mean. Table 1 labels these two groups separately
    at P<0.05 (three bottles per level, means and SD). The published Results give
    the highest addition as 80 µg P per g soil. Treatment effects on soil microbial
    biomass carbon and phosphorus were nonsignificant across the five additions (P>0.05,
    published Results and Table 1). The high-dose to control ratios of the displayed
    means were 1.18 for biomass C and 1.02 for biomass P. These biomass estimates
    came from fumigation and extraction. The publisher gives µg P per g soil for the
    highest addition. The author’s dissertation Table 1 labels the five additions
    and several soil pools in mg per g. The graph reports the published addition,
    dimensionless ratios from values measured on a common scale, and the calculated
    times in days.
  snapshot_sha256: 6bda080a53c5611187d0401ad3c158c24aed02bfb2fdcb082088a85c4d20f576
  accessed_at: '2026-12-17T21:27:05.990701Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2017.05.017
  locator: Figs. 1–2, legends, equations and Results.
  summary: Mean phosphorus residence time estimated from phosphate tracer incorporation
    into microbial DNA decreased from 39.0 days in control soil to 18.1 days at the
    highest P addition (Fig. 1B, three bottles per level, P<0.05). The authors used
    the DNA-derived estimate to represent the soil microbial biomass pool. Estimated
    carbon residence time showed no significant treatment effect (P>0.05). The estimates
    depended on the proportion of water-extractable organic carbon assumed as available
    as the glucose tracer. Assuming 5%, 10% or 15% gave across-treatment means of
    149.2, 74.6 or 49.7 days, respectively (Fig. 2 and Results). All treatments were
    applied to portions of soil from one field location. The field sampling design
    supplies no replicate gardens. Residence times depend on tracer incorporation,
    pool-size assumptions and extrapolation from DNA to microbial biomass. The carbon-availability
    scenarios describe alternative calculations for the same bottles.
  snapshot_sha256: 4a5a29a5724dc6d122061bf892e41800f2211ac95befde14b7cb8ff7cd52c219
  accessed_at: '2026-12-17T21:27:05.990701Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bayreuth-botanical-garden-soil-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d47196cd59
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bayreuth-botanical-garden-soil-phosphorus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bayreuth-botanical-garden-soil-phosphorus/projected.tsv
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
  topic: Phosphate availability and microbial nutrient residence in Bayreuth botanical
    garden soil
  outcome: supported
  summary: Spohn and Widdig collected mineral soil from the A horizon of a mesic grassland
    within the University of Bayreuth Botanical Garden, Germany. They classified the
    soil as a Cambisol. The frozen GOLD path identifies botanical garden soil independently
    of this field study. The laboratory experiment used root-removed field soil in
    15 bottles. Each of five phosphate additions (0, 20, 40, 60 or 80 µg P per g dry
    soil) had three bottles. After 19 days, subsamples from each bottle supplied separate
    24 h phosphorus and carbon tracer assays. The bottles are the experimental units.
    The source gives one field location. The mean water-extractable inorganic P concentration
    at the highest phosphate addition was 4.6 times the control mean. Table 1 labels
    these two groups separately at P<0.05 (three bottles per level, means and SD).
    The published Results give the highest addition as 80 µg P per g soil. Treatment
    effects on soil microbial biomass carbon and phosphorus were nonsignificant across
    the five additions (P>0.05, published Results and Table 1). The high-dose to control
    ratios of the displayed means were 1.18 for biomass C and 1.02 for biomass P.
    These biomass estimates came from fumigation and extraction. Mean phosphorus residence
    time estimated from phosphate tracer incorporation into microbial DNA decreased
    from 39.0 days in control soil to 18.1 days at the highest P addition (Fig. 1B,
    three bottles per level, P<0.05). The authors used the DNA-derived estimate to
    represent the soil microbial biomass pool. Estimated carbon residence time showed
    no significant treatment effect (P>0.05). The estimates depended on the proportion
    of water-extractable organic carbon assumed as available as the glucose tracer.
    Assuming 5%, 10% or 15% gave across-treatment means of 149.2, 74.6 or 49.7 days,
    respectively (Fig. 2 and Results). The publisher gives µg P per g soil for the
    highest addition. The author’s dissertation Table 1 labels the five additions
    and several soil pools in mg per g. The graph reports the published addition,
    dimensionless ratios from values measured on a common scale, and the calculated
    times in days. All treatments were applied to portions of soil from one field
    location. The field sampling design supplies no replicate gardens. Residence times
    depend on tracer incorporation, pool-size assumptions and extrapolation from DNA
    to microbial biomass. The carbon-availability scenarios describe alternative calculations
    for the same bottles.
  target_ids:
  - habitatmech:GOLD.d47196cd59
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bayreuth-botanical-garden-soil-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A laboratory phosphate experiment directly measures a nutrient response in
    botanical garden soil
  description: In incubated garden soil, the highest phosphate addition increased
    water-extractable inorganic phosphorus 4.6-fold relative to the control. Estimated
    phosphorus residence time declined from 39.0 to 18.1 days. Microbial biomass carbon
    and phosphorus and estimated carbon residence time showed no significant treatment
    effect.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.d47196cd59
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Bayreuth botanical garden soil phosphate study, documenting
    measured pools and tracer-derived residence times.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three existing studies and the exact GOLD source.
  - Retain three laboratory bottles per level and distinguish source soil from manipulated
    units.
  - Preserve the reported null biomass and carbon-residence outcomes and identify
    the assumptions of the turnover calculations.
  target_ids:
  - habitatmech:GOLD.d47196cd59
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/botanical_garden_soil.yaml
    role: Authoritative study graph
limitations:
- The publisher gives µg P per g soil for the highest addition. The author’s dissertation
  Table 1 labels the five additions and several soil pools in mg per g. The graph
  reports the published addition, dimensionless ratios from values measured on a common
  scale, and the calculated times in days.
- All treatments were applied to portions of soil from one field location. The field
  sampling design supplies no replicate gardens. Residence times depend on tracer
  incorporation, pool-size assumptions and extrapolation from DNA to microbial biomass.
  The carbon-availability scenarios describe alternative calculations for the same
  bottles.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T141303Z-phoenix-botanical-garden-soil-mulch
  relationship: follows_up
```
