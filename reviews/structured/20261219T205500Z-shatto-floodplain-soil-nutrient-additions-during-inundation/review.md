# Nutrient limitation of assayed floodplain soil denitrification during the Shatto Ditch flood

- Review: 20261219T205500Z-shatto-floodplain-soil-nutrient-additions-during-inundation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T20:53:22.873808Z
- Finished UTC: 2026-12-19T20:55:00.597917Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The four soil assays had no detected nutrient effect on the first two flood sampling days. On day 4 the authors found nitrate and glucose effects on assayed denitrification. The comparison is between amended aliquots of fresh site composites within each date. The flood itself was observed at one constructed floodplain.

## Scope And Provenance

During the May 2010 flood at Shatto Ditch, Indiana, the authors sampled the upper 5 cm of soil from the constructed floodplain at five sites on days 1, 2 and 4. For each sampling date they pooled cores within each site and split each site composite among four assays. All four received stream water. The nutrient treatments added nitrate, glucose, or both. The authors report 15 cores without specifying an unambiguous per-site allocation. Bottles split from one composite share the same field source.

Selection: The native owner represents sampled floodplain soil. The upper 5 cm of the constructed floodplain is the study material. The review selects the existing Roley graph in this record only.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d3a4a84ae0f1930b097458e41a401fe504c11896.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.07fe1c5b62 | data/habitats/terrestrial/floodplain.yaml | generated | floodplain soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |

## Scientific And Domain Assessments

### Did added nitrate or glucose change denitrification in soil collected early and late in the May 2010 flood?

evidence: concern. Targets: habitatmech:GOLD.07fe1c5b62.

During the May 2010 flood at Shatto Ditch, Indiana, the authors sampled the upper 5 cm of soil from the constructed floodplain at five sites on days 1, 2 and 4. For each sampling date they pooled cores within each site and split each site composite among four assays. All four received stream water. The nutrient treatments added nitrate, glucose, or both. The authors report 15 cores without specifying an unambiguous per-site allocation. Bottles split from one composite share the same field source. Figure 4b shows all four treatment means in group a on day 1 and again on day 2. At neither date did the authors detect a nutrient limitation of assayed soil denitrification. Each within-date comparison used five site composites. Error bars show the standard error of the mean. The paper gives no exact early-date nutrient P values. On day 4, when only remnant pools remained, the authors report increases of 28% with nitrate, 12% with glucose and 55% with both, relative to the stream-water-only soil assay. Both nutrient main effects had P&lt;0.05 in the within-date two-way ANOVA. Figure 4b assigns the control a and all three amended arms b. The combined-arm increase is descriptive. The paper reports no interaction test result for this date. These rates are acetylene-block assay results, expressed as µg N₂O-N g dry mass⁻¹ h⁻¹. Field nitrogen removal, ambient N₂O emission and a nitrate-by-glucose interaction were not estimated by these comparisons.

## Findings

### F1: The existing Roley graph omits the changing response to nitrate and glucose during inundation

minor / open / confirmed; issue key: shatto-floodplain-soil-nutrient-additions-during-inundation.

The four soil assays had no detected nutrient effect on the first two flood sampling days. On day 4 the authors found nitrate and glucose effects on assayed denitrification. The comparison is between amended aliquots of fresh site composites within each date. The flood itself was observed at one constructed floodplain.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the existing graph with the early null and day-4 nutrient effects in site-composite assays.

