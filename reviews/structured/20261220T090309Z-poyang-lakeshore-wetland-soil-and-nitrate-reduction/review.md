# Potential nitrate reduction in sedge-associated lakeshore soil before, during and after drought at Poyang Lake

- Review: 20261220T090309Z-poyang-lakeshore-wetland-soil-and-nitrate-reduction
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T08:48:34.989438Z
- Finished UTC: 2026-12-20T09:03:09.731931Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the nominal 5 cm soil samples, dissimilatory nitrate reduction to ammonium accounted for 2.8%, 57.5% and 49.0% of combined potential nitrate reduction before, during and after the drought. Absolute potential ammonium-producing reduction and anammox rates showed opposite temporal patterns, while potential denitrification did not differ detectably across visits.

## Scope And Provenance

Su et al. compared potential nitrogen transformations in surface wetland soil associated with Carex cinerascens at Wucheng on Poyang Lake. The three collections bracketed the 2022 flash drought. Isotope pairing on the collected soils resolved pathway contributions.

Selection: At Wucheng on Poyang Lake, Su et al. sampled littoral soil associated with Carex cinerascens in January 2022, August 2022 during a flash drought, and February 2023. Figure 1 identifies the sampling dates and the P soil groups. The surface series is marked 5 cm in supplementary Figure S2. Temperatures and sedge growth stages varied between visits (Table S1).
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8f6054e05bcaef4d4e9d467ce5b409bdcfeac287.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b449dc6329 | data/habitats/terrestrial/wetland_zone.yaml | generated | lakeshore wetland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |

## Scientific And Domain Assessments

### How did potential nitrate reduction and its ammonium-producing fraction vary across these collections of vegetated lakeshore soil?

evidence: supported. Targets: habitatmech:GOLD.b449dc6329.

In the nominal 5 cm soil samples, dissimilatory nitrate reduction to ammonium accounted for 2.8%, 57.5% and 49.0% of combined potential nitrate reduction before, during and after the drought. Absolute potential ammonium-producing reduction and anammox rates showed opposite temporal patterns, while potential denitrification did not differ detectably across visits.

## Findings

### F1: The five existing studies lack a tracer-based comparison between nitrate reduction pathways in the surface soil of this sedge zone.

minor / open / confirmed; issue key: poyang-lakeshore-wetland-soil-and-nitrate-reduction.

The original material-specific rates and rate shares support a distinct study. The temporal comparison describes the three sampled conditions, with no assigned drought treatment.

## Recommended Actions And Acceptance Checks

### ACT1

Add soil-specific isotope-assay results with the sampled depth, dates, denominator and comparison design.

- Verify that each endpoint belongs to the P soil series, the 5 cm depth and the three indicated visits.
- Cross-check percentage labels, rate units and within-soil statistical groups in Figure 2 against the supplementary depth series.
- Preserve all five prior owner graphs and earlier native events and verify a single changed habitat record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wetland_zone.yaml; Habitat definition, source assertions and five previously curated studies | supports | Su et al. compared potential nitrogen transformations in surface wetland soil associated with Carex cinerascens at Wucheng on Poyang Lake. The three collections bracketed the 2022 flash drought. Isotope pairing on the collected soils resolved pathway contributions. |
| E2 | https://doi.org/10.1016/j.watres.2024.123075; Figure 1a–c, Wucheng and P soil groups; supplementary Table S1 and Figure S2a, rows at 5 cm | supports | At Wucheng on Poyang Lake, Su et al. sampled littoral soil associated with Carex cinerascens in January 2022, August 2022 during a flash drought, and February 2023. Figure 1 identifies the sampling dates and the P soil groups. The surface series is marked 5 cm in supplementary Figure S2. Temperatures and sedge growth stages varied between visits (Table S1). |
| E3 | https://doi.org/10.1016/j.watres.2024.123075; Figure 2b right three bars preFDP, FDP and posFDP with percentages printed in the DNRA segments; Figure S2a upper right, 5 cm | supports | In Figure 2b the fraction of total potential dissimilatory nitrate reduction assigned to ammonium production was 2.8%, 57.5% and 49.0% for the sedge-associated surface soil before, during and after the floodplain drought, respectively. The denominator is the sum of potential denitrification, anammox and dissimilatory nitrate reduction to ammonium within that soil group. Supplementary Figure S2a separates the 5 cm series from the deeper soil. |
| E4 | https://doi.org/10.1016/j.watres.2024.123075; Figure 2c top panel, right three soil groups at 5 cm, uppercase letters on the rate axis; Figure S2d for the depth-resolved material | supports | Figure 2c shows a lower potential dissimilatory nitrate reduction to ammonium rate in the January soil than in the August and following February soils. The two later collections share a statistical group (B, A, A in chronological order). These letters refer to rates in nmol N per g per hour. They do not test the differences between the percentages in Figure 2b. |
| E5 | https://doi.org/10.1016/j.watres.2024.123075; Figure 2c middle and bottom panels, right three soil groups at 5 cm; Figure S2a–c confirms the separate surface and deeper observations | supports | Figure 2c shows higher potential anammox in the January surface soil than in either later collection (A, B, B). Potential denitrification has the same letter on all three soil groups (A, A, A), with no detected temporal difference. Both rate axes are in nmol N per g per hour. The observations establish incubation potential for each sampled soil, with season, water level and plant stage varying together in the field. |

