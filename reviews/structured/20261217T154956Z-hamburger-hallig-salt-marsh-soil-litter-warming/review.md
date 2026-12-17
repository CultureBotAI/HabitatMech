# Warming and the decomposition of buried tea litter in Hamburger Hallig salt-marsh soil

- Review: 20261217T154956Z-hamburger-hallig-salt-marsh-soil-litter-warming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T15:48:14.075370Z
- Finished UTC: 2026-12-17T15:49:56.848470Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Warming increased the derived initial decomposition rate of buried tea in two growing seasons. In the 2019 high marsh, warmed plots also had a lower stabilization factor.

## Scope And Provenance

Standardized tea litter buried at 10–60 cm in salt-marsh soils on Hamburger Hallig.

Selection: The GOLD path terminates in salt marsh beneath Soil and Wetlands. The inventory lists zero organisms for this path. Hamburger Hallig provides an independent field example of the salt-marsh soil material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base af299c8b90346044b3fcffbaee3d0629e3b17c82.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3d17e0fdbe | data/habitats/terrestrial/salt_marsh__657e2c21.yaml | generated | wetland salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3d17e0fdbe | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3d17e0fdbe | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3d17e0fdbe | The native validation passed. |

## Scientific And Domain Assessments

### Experimental warming and buried litter decomposition in Hamburger Hallig soil

evidence: supported. Targets: habitatmech:GOLD.3d17e0fdbe.

At Hamburger Hallig on the German North Sea coast, 27 plots crossed three marsh zones with ambient and two target warming levels, with three plots per combination. Paired green and rooibos teas were buried at six depths from 10 to 60 cm in the 2018 and 2019 growing seasons. The derived initial decomposition rate k increased at both warming targets. Section 3.1 reports increases of 162.3% and 158.6% at +1.5 and +3 °C in 2018, and 170.39% and 234.6% at those targets in 2019. The warming F statistics in Table 1 were 10.67 and 36.32. In the 2019 high-marsh plots, the Tea Bag Index stabilization factor S was on average 8.6% lower at the +1.5 °C target and 13.6% lower at +3 °C. This comparison covers the sampled depths in the high marsh. Table 1 gives warming main-effect F and p for S of 0 and 1 in 2018, and 2.64 and 0.10 in 2019. The 2019 depth-by-zone-by-warming interaction for S had F = 2.06 and p = 0.02.

## Findings

### F1: Salt-marsh warming plots directly measured changes in buried tea litter

minor / open / confirmed; issue key: hamburger-hallig-salt-marsh-soil-litter-warming.

At Hamburger Hallig on the German North Sea coast, 27 plots crossed three marsh zones with ambient and two target warming levels, with three plots per combination. Paired green and rooibos teas were buried at six depths from 10 to 60 cm in the 2018 and 2019 growing seasons. The derived initial decomposition rate k increased at both warming targets. Section 3.1 reports increases of 162.3% and 158.6% at +1.5 and +3 °C in 2018, and 170.39% and 234.6% at those targets in 2019. The warming F statistics in Table 1 were 10.67 and 36.32. In the 2019 high-marsh plots, the Tea Bag Index stabilization factor S was on average 8.6% lower at the +1.5 °C target and 13.6% lower at +3 °C. This comparison covers the sampled depths in the high marsh. Table 1 gives warming main-effect F and p for S of 0 and 1 in 2018, and 2.64 and 0.10 in 2019. The 2019 depth-by-zone-by-warming interaction for S had F = 2.06 and p = 0.02.

## Recommended Actions And Acceptance Checks

### ACT1

Add the warming treatment, buried litter response and high-marsh stabilization comparison.

- Verify the four treatment percentages in section 3.1 and the warming effects in Table 1.
- Check the 2019 high-marsh comparison against Figure 4 and the stabilization-factor interaction in Table 1.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/salt_marsh__657e2c21.yaml; Native identity and source attestation | supports | The GOLD path terminates in salt marsh beneath Soil and Wetlands. The inventory lists zero organisms for this path. Hamburger Hallig provides an independent field example of the salt-marsh soil material. |
| E2 | https://doi.org/10.5194/bg-20-1925-2023; Sections 2.1–2.3 and 3.1, experimental design and buried litter rate | supports | At Hamburger Hallig on the German North Sea coast, 27 plots crossed three marsh zones with ambient and two target warming levels, with three plots per combination. Paired green and rooibos teas were buried at six depths from 10 to 60 cm in the 2018 and 2019 growing seasons. The derived initial decomposition rate k increased at both warming targets. Section 3.1 reports increases of 162.3% and 158.6% at +1.5 and +3 °C in 2018, and 170.39% and 234.6% at those targets in 2019. The warming F statistics in Table 1 were 10.67 and 36.32. |
| E3 | https://doi.org/10.5194/bg-20-1925-2023; Table 1 workbook, effects on k and S by year | supports | Table 1 gives warming main-effect F and p for S of 0 and 1 in 2018, and 2.64 and 0.10 in 2019. The 2019 depth-by-zone-by-warming interaction for S had F = 2.06 and p = 0.02. |
| E4 | https://doi.org/10.5194/bg-20-1925-2023-supplement; Table S1, achieved soil-temperature offsets by zone and year | supports | Warming targets were +1.5 and +3 °C relative to ambient. Vertical and surface cables and open-top chambers heated the plots. Achieved soil-temperature offsets varied by zone and year. Supplement Table S1 reports +1.43 and +2.07 °C for the two high-marsh treatments in 2019. |
| E5 | https://doi.org/10.5194/bg-20-1925-2023; Section 3.1 and Figures 4d–f and 5, 2019 high-marsh stabilization | supports | In the 2019 high-marsh plots, the Tea Bag Index stabilization factor S was on average 8.6% lower at the +1.5 °C target and 13.6% lower at +3 °C. This comparison covers the sampled depths in the high marsh. Table 1 gives warming main-effect F and p for S of 0 and 1 in 2018, and 2.64 and 0.10 in 2019. The 2019 depth-by-zone-by-warming interaction for S had F = 2.06 and p = 0.02. |

