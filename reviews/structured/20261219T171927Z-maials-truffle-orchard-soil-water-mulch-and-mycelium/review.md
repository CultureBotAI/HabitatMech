# Mycelium in Maials truffle orchard soil under irrigation and mulch

- Review: 20261219T171927Z-maials-truffle-orchard-soil-water-mulch-and-mycelium
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T17:16:47.382896Z
- Finished UTC: 2026-12-19T17:19:27.864401Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Irrigation altered the effect of soil cover on estimated black-truffle mycelium at both positions. White mulch increased estimated summer-truffle mycelium relative to bare soil at the midpoint under either water regime. The outer summer-truffle measurements showed a mulch effect with no detected water-by-mulch interaction.

## Scope And Provenance

Direct species-specific soil measurements from an assigned two-factor field trial at one orchard in Maials.

Selection: Environmental &gt; Terrestrial &gt; Soil &gt; Orchard &gt; Truffle orchard. A soil in a cultivated orchard of ectomycorrhizal host trees inoculated with Tuber spp. for truffle production (truffiere).
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e5658c7a9d82834ff914dd444aded160cf4f7763.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.308838e7f5 | data/habitats/terrestrial/truffle_orchard.yaml | generated | truffle orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |

## Scientific And Domain Assessments

### Truffle abundance in orchard soil under assigned watering and mulch treatments

evidence: supported. Targets: habitatmech:GOLD.308838e7f5.

At Maials in Spain, one loam orchard established in 2015 contained pairs of holm oaks associated with black and summer truffle. The trial assigned irrigation or rainfall alone crossed with bare soil, black mulch or white mulch in six blocks. Of 36 two-tree units, 34 contributed data after one bare-soil unit in each water regime lost a seedling. Each bare-soil arm retained five units and each fabric arm retained six. Investigators sampled soil at 5–20 cm in May and November of both 2017 and 2018. They sampled the midpoint between the trees and two outer points 35 cm from their respective trees. Four visits to 34 pairs at three positions yielded 408 soil samples. Mixed models accounted for repeated measurements within units. Online Resource 6 gives four-visit means ±SE in 10⁻³ mg estimated mycelium per gram of soil. Irrigation altered the effect of soil cover on estimated black-truffle mycelium at both positions. White mulch increased estimated summer-truffle mycelium relative to bare soil at the midpoint under either water regime. The outer summer-truffle measurements showed a mulch effect with no detected water-by-mulch interaction. Species-specific soil DNA was calibrated against truffle tissue standards to estimate mycelial biomass. The study did not directly measure living hyphal mass, production rate or fruiting yield. The six blocks replicate treatments within a single orchard. The three analytical repeats per soil sample provide technical replication.

## Findings

### F1: The orchard soil record can represent treatment effects on truffle mycelium

minor / open / confirmed; issue key: maials-truffle-orchard-soil-water-mulch-and-mycelium.

Direct species-specific soil measurements from an assigned two-factor field trial at one orchard in Maials. Irrigation altered the effect of soil cover on estimated black-truffle mycelium at both positions. White mulch increased estimated summer-truffle mycelium relative to bare soil at the midpoint under either water regime. The outer summer-truffle measurements showed a mulch effect with no detected water-by-mulch interaction.

## Recommended Actions And Acceptance Checks

### ACT1

Add the independently measured truffle responses in soil at the midpoint and the outer sampling positions.

- Preserve the five preceding graphs, prior events and original GOLD source.
- Check the four species-by-position outcomes, field-unit count, calibration and post-hoc groups against the original table.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.308838e7f5; Native GOLD definition, source attestation and five existing graphs | supports | Direct species-specific soil measurements from an assigned two-factor field trial at one orchard in Maials. |
| E2 | PMID:33515357; Online Resource 6, four species-by-position rows across six field treatment combinations | supports | Irrigation altered the effect of soil cover on estimated black-truffle mycelium at both positions. White mulch increased estimated summer-truffle mycelium relative to bare soil at the midpoint under either water regime. The outer summer-truffle measurements showed a mulch effect with no detected water-by-mulch interaction. |
| E3 | DOI:10.1007/s00572-020-01018-x; Piñuela doctoral thesis, chapter 2, pp. 61–68, experimental design, sampling, quantitation and field results | supports | At Maials in Spain, one loam orchard established in 2015 contained pairs of holm oaks associated with black and summer truffle. The trial assigned irrigation or rainfall alone crossed with bare soil, black mulch or white mulch in six blocks. Of 36 two-tree units, 34 contributed data after one bare-soil unit in each water regime lost a seedling. Each bare-soil arm retained five units and each fabric arm retained six. Investigators sampled soil at 5–20 cm in May and November of both 2017 and 2018. They sampled the midpoint between the trees and two outer points 35 cm from their respective trees. Four visits to 34 pairs at three positions yielded 408 soil samples. Mixed models accounted for repeated measurements within units. Online Resource 6 gives four-visit means ±SE in 10⁻³ mg estimated mycelium per gram of soil. Species-specific soil DNA was calibrated against truffle tissue standards to estimate mycelial biomass. The study did not directly measure living hyphal mass, production rate or fruiting yield. The six blocks replicate treatments within a single orchard. The three analytical repeats per soil sample provide technical replication. |
| E4 | PMID:33515357; Fig. 2a and 2b, outer and center positions under assigned field treatments | supports | Irrigation altered the effect of soil cover on estimated black-truffle mycelium at both positions. White mulch increased estimated summer-truffle mycelium relative to bare soil at the midpoint under either water regime. The outer summer-truffle measurements showed a mulch effect with no detected water-by-mulch interaction. |