- Retain the base-flow measurements, sampling clarification and five other floodplain soil graphs.
- Check days 1, 2 and 4, stream-water control, three amended arms, within-date comparisons and uncertainty against Figure 4b and paragraph 40.
- Keep assay rates distinct from natural gaseous flux and avoid attributing the combined-arm increase to synergy.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/floodplain_soil.yaml; floodplain_roley2012_streamwater_assay | supports | The two existing edges document the base-flow comparison with and without stream water. |
| E2 | DOI:10.1029/2012JG001950; Roley et al., Experiment 2, Methods §2.4 [24], Results §3.2 [40], and Figure 4b and caption (printed p. 9). | supports | During the May 2010 flood at Shatto Ditch, Indiana, the authors sampled the upper 5 cm of soil from the constructed floodplain at five sites on days 1, 2 and 4. For each sampling date they pooled cores within each site and split each site composite among four assays. All four received stream water. The nutrient treatments added nitrate, glucose, or both. The authors report 15 cores without specifying an unambiguous per-site allocation. Bottles split from one composite share the same field source. Figure 4b shows all four treatment means in group a on day 1 and again on day 2. At neither date did the authors detect a nutrient limitation of assayed soil denitrification. Each within-date comparison used five site composites. Error bars show the standard error of the mean. The paper gives no exact early-date nutrient P values. On day 4, when only remnant pools remained, the authors report increases of 28% with nitrate, 12% with glucose and 55% with both, relative to the stream-water-only soil assay. Both nutrient main effects had P&lt;0.05 in the within-date two-way ANOVA. Figure 4b assigns the control a and all three amended arms b. The combined-arm increase is descriptive. The paper reports no interaction test result for this date. |

## Limits And Additional Notes

- These rates are acetylene-block assay results, expressed as µg N₂O-N g dry mass⁻¹ h⁻¹. Field nitrogen removal, ambient N₂O emission and a nitrate-by-glucose interaction were not estimated by these comparisons.
- One natural flood furnished repeated visits to the same five sites. The temporal comparison does not assign flood duration independently.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T205500Z-shatto-floodplain-soil-nutrient-additions-during-inundation
kind: record
repository: CultureBotAI/HabitatMech
title: Nutrient limitation of assayed floodplain soil denitrification during the Shatto
  Ditch flood
started_at: '2026-12-19T20:53:22.873808Z'
finished_at: '2026-12-19T20:55:00.597917Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the four arms and signs of the within-date differences
    against the original Figure 4b, its caption, Methods and Results. Checked prior
    curation and preserved the distinction between sites, cores and split assays.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The four soil assays had no detected nutrient effect on the first two flood
  sampling days. On day 4 the authors found nitrate and glucose effects on assayed
  denitrification. The comparison is between amended aliquots of fresh site composites
  within each date. The flood itself was observed at one constructed floodplain.
source:
  git_revision: d3a4a84ae0f1930b097458e41a401fe504c11896
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/floodplain.yaml
    sha256: d111891b0074a50adeaa818d0b8082bb568862d6f392d1a701824d1496643f93
    role: target
  - path: reviews/structured/20261213T044041Z-roley-six-soil-core-precision-followup/review.yaml
    sha256: cd0b3ceb97b3c0ec4ad4359f079ecc79fe7ea167f5b1d120a115d50c07ed9d51
    role: context
  - path: reviews/structured/20261219T183249Z-dongting-floodplain-soil-litter-water-and-microbial-biomass/review.yaml
    sha256: 3f290b99a7d659f98cce03f3ee2530cbe0fac7c3054fa6b843f1b7159c3dc370
    role: context
targets:
- target_id: habitatmech:GOLD.07fe1c5b62
  label: floodplain soil
  path: data/habitats/terrestrial/floodplain.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