## Limits And Additional Notes

- The endpoints are derived from standardized tea mass loss. Native soil carbon loss and long-term carbon storage were outside the assay. Depths were sampled within treatment plots.
- The paper calls both deployments 93 days, but its 2019 dates of 14 May to 17 July span 64 days. The graph retains the authors’ reported comparisons without recalculating rates.
- Soil redox was measured along a transect adjacent to the experimental plots. These observations cannot establish a warming-driven redox pathway in those plots.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T154956Z-hamburger-hallig-salt-marsh-soil-litter-warming
kind: record
repository: CultureBotAI/HabitatMech
title: Warming and the decomposition of buried tea litter in Hamburger Hallig salt-marsh
  soil
started_at: '2026-12-17T15:48:14.075370Z'
finished_at: '2026-12-17T15:49:56.848470Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the primary XML, the published Table 1 workbook and
    the supplementary achieved temperatures by zone and year.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Warming increased the derived initial decomposition rate of buried tea in
  two growing seasons. In the 2019 high marsh, warmed plots also had a lower stabilization
  factor.
source:
  git_revision: af299c8b90346044b3fcffbaee3d0629e3b17c82
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/salt_marsh__657e2c21.yaml
    sha256: f03f00ffba14e74604f29749492d3d5b16bcabbd5201797b0fec397f50c4a83e
    role: target
  - path: reviews/structured/20261216T042524Z-north-inlet-salt-marsh-soil-nutrients-and-carbon/review.yaml
    sha256: a49154db2b0c168afd4e85b67e357ecde680973fb373c88cf242ffa1e95295a4
    role: context
targets:
- target_id: habitatmech:GOLD.3d17e0fdbe
  label: wetland salt marsh soil
  path: data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Authoritative study graph