## Limits And Additional Notes

- Species-specific soil DNA was calibrated against truffle tissue standards to estimate mycelial biomass. The study did not directly measure living hyphal mass, production rate or fruiting yield. The six blocks replicate treatments within a single orchard. The three analytical repeats per soil sample provide technical replication.
- The field sampling dates are repeated observations. The reported SE and comparison letters are specific to each species and sampling position. The outer samples for the two truffles came from different positions beside the corresponding trees.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T171927Z-maials-truffle-orchard-soil-water-mulch-and-mycelium
kind: record
repository: CultureBotAI/HabitatMech
title: Mycelium in Maials truffle orchard soil under irrigation and mulch
started_at: '2026-12-19T17:16:47.382896Z'
finished_at: '2026-12-19T17:19:27.864401Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the orchard design and measurement basis in the author’s
    reproduction of the original study. Read the four source rows in the publisher’s
    Online Resource 6 and compared their values and letter groups with Figure 2 and
    the statistical results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Irrigation altered the effect of soil cover on estimated black-truffle mycelium
  at both positions. White mulch increased estimated summer-truffle mycelium relative
  to bare soil at the midpoint under either water regime. The outer summer-truffle
  measurements showed a mulch effect with no detected water-by-mulch interaction.
source:
  git_revision: e5658c7a9d82834ff914dd444aded160cf4f7763
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/truffle_orchard.yaml
    sha256: e18e0836cc5ec01cf07fd3f1b2ed9eb73ad7308a508cd26b69a0f8e44a6be491
    role: target
  - path: reviews/structured/20261218T114344Z-prepyrenean-truffle-orchard-soil-under-mulch/review.yaml
    sha256: d5a03664f0650197332c84f442b9587d096cf5a62c094862511a25cd0e26415c
    role: context
targets:
- target_id: habitatmech:GOLD.308838e7f5
  label: truffle orchard soil
  path: data/habitats/terrestrial/truffle_orchard.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