scope:
  description: During the May 2010 flood at Shatto Ditch, Indiana, the authors sampled
    the upper 5 cm of soil from the constructed floodplain at five sites on days 1,
    2 and 4. For each sampling date they pooled cores within each site and split each
    site composite among four assays. All four received stream water. The nutrient
    treatments added nitrate, glucose, or both. The authors report 15 cores without
    specifying an unambiguous per-site allocation. Bottles split from one composite
    share the same field source.
  selection: The native owner represents sampled floodplain soil. The upper 5 cm of
    the constructed floodplain is the study material. The review selects the existing
    Roley graph in this record only.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.07fe1c5b62
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/floodplain_soil.yaml
  locator: floodplain_roley2012_streamwater_assay
  summary: The two existing edges document the base-flow comparison with and without
    stream water.
  snapshot_sha256: 80afdb4546175cebc29da99e02c6ac9ffed755e1f3f3eb6b1ac7fd717adc578b
  accessed_at: '2026-12-19T20:55:00.597917Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1029/2012JG001950
  locator: Roley et al., Experiment 2, Methods §2.4 [24], Results §3.2 [40], and Figure
    4b and caption (printed p. 9).
  summary: During the May 2010 flood at Shatto Ditch, Indiana, the authors sampled
    the upper 5 cm of soil from the constructed floodplain at five sites on days 1,
    2 and 4. For each sampling date they pooled cores within each site and split each
    site composite among four assays. All four received stream water. The nutrient
    treatments added nitrate, glucose, or both. The authors report 15 cores without
    specifying an unambiguous per-site allocation. Bottles split from one composite
    share the same field source. Figure 4b shows all four treatment means in group
    a on day 1 and again on day 2. At neither date did the authors detect a nutrient
    limitation of assayed soil denitrification. Each within-date comparison used five
    site composites. Error bars show the standard error of the mean. The paper gives
    no exact early-date nutrient P values. On day 4, when only remnant pools remained,
    the authors report increases of 28% with nitrate, 12% with glucose and 55% with
    both, relative to the stream-water-only soil assay. Both nutrient main effects
    had P<0.05 in the within-date two-way ANOVA. Figure 4b assigns the control a and
    all three amended arms b. The combined-arm increase is descriptive. The paper
    reports no interaction test result for this date.
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
  accessed_at: '2026-12-19T20:55:00.597917Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/floodplain.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-iowa-traced-denitrification/.temp/shatto-floodplain-soil-nutrient-additions-during-inundation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-iowa-traced-denitrification/.temp/shatto-floodplain-soil-nutrient-additions-during-inundation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-iowa-traced-denitrification/.temp/shatto-floodplain-soil-nutrient-additions-during-inundation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Did added nitrate or glucose change denitrification in soil collected early
    and late in the May 2010 flood?
  outcome: concern
  summary: During the May 2010 flood at Shatto Ditch, Indiana, the authors sampled
    the upper 5 cm of soil from the constructed floodplain at five sites on days 1,
    2 and 4. For each sampling date they pooled cores within each site and split each
    site composite among four assays. All four received stream water. The nutrient
    treatments added nitrate, glucose, or both. The authors report 15 cores without
    specifying an unambiguous per-site allocation. Bottles split from one composite
    share the same field source. Figure 4b shows all four treatment means in group
    a on day 1 and again on day 2. At neither date did the authors detect a nutrient
    limitation of assayed soil denitrification. Each within-date comparison used five
    site composites. Error bars show the standard error of the mean. The paper gives
    no exact early-date nutrient P values. On day 4, when only remnant pools remained,
    the authors report increases of 28% with nitrate, 12% with glucose and 55% with
    both, relative to the stream-water-only soil assay. Both nutrient main effects
    had P<0.05 in the within-date two-way ANOVA. Figure 4b assigns the control a and
    all three amended arms b. The combined-arm increase is descriptive. The paper
    reports no interaction test result for this date. These rates are acetylene-block
    assay results, expressed as µg N₂O-N g dry mass⁻¹ h⁻¹. Field nitrogen removal,
    ambient N₂O emission and a nitrate-by-glucose interaction were not estimated by
    these comparisons.
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: shatto-floodplain-soil-nutrient-additions-during-inundation
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The existing Roley graph omits the changing response to nitrate and glucose
    during inundation
  description: The four soil assays had no detected nutrient effect on the first two
    flood sampling days. On day 4 the authors found nitrate and glucose effects on
    assayed denitrification. The comparison is between amended aliquots of fresh site
    composites within each date. The flood itself was observed at one constructed
    floodplain.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the existing graph with the early null and day-4 nutrient effects
    in site-composite assays.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the base-flow measurements, sampling clarification and five other floodplain
    soil graphs.
  - Check days 1, 2 and 4, stream-water control, three amended arms, within-date comparisons
    and uncertainty against Figure 4b and paragraph 40.
  - Keep assay rates distinct from natural gaseous flux and avoid attributing the
    combined-arm increase to synergy.
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
limitations:
- These rates are acetylene-block assay results, expressed as µg N₂O-N g dry mass⁻¹
  h⁻¹. Field nitrogen removal, ambient N₂O emission and a nitrate-by-glucose interaction
  were not estimated by these comparisons.
- One natural flood furnished repeated visits to the same five sites. The temporal
  comparison does not assign flood duration independently.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T044041Z-roley-six-soil-core-precision-followup
  relationship: follows_up
```