scope:
  description: Standardized tea litter buried at 10–60 cm in salt-marsh soils on Hamburger
    Hallig.
  selection: The GOLD path terminates in salt marsh beneath Soil and Wetlands. The
    inventory lists zero organisms for this path. Hamburger Hallig provides an independent
    field example of the salt-marsh soil material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3d17e0fdbe
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  locator: Native identity and source attestation
  summary: The GOLD path terminates in salt marsh beneath Soil and Wetlands. The inventory
    lists zero organisms for this path. Hamburger Hallig provides an independent field
    example of the salt-marsh soil material.
  snapshot_sha256: f03f00ffba14e74604f29749492d3d5b16bcabbd5201797b0fec397f50c4a83e
  accessed_at: '2026-12-17T15:49:56.848470Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/bg-20-1925-2023
  locator: Sections 2.1–2.3 and 3.1, experimental design and buried litter rate
  summary: At Hamburger Hallig on the German North Sea coast, 27 plots crossed three
    marsh zones with ambient and two target warming levels, with three plots per combination.
    Paired green and rooibos teas were buried at six depths from 10 to 60 cm in the
    2018 and 2019 growing seasons. The derived initial decomposition rate k increased
    at both warming targets. Section 3.1 reports increases of 162.3% and 158.6% at
    +1.5 and +3 °C in 2018, and 170.39% and 234.6% at those targets in 2019. The warming
    F statistics in Table 1 were 10.67 and 36.32.
  snapshot_sha256: 0e6c28afd5eb03275b0eecf5a39af09de19a7c3c0b108c49e12991922856cd9c
  accessed_at: '2026-12-17T15:49:56.848470Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/bg-20-1925-2023
  locator: Table 1 workbook, effects on k and S by year
  summary: Table 1 gives warming main-effect F and p for S of 0 and 1 in 2018, and
    2.64 and 0.10 in 2019. The 2019 depth-by-zone-by-warming interaction for S had
    F = 2.06 and p = 0.02.
  snapshot_sha256: 90169bca300cab2a0d3a37765e4f79786cbc41131c779cc55cc45f710a2e2122
  accessed_at: '2026-12-17T15:49:56.848470Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/bg-20-1925-2023-supplement
  locator: Table S1, achieved soil-temperature offsets by zone and year
  summary: Warming targets were +1.5 and +3 °C relative to ambient. Vertical and surface
    cables and open-top chambers heated the plots. Achieved soil-temperature offsets
    varied by zone and year. Supplement Table S1 reports +1.43 and +2.07 °C for the
    two high-marsh treatments in 2019.
  snapshot_sha256: 015209488f7c79d6bda0dc4702168547bb70ebb8f14d6d917e97b64559402e64
  accessed_at: '2026-12-17T15:49:56.848470Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5194/bg-20-1925-2023
  locator: Section 3.1 and Figures 4d–f and 5, 2019 high-marsh stabilization
  summary: In the 2019 high-marsh plots, the Tea Bag Index stabilization factor S
    was on average 8.6% lower at the +1.5 °C target and 13.6% lower at +3 °C. This
    comparison covers the sampled depths in the high marsh. Table 1 gives warming
    main-effect F and p for S of 0 and 1 in 2018, and 2.64 and 0.10 in 2019. The 2019
    depth-by-zone-by-warming interaction for S had F = 2.06 and p = 0.02.
  snapshot_sha256: 0e6c28afd5eb03275b0eecf5a39af09de19a7c3c0b108c49e12991922856cd9c
  accessed_at: '2026-12-17T15:49:56.848470Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hamburger-hallig-salt-marsh-soil-litter-warming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hamburger-hallig-salt-marsh-soil-litter-warming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hamburger-hallig-salt-marsh-soil-litter-warming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Experimental warming and buried litter decomposition in Hamburger Hallig
    soil
  outcome: supported
  summary: At Hamburger Hallig on the German North Sea coast, 27 plots crossed three
    marsh zones with ambient and two target warming levels, with three plots per combination.
    Paired green and rooibos teas were buried at six depths from 10 to 60 cm in the
    2018 and 2019 growing seasons. The derived initial decomposition rate k increased
    at both warming targets. Section 3.1 reports increases of 162.3% and 158.6% at
    +1.5 and +3 °C in 2018, and 170.39% and 234.6% at those targets in 2019. The warming
    F statistics in Table 1 were 10.67 and 36.32. In the 2019 high-marsh plots, the
    Tea Bag Index stabilization factor S was on average 8.6% lower at the +1.5 °C
    target and 13.6% lower at +3 °C. This comparison covers the sampled depths in
    the high marsh. Table 1 gives warming main-effect F and p for S of 0 and 1 in
    2018, and 2.64 and 0.10 in 2019. The 2019 depth-by-zone-by-warming interaction
    for S had F = 2.06 and p = 0.02.
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: hamburger-hallig-salt-marsh-soil-litter-warming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Salt-marsh warming plots directly measured changes in buried tea litter
  description: At Hamburger Hallig on the German North Sea coast, 27 plots crossed
    three marsh zones with ambient and two target warming levels, with three plots
    per combination. Paired green and rooibos teas were buried at six depths from
    10 to 60 cm in the 2018 and 2019 growing seasons. The derived initial decomposition
    rate k increased at both warming targets. Section 3.1 reports increases of 162.3%
    and 158.6% at +1.5 and +3 °C in 2018, and 170.39% and 234.6% at those targets
    in 2019. The warming F statistics in Table 1 were 10.67 and 36.32. In the 2019
    high-marsh plots, the Tea Bag Index stabilization factor S was on average 8.6%
    lower at the +1.5 °C target and 13.6% lower at +3 °C. This comparison covers the
    sampled depths in the high marsh. Table 1 gives warming main-effect F and p for
    S of 0 and 1 in 2018, and 2.64 and 0.10 in 2019. The 2019 depth-by-zone-by-warming
    interaction for S had F = 2.06 and p = 0.02.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the warming treatment, buried litter response and high-marsh stabilization
    comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the four treatment percentages in section 3.1 and the warming effects in
    Table 1.
  - Check the 2019 high-marsh comparison against Figure 4 and the stabilization-factor
    interaction in Table 1.
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Authoritative study graph
limitations:
- The endpoints are derived from standardized tea mass loss. Native soil carbon loss
  and long-term carbon storage were outside the assay. Depths were sampled within
  treatment plots.
- The paper calls both deployments 93 days, but its 2019 dates of 14 May to 17 July
  span 64 days. The graph retains the authors’ reported comparisons without recalculating
  rates.
- Soil redox was measured along a transect adjacent to the experimental plots. These
  observations cannot establish a warming-driven redox pathway in those plots.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T042524Z-north-inlet-salt-marsh-soil-nutrients-and-carbon
  relationship: The earlier review covers a separate nutrient-addition field study
    at North Inlet.
```