scope:
  description: Direct species-specific soil measurements from an assigned two-factor
    field trial at one orchard in Maials.
  selection: Environmental > Terrestrial > Soil > Orchard > Truffle orchard. A soil
    in a cultivated orchard of ectomycorrhizal host trees inoculated with Tuber spp.
    for truffle production (truffiere).
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.308838e7f5
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.308838e7f5
  locator: Native GOLD definition, source attestation and five existing graphs
  summary: Direct species-specific soil measurements from an assigned two-factor field
    trial at one orchard in Maials.
  snapshot_sha256: e18e0836cc5ec01cf07fd3f1b2ed9eb73ad7308a508cd26b69a0f8e44a6be491
  accessed_at: '2026-12-19T17:19:27.864401Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:33515357
  locator: Online Resource 6, four species-by-position rows across six field treatment
    combinations
  summary: Irrigation altered the effect of soil cover on estimated black-truffle
    mycelium at both positions. White mulch increased estimated summer-truffle mycelium
    relative to bare soil at the midpoint under either water regime. The outer summer-truffle
    measurements showed a mulch effect with no detected water-by-mulch interaction.
  snapshot_sha256: 99f43728e3ed798d065f41fb3bff0ad98ffd27926e65ac6073fc7ff61235093b
  accessed_at: '2026-12-19T17:19:27.864401Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s00572-020-01018-x
  locator: Piñuela doctoral thesis, chapter 2, pp. 61–68, experimental design, sampling,
    quantitation and field results
  summary: At Maials in Spain, one loam orchard established in 2015 contained pairs
    of holm oaks associated with black and summer truffle. The trial assigned irrigation
    or rainfall alone crossed with bare soil, black mulch or white mulch in six blocks.
    Of 36 two-tree units, 34 contributed data after one bare-soil unit in each water
    regime lost a seedling. Each bare-soil arm retained five units and each fabric
    arm retained six. Investigators sampled soil at 5–20 cm in May and November of
    both 2017 and 2018. They sampled the midpoint between the trees and two outer
    points 35 cm from their respective trees. Four visits to 34 pairs at three positions
    yielded 408 soil samples. Mixed models accounted for repeated measurements within
    units. Online Resource 6 gives four-visit means ±SE in 10⁻³ mg estimated mycelium
    per gram of soil. Species-specific soil DNA was calibrated against truffle tissue
    standards to estimate mycelial biomass. The study did not directly measure living
    hyphal mass, production rate or fruiting yield. The six blocks replicate treatments
    within a single orchard. The three analytical repeats per soil sample provide
    technical replication.
  snapshot_sha256: 70a307a0943fb06d26d8efb288bfac6d80df1140057fc3dc152cca712f1b9cc2
  accessed_at: '2026-12-19T17:19:27.864401Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:33515357
  locator: Fig. 2a and 2b, outer and center positions under assigned field treatments
  summary: Irrigation altered the effect of soil cover on estimated black-truffle
    mycelium at both positions. White mulch increased estimated summer-truffle mycelium
    relative to bare soil at the midpoint under either water regime. The outer summer-truffle
    measurements showed a mulch effect with no detected water-by-mulch interaction.
  snapshot_sha256: 0ee98a8c9c0c47730ea76ef241652985a250ead984bcdb534507cff06d615df5
  accessed_at: '2026-12-19T17:19:27.864401Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/truffle_orchard.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/maials-truffle-orchard-soil-water-mulch-and-mycelium/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/maials-truffle-orchard-soil-water-mulch-and-mycelium/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/maials-truffle-orchard-soil-water-mulch-and-mycelium/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Truffle abundance in orchard soil under assigned watering and mulch treatments
  outcome: supported
  summary: At Maials in Spain, one loam orchard established in 2015 contained pairs
    of holm oaks associated with black and summer truffle. The trial assigned irrigation
    or rainfall alone crossed with bare soil, black mulch or white mulch in six blocks.
    Of 36 two-tree units, 34 contributed data after one bare-soil unit in each water
    regime lost a seedling. Each bare-soil arm retained five units and each fabric
    arm retained six. Investigators sampled soil at 5–20 cm in May and November of
    both 2017 and 2018. They sampled the midpoint between the trees and two outer
    points 35 cm from their respective trees. Four visits to 34 pairs at three positions
    yielded 408 soil samples. Mixed models accounted for repeated measurements within
    units. Online Resource 6 gives four-visit means ±SE in 10⁻³ mg estimated mycelium
    per gram of soil. Irrigation altered the effect of soil cover on estimated black-truffle
    mycelium at both positions. White mulch increased estimated summer-truffle mycelium
    relative to bare soil at the midpoint under either water regime. The outer summer-truffle
    measurements showed a mulch effect with no detected water-by-mulch interaction.
    Species-specific soil DNA was calibrated against truffle tissue standards to estimate
    mycelial biomass. The study did not directly measure living hyphal mass, production
    rate or fruiting yield. The six blocks replicate treatments within a single orchard.
    The three analytical repeats per soil sample provide technical replication.
  target_ids:
  - habitatmech:GOLD.308838e7f5
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: maials-truffle-orchard-soil-water-mulch-and-mycelium
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The orchard soil record can represent treatment effects on truffle mycelium
  description: Direct species-specific soil measurements from an assigned two-factor
    field trial at one orchard in Maials. Irrigation altered the effect of soil cover
    on estimated black-truffle mycelium at both positions. White mulch increased estimated
    summer-truffle mycelium relative to bare soil at the midpoint under either water
    regime. The outer summer-truffle measurements showed a mulch effect with no detected
    water-by-mulch interaction.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.308838e7f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the independently measured truffle responses in soil at the midpoint
    and the outer sampling positions.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the five preceding graphs, prior events and original GOLD source.
  - Check the four species-by-position outcomes, field-unit count, calibration and
    post-hoc groups against the original table.
  target_ids:
  - habitatmech:GOLD.308838e7f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
limitations:
- Species-specific soil DNA was calibrated against truffle tissue standards to estimate
  mycelial biomass. The study did not directly measure living hyphal mass, production
  rate or fruiting yield. The six blocks replicate treatments within a single orchard.
  The three analytical repeats per soil sample provide technical replication.
- The field sampling dates are repeated observations. The reported SE and comparison
  letters are specific to each species and sampling position. The outer samples for
  the two truffles came from different positions beside the corresponding trees.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T114344Z-prepyrenean-truffle-orchard-soil-under-mulch
  relationship: The preceding review recorded a different orchard study of mulch effects
    on soil microclimate. The Maials trial measured fungal abundance in the soil.
```
