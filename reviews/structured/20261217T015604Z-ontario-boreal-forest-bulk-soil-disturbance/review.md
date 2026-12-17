# Soil community succession in jack pine stands following wildfire and clearcut harvest

- Review: 20261217T015604Z-ontario-boreal-forest-bulk-soil-disturbance
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:54:09.088253Z
- Finished UTC: 2026-12-17T01:56:04.324096Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bacterial composition differed between full-tree clearcut and wildfire stands at establishment. From crown closure through late self-thinning, stage-matched tests did not detect a difference. Fungal composition differed between clearcut and wildfire stands at all four comparable stages, from establishment through late self-thinning (adjusted P &lt; 0.05).

## Scope And Provenance

Northwestern Ontario jack pine stands sampled in 2017.

Selection: The investigators explicitly sampled bulk soil and combined data across layers to describe each site.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 84f47e98958c689df0bbd53df8c02d7aa7f8449d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a964ef903a | data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml | generated | boreal forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.a964ef903a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.a964ef903a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.a964ef903a | The native validation passed. |

## Scientific And Domain Assessments

### Soil bacterial and fungal communities across clearcut and wildfire stand chronosequences

evidence: supported. Targets: habitatmech:GOLD.a964ef903a.

In 2017, investigators sampled jack pine stands in northwestern Ontario. They pooled three bulk-soil replicates per site within each layer and combined sequence data across bryophyte, organic and upper mineral layers to compare communities. Bacterial composition differed between full-tree clearcut and wildfire stands at establishment. From crown closure through late self-thinning, stage-matched tests did not detect a difference. Fungal composition differed between clearcut and wildfire stands at all four comparable stages, from establishment through late self-thinning (adjusted P &lt; 0.05). Clearcut stands had higher bacterial and fungal sequence-variant richness at establishment and early self-thinning than wildfire stands at the same stages (adjusted P &lt; 0.05).

## Findings

### F1: Disturbance histories distinguished fungal communities through late self-thinning

minor / open / confirmed; issue key: ontario-boreal-forest-bulk-soil-disturbance.

In 2017, investigators sampled jack pine stands in northwestern Ontario. They pooled three bulk-soil replicates per site within each layer and combined sequence data across bryophyte, organic and upper mineral layers to compare communities. Bacterial composition differed between full-tree clearcut and wildfire stands at establishment. From crown closure through late self-thinning, stage-matched tests did not detect a difference. Fungal composition differed between clearcut and wildfire stands at all four comparable stages, from establishment through late self-thinning (adjusted P &lt; 0.05). Clearcut stands had higher bacterial and fungal sequence-variant richness at establishment and early self-thinning than wildfire stands at the same stages (adjusted P &lt; 0.05).

## Recommended Actions And Acceptance Checks

### ACT1

Add stage-matched field comparisons of bacterial and fungal community composition after wildfire and clearcut harvest.

- Verify bulk-soil sampling and layer pooling.
- Compare disturbance histories at matched stages.
- Distinguish composition, richness and abundance.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml; Native identity and source attestation | supports | The investigators explicitly sampled bulk soil and combined data across layers to describe each site. |
| E2 | https://doi.org/10.1038/s41598-025-16373-y; Methods, Soil sampling and laboratory analysis and Bioinformatic methods, and Figure 1a. | supports | In 2017, investigators sampled jack pine stands in northwestern Ontario. They pooled three bulk-soil replicates per site within each layer and combined sequence data across bryophyte, organic and upper mineral layers to compare communities. |
| E3 | https://doi.org/10.1038/s41598-025-16373-y; Results, Figure 3a, stage-matched bacterial composition. | supports | Bacterial composition differed between full-tree clearcut and wildfire stands at establishment. From crown closure through late self-thinning, stage-matched tests did not detect a difference. |
| E4 | https://doi.org/10.1038/s41598-025-16373-y; Results, Figure 3a, stage-matched fungal composition. | supports | Fungal composition differed between clearcut and wildfire stands at all four comparable stages, from establishment through late self-thinning (adjusted P &lt; 0.05). |
| E5 | https://doi.org/10.1038/s41598-025-16373-y; Results, Figure 2a, stage-matched sequence-variant richness. | supports | Clearcut stands had higher bacterial and fungal sequence-variant richness at establishment and early self-thinning than wildfire stands at the same stages (adjusted P &lt; 0.05). |

## Limits And Additional Notes

- Investigators sampled different stands in each age class in 2017. Disturbance history and site conditions can covary.
- A stage-matched test with P ≥ 0.05 leaves the size of any residual difference uncertain.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T015604Z-ontario-boreal-forest-bulk-soil-disturbance
kind: record
repository: CultureBotAI/HabitatMech
title: Soil community succession in jack pine stands following wildfire and clearcut
  harvest
started_at: '2026-12-17T01:54:09.088253Z'
finished_at: '2026-12-17T01:56:04.324096Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher PDF and checked pooling, stage definitions,
    comparison groups and significance codes in Figures 1–3.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Bacterial composition differed between full-tree clearcut and wildfire stands
  at establishment. From crown closure through late self-thinning, stage-matched tests
  did not detect a difference. Fungal composition differed between clearcut and wildfire
  stands at all four comparable stages, from establishment through late self-thinning
  (adjusted P < 0.05).