## Limits And Additional Notes

- The experimental unit count for isotope pairing is not stated in the inspected panels. Supplementary Table S3 gives an n of five in a separate microbial community comparison.
- The surface series is marked 5 cm. The post-drought collection is missing at 15 and 25 cm in Figure S2. No deeper comparison is projected onto the surface.
- The 2022 drought coincided with season, temperature and plant development. The potential rates in the isotope assays do not establish a drought effect in isolation, a field nitrogen budget or the activity of a particular organism.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T090309Z-poyang-lakeshore-wetland-soil-and-nitrate-reduction
kind: record
repository: CultureBotAI/HabitatMech
title: Potential nitrate reduction in sedge-associated lakeshore soil before, during
  and after drought at Poyang Lake
started_at: '2026-12-20T08:48:34.989438Z'
finished_at: '2026-12-20T09:03:09.731931Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher source figures and supplement, cross-checked
    soil and sediment labels, depth bands, dates and percentage denominator against
    Fig. 2b and S2a, and checked the soil-only letter groups for each absolute rate
    in Fig. 2c.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the nominal 5 cm soil samples, dissimilatory nitrate reduction to ammonium
  accounted for 2.8%, 57.5% and 49.0% of combined potential nitrate reduction before,
  during and after the drought. Absolute potential ammonium-producing reduction and
  anammox rates showed opposite temporal patterns, while potential denitrification
  did not differ detectably across visits.
source:
  git_revision: 8f6054e05bcaef4d4e9d467ce5b409bdcfeac287
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_zone.yaml
    sha256: dfb54e338d706c5579b80a117b159ce6ad5d1a0a61d56ca6da3880e162fb222f
    role: target
  - path: reviews/structured/20261219T193744Z-dongting-lakeshore-wetland-soil-drawdown-and-microbial-biomass/review.yaml
    sha256: 7fe40c9105d30d3e18cb81ba8ef1a13805969013bb711256d0a671f81d6e7248
    role: context
targets:
- target_id: habitatmech:GOLD.b449dc6329
  label: lakeshore wetland zone soil
  path: data/habitats/terrestrial/wetland_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
scope:
  description: Su et al. compared potential nitrogen transformations in surface wetland
    soil associated with Carex cinerascens at Wucheng on Poyang Lake. The three collections
    bracketed the 2022 flash drought. Isotope pairing on the collected soils resolved
    pathway contributions.
  selection: At Wucheng on Poyang Lake, Su et al. sampled littoral soil associated
    with Carex cinerascens in January 2022, August 2022 during a flash drought, and
    February 2023. Figure 1 identifies the sampling dates and the P soil groups. The
    surface series is marked 5 cm in supplementary Figure S2. Temperatures and sedge
    growth stages varied between visits (Table S1).
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b449dc6329
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wetland_zone.yaml
  locator: Habitat definition, source assertions and five previously curated studies
  summary: Su et al. compared potential nitrogen transformations in surface wetland
    soil associated with Carex cinerascens at Wucheng on Poyang Lake. The three collections
    bracketed the 2022 flash drought. Isotope pairing on the collected soils resolved
    pathway contributions.
  snapshot_sha256: dfb54e338d706c5579b80a117b159ce6ad5d1a0a61d56ca6da3880e162fb222f
  accessed_at: '2026-12-20T09:03:09.731931Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.watres.2024.123075
  locator: Figure 1a–c, Wucheng and P soil groups; supplementary Table S1 and Figure
    S2a, rows at 5 cm
  summary: At Wucheng on Poyang Lake, Su et al. sampled littoral soil associated with
    Carex cinerascens in January 2022, August 2022 during a flash drought, and February
    2023. Figure 1 identifies the sampling dates and the P soil groups. The surface
    series is marked 5 cm in supplementary Figure S2. Temperatures and sedge growth
    stages varied between visits (Table S1).
  snapshot_sha256: c47931934193336d577aead0dc562caed79e2613ca3ba222a1c9a59310531f48
  accessed_at: '2026-12-20T09:03:09.731931Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.watres.2024.123075
  locator: Figure 2b right three bars preFDP, FDP and posFDP with percentages printed
    in the DNRA segments; Figure S2a upper right, 5 cm
  summary: In Figure 2b the fraction of total potential dissimilatory nitrate reduction
    assigned to ammonium production was 2.8%, 57.5% and 49.0% for the sedge-associated
    surface soil before, during and after the floodplain drought, respectively. The
    denominator is the sum of potential denitrification, anammox and dissimilatory
    nitrate reduction to ammonium within that soil group. Supplementary Figure S2a
    separates the 5 cm series from the deeper soil.
  snapshot_sha256: 0b015bb680ce1cfa2b18073ded40b5540a258c297be0b9e3e449a73d3184dce0
  accessed_at: '2026-12-20T09:03:09.731931Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.watres.2024.123075
  locator: Figure 2c top panel, right three soil groups at 5 cm, uppercase letters
    on the rate axis; Figure S2d for the depth-resolved material
  summary: Figure 2c shows a lower potential dissimilatory nitrate reduction to ammonium
    rate in the January soil than in the August and following February soils. The
    two later collections share a statistical group (B, A, A in chronological order).
    These letters refer to rates in nmol N per g per hour. They do not test the differences
    between the percentages in Figure 2b.
  snapshot_sha256: 0b015bb680ce1cfa2b18073ded40b5540a258c297be0b9e3e449a73d3184dce0
  accessed_at: '2026-12-20T09:03:09.731931Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.watres.2024.123075
  locator: Figure 2c middle and bottom panels, right three soil groups at 5 cm; Figure
    S2a–c confirms the separate surface and deeper observations
  summary: Figure 2c shows higher potential anammox in the January surface soil than
    in either later collection (A, B, B). Potential denitrification has the same letter
    on all three soil groups (A, A, A), with no detected temporal difference. Both
    rate axes are in nmol N per g per hour. The observations establish incubation
    potential for each sampled soil, with season, water level and plant stage varying
    together in the field.
  snapshot_sha256: 0b015bb680ce1cfa2b18073ded40b5540a258c297be0b9e3e449a73d3184dce0
  accessed_at: '2026-12-20T09:03:09.731931Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/poyang-lakeshore-wetland-soil-and-nitrate-reduction/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/poyang-lakeshore-wetland-soil-and-nitrate-reduction/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/poyang-lakeshore-wetland-soil-and-nitrate-reduction/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did potential nitrate reduction and its ammonium-producing fraction vary
    across these collections of vegetated lakeshore soil?
  outcome: supported
  summary: In the nominal 5 cm soil samples, dissimilatory nitrate reduction to ammonium
    accounted for 2.8%, 57.5% and 49.0% of combined potential nitrate reduction before,
    during and after the drought. Absolute potential ammonium-producing reduction
    and anammox rates showed opposite temporal patterns, while potential denitrification
    did not differ detectably across visits.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: poyang-lakeshore-wetland-soil-and-nitrate-reduction
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The five existing studies lack a tracer-based comparison between nitrate
    reduction pathways in the surface soil of this sedge zone.
  description: The original material-specific rates and rate shares support a distinct
    study. The temporal comparison describes the three sampled conditions, with no
    assigned drought treatment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add soil-specific isotope-assay results with the sampled depth, dates,
    denominator and comparison design.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify that each endpoint belongs to the P soil series, the 5 cm depth and the
    three indicated visits.
  - Cross-check percentage labels, rate units and within-soil statistical groups in
    Figure 2 against the supplementary depth series.
  - Preserve all five prior owner graphs and earlier native events and verify a single
    changed habitat record.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
limitations:
- The experimental unit count for isotope pairing is not stated in the inspected panels.
  Supplementary Table S3 gives an n of five in a separate microbial community comparison.
- The surface series is marked 5 cm. The post-drought collection is missing at 15
  and 25 cm in Figure S2. No deeper comparison is projected onto the surface.
- The 2022 drought coincided with season, temperature and plant development. The potential
  rates in the isotope assays do not establish a drought effect in isolation, a field
  nitrogen budget or the activity of a particular organism.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T193744Z-dongting-lakeshore-wetland-soil-drawdown-and-microbial-biomass
  relationship: follows_up
```