source:
  git_revision: 84f47e98958c689df0bbd53df8c02d7aa7f8449d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
    sha256: 13ffa6a74c58ca405798053982138a97b7a6e6d58c63d1d62f80197b90c37487
    role: target
  - path: reviews/structured/20261216T125026Z-sodankyla-boreal-bulk-soil-respiration/review.yaml
    sha256: 46d9b79446fece15a3254cb400d799f923450b4c64090b397a517de7ce469445
    role: context
targets:
- target_id: habitatmech:GOLD.a964ef903a
  label: boreal forest bulk soil
  path: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    role: Authoritative study graph
scope:
  description: Northwestern Ontario jack pine stands sampled in 2017.
  selection: The investigators explicitly sampled bulk soil and combined data across
    layers to describe each site.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a964ef903a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
  locator: Native identity and source attestation
  summary: The investigators explicitly sampled bulk soil and combined data across
    layers to describe each site.
  snapshot_sha256: 13ffa6a74c58ca405798053982138a97b7a6e6d58c63d1d62f80197b90c37487
  accessed_at: '2026-12-17T01:56:04.324096Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-025-16373-y
  locator: Methods, Soil sampling and laboratory analysis and Bioinformatic methods,
    and Figure 1a.
  summary: In 2017, investigators sampled jack pine stands in northwestern Ontario.
    They pooled three bulk-soil replicates per site within each layer and combined
    sequence data across bryophyte, organic and upper mineral layers to compare communities.
  snapshot_sha256: 108f67fc6709f832415916683c4947aea3acd1b335f014830e0d9814ef42c9cb
  accessed_at: '2026-12-17T01:56:04.324096Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-025-16373-y
  locator: Results, Figure 3a, stage-matched bacterial composition.
  summary: Bacterial composition differed between full-tree clearcut and wildfire
    stands at establishment. From crown closure through late self-thinning, stage-matched
    tests did not detect a difference.
  snapshot_sha256: 108f67fc6709f832415916683c4947aea3acd1b335f014830e0d9814ef42c9cb
  accessed_at: '2026-12-17T01:56:04.324096Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-025-16373-y
  locator: Results, Figure 3a, stage-matched fungal composition.
  summary: Fungal composition differed between clearcut and wildfire stands at all
    four comparable stages, from establishment through late self-thinning (adjusted
    P < 0.05).
  snapshot_sha256: 108f67fc6709f832415916683c4947aea3acd1b335f014830e0d9814ef42c9cb
  accessed_at: '2026-12-17T01:56:04.324096Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-025-16373-y
  locator: Results, Figure 2a, stage-matched sequence-variant richness.
  summary: Clearcut stands had higher bacterial and fungal sequence-variant richness
    at establishment and early self-thinning than wildfire stands at the same stages
    (adjusted P < 0.05).
  snapshot_sha256: 108f67fc6709f832415916683c4947aea3acd1b335f014830e0d9814ef42c9cb
  accessed_at: '2026-12-17T01:56:04.324096Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a964ef903a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ontario-boreal-forest-bulk-soil-disturbance/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a964ef903a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ontario-boreal-forest-bulk-soil-disturbance/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ontario-boreal-forest-bulk-soil-disturbance/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a964ef903a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil bacterial and fungal communities across clearcut and wildfire stand
    chronosequences
  outcome: supported
  summary: In 2017, investigators sampled jack pine stands in northwestern Ontario.
    They pooled three bulk-soil replicates per site within each layer and combined
    sequence data across bryophyte, organic and upper mineral layers to compare communities.
    Bacterial composition differed between full-tree clearcut and wildfire stands
    at establishment. From crown closure through late self-thinning, stage-matched
    tests did not detect a difference. Fungal composition differed between clearcut
    and wildfire stands at all four comparable stages, from establishment through
    late self-thinning (adjusted P < 0.05). Clearcut stands had higher bacterial and
    fungal sequence-variant richness at establishment and early self-thinning than
    wildfire stands at the same stages (adjusted P < 0.05).
  target_ids:
  - habitatmech:GOLD.a964ef903a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: ontario-boreal-forest-bulk-soil-disturbance
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Disturbance histories distinguished fungal communities through late self-thinning
  description: In 2017, investigators sampled jack pine stands in northwestern Ontario.
    They pooled three bulk-soil replicates per site within each layer and combined
    sequence data across bryophyte, organic and upper mineral layers to compare communities.
    Bacterial composition differed between full-tree clearcut and wildfire stands
    at establishment. From crown closure through late self-thinning, stage-matched
    tests did not detect a difference. Fungal composition differed between clearcut
    and wildfire stands at all four comparable stages, from establishment through
    late self-thinning (adjusted P < 0.05). Clearcut stands had higher bacterial and
    fungal sequence-variant richness at establishment and early self-thinning than
    wildfire stands at the same stages (adjusted P < 0.05).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.a964ef903a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add stage-matched field comparisons of bacterial and fungal community
    composition after wildfire and clearcut harvest.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify bulk-soil sampling and layer pooling.
  - Compare disturbance histories at matched stages.
  - Distinguish composition, richness and abundance.
  target_ids:
  - habitatmech:GOLD.a964ef903a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    role: Authoritative study graph
limitations:
- Investigators sampled different stands in each age class in 2017. Disturbance history
  and site conditions can covary.
- A stage-matched test with P ≥ 0.05 leaves the size of any residual difference uncertain.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T125026Z-sodankyla-boreal-bulk-soil-respiration
  relationship: The previous graphs addressed nitrogen loss and respiration. The Ontario
    field comparison links disturbance history to succession of soil communities.
```
