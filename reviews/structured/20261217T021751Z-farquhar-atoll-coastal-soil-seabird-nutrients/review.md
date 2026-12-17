# Seabird colonies and seasonal nutrient differences in coastal soil on Farquhar Atoll

- Review: 20261217T021751Z-farquhar-atoll-coastal-soil-seabird-nutrients
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T02:15:51.074815Z
- Finished UTC: 2026-12-17T02:17:51.068749Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The upper 5 cm of coastal soil in the red-footed booby and tern colonies was enriched in nitrogen-15 relative to the reference island in both seasons. The soil nutrient profile differed among islands and between the sampled wet and dry seasons.

## Scope And Provenance

Coastal surface soils on South Island, Goëlettes and North Island on Farquhar Atoll in the Seychelles.

Selection: All three islands contributed coastal surface soils from transects parallel to their lagoon shores.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2e7bf5092e2f0c0e1d448259bca8ee057f35b16c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b7fb94216a | data/habitats/terrestrial/coastal_soil.yaml | generated | coastal soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b7fb94216a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b7fb94216a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b7fb94216a | The native validation passed. |

## Scientific And Domain Assessments

### Colony-associated nitrogen isotope enrichment and seasonal variation in coastal surface soil

evidence: supported. Targets: habitatmech:GOLD.b7fb94216a.

On Farquhar Atoll, the investigators sampled the upper 5 cm of coastal soil along lagoon-shore transects in March and August 2022. They compared South Island red-footed booby colonies and the Goëlettes tern colony with North Island, which had few breeding seabirds. Surface soil was more enriched in nitrogen-15 in the booby colonies than at the reference site in both the wet and dry seasons (adjusted P = 0.04 in each season). The tern colony also had higher soil δ¹⁵N than the reference in both seasons (adjusted P = 0.008 and 0.01, respectively). The tern-colony soil had higher nutrient content in the multivariate comparison of soil properties with the reference island (adjusted P = 0.05) and with the booby island (adjusted P = 0.03). Across the island groups, the wet-season soil had lower nutrient content than the dry-season soil in the multivariate analysis of soil properties (PERMANOVA F₁,₃₅ = 7.01, P = 0.002).

## Findings

### F1: Colony soils were enriched in nitrogen-15 in both seasons

minor / open / confirmed; issue key: farquhar-atoll-coastal-soil-seabird-nutrients.

On Farquhar Atoll, the investigators sampled the upper 5 cm of coastal soil along lagoon-shore transects in March and August 2022. They compared South Island red-footed booby colonies and the Goëlettes tern colony with North Island, which had few breeding seabirds. Surface soil was more enriched in nitrogen-15 in the booby colonies than at the reference site in both the wet and dry seasons (adjusted P = 0.04 in each season). The tern colony also had higher soil δ¹⁵N than the reference in both seasons (adjusted P = 0.008 and 0.01, respectively). The tern-colony soil had higher nutrient content in the multivariate comparison of soil properties with the reference island (adjusted P = 0.05) and with the booby island (adjusted P = 0.03). Across the island groups, the wet-season soil had lower nutrient content than the dry-season soil in the multivariate analysis of soil properties (PERMANOVA F₁,₃₅ = 7.01, P = 0.002).

## Recommended Actions And Acceptance Checks

### ACT1

Add the field comparisons of seabird colony, isotope and seasonal nutrient observations on the three islands.

- Bind the observations to the top 5 cm of soil along the lagoon shore.
- Distinguish the isotope comparison from the multivariate soil nutrient analysis.
- Retain the one-island-per-group limitation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/coastal_soil.yaml; Native identity and source attestation | supports | All three islands contributed coastal surface soils from transects parallel to their lagoon shores. |
| E2 | https://doi.org/10.1111/btp.13354; Methods 2.2 and 2.4. | supports | On Farquhar Atoll, the investigators sampled the upper 5 cm of coastal soil along lagoon-shore transects in March and August 2022. They compared South Island red-footed booby colonies and the Goëlettes tern colony with North Island, which had few breeding seabirds. |
| E3 | https://doi.org/10.1111/btp.13354; Results 3.2 and Figure 1a. | supports | Surface soil was more enriched in nitrogen-15 in the booby colonies than at the reference site in both the wet and dry seasons (adjusted P = 0.04 in each season). The tern colony also had higher soil δ¹⁵N than the reference in both seasons (adjusted P = 0.008 and 0.01, respectively). |
| E4 | https://doi.org/10.1111/btp.13354; Results 3.3 and Figure 2, pairwise island comparisons. | supports | The tern-colony soil had higher nutrient content in the multivariate comparison of soil properties with the reference island (adjusted P = 0.05) and with the booby island (adjusted P = 0.03). |
| E5 | https://doi.org/10.1111/btp.13354; Results 3.3 and Figure 2, wet versus dry season. | supports | Across the island groups, the wet-season soil had lower nutrient content than the dry-season soil in the multivariate analysis of soil properties (PERMANOVA F₁,₃₅ = 7.01, P = 0.002). |

## Limits And Additional Notes

- Each colony group occurred on a different island. Colony identity, vegetation and island history can covary. South Island contributed coastal shrub habitat only.
- The investigators sampled the same transects during one wet and one dry season. The season comparison represents those two dates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T021751Z-farquhar-atoll-coastal-soil-seabird-nutrients
kind: record
repository: CultureBotAI/HabitatMech
title: Seabird colonies and seasonal nutrient differences in coastal soil on Farquhar
  Atoll
started_at: '2026-12-17T02:15:51.074815Z'
finished_at: '2026-12-17T02:17:51.068749Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the sampling design, isotopic comparisons and soil analyses
    in the publisher article and checked their interpretation against Figures 1 and
    2.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The upper 5 cm of coastal soil in the red-footed booby and tern colonies
  was enriched in nitrogen-15 relative to the reference island in both seasons. The
  soil nutrient profile differed among islands and between the sampled wet and dry
  seasons.
source:
  git_revision: 2e7bf5092e2f0c0e1d448259bca8ee057f35b16c
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/coastal_soil.yaml
    sha256: 25af94d462c0fd24d00dc25d69adc472b91d8e8e2b24a5335342978e2e93b42e
    role: target
  - path: reviews/structured/20261216T011056Z-tempest-applied-flood-window/review.yaml
    sha256: 12cef5cfeb75c0b8ba4a9c10974ee5a7376ffc83824de9d40ee0d0ba7ae56252
    role: context
targets:
- target_id: habitatmech:GOLD.b7fb94216a
  label: coastal soil
  path: data/habitats/terrestrial/coastal_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Authoritative study graph
scope:
  description: Coastal surface soils on South Island, Goëlettes and North Island on
    Farquhar Atoll in the Seychelles.
  selection: All three islands contributed coastal surface soils from transects parallel
    to their lagoon shores.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b7fb94216a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/coastal_soil.yaml
  locator: Native identity and source attestation
  summary: All three islands contributed coastal surface soils from transects parallel
    to their lagoon shores.
  snapshot_sha256: 25af94d462c0fd24d00dc25d69adc472b91d8e8e2b24a5335342978e2e93b42e
  accessed_at: '2026-12-17T02:17:51.068749Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/btp.13354
  locator: Methods 2.2 and 2.4.
  summary: On Farquhar Atoll, the investigators sampled the upper 5 cm of coastal
    soil along lagoon-shore transects in March and August 2022. They compared South
    Island red-footed booby colonies and the Goëlettes tern colony with North Island,
    which had few breeding seabirds.
  snapshot_sha256: 1f813a07495ad4b2094f26c1a0b9757d442711093d2dccde2bda2b4d554c5311
  accessed_at: '2026-12-17T02:17:51.068749Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/btp.13354
  locator: Results 3.2 and Figure 1a.
  summary: Surface soil was more enriched in nitrogen-15 in the booby colonies than
    at the reference site in both the wet and dry seasons (adjusted P = 0.04 in each
    season). The tern colony also had higher soil δ¹⁵N than the reference in both
    seasons (adjusted P = 0.008 and 0.01, respectively).
  snapshot_sha256: 1f813a07495ad4b2094f26c1a0b9757d442711093d2dccde2bda2b4d554c5311
  accessed_at: '2026-12-17T02:17:51.068749Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/btp.13354
  locator: Results 3.3 and Figure 2, pairwise island comparisons.
  summary: The tern-colony soil had higher nutrient content in the multivariate comparison
    of soil properties with the reference island (adjusted P = 0.05) and with the
    booby island (adjusted P = 0.03).
  snapshot_sha256: 1f813a07495ad4b2094f26c1a0b9757d442711093d2dccde2bda2b4d554c5311
  accessed_at: '2026-12-17T02:17:51.068749Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/btp.13354
  locator: Results 3.3 and Figure 2, wet versus dry season.
  summary: Across the island groups, the wet-season soil had lower nutrient content
    than the dry-season soil in the multivariate analysis of soil properties (PERMANOVA
    F₁,₃₅ = 7.01, P = 0.002).
  snapshot_sha256: 1f813a07495ad4b2094f26c1a0b9757d442711093d2dccde2bda2b4d554c5311
  accessed_at: '2026-12-17T02:17:51.068749Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/coastal_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/farquhar-atoll-coastal-soil-seabird-nutrients/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/farquhar-atoll-coastal-soil-seabird-nutrients/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/farquhar-atoll-coastal-soil-seabird-nutrients/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Colony-associated nitrogen isotope enrichment and seasonal variation in coastal
    surface soil
  outcome: supported
  summary: On Farquhar Atoll, the investigators sampled the upper 5 cm of coastal
    soil along lagoon-shore transects in March and August 2022. They compared South
    Island red-footed booby colonies and the Goëlettes tern colony with North Island,
    which had few breeding seabirds. Surface soil was more enriched in nitrogen-15
    in the booby colonies than at the reference site in both the wet and dry seasons
    (adjusted P = 0.04 in each season). The tern colony also had higher soil δ¹⁵N
    than the reference in both seasons (adjusted P = 0.008 and 0.01, respectively).
    The tern-colony soil had higher nutrient content in the multivariate comparison
    of soil properties with the reference island (adjusted P = 0.05) and with the
    booby island (adjusted P = 0.03). Across the island groups, the wet-season soil
    had lower nutrient content than the dry-season soil in the multivariate analysis
    of soil properties (PERMANOVA F₁,₃₅ = 7.01, P = 0.002).
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: farquhar-atoll-coastal-soil-seabird-nutrients
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Colony soils were enriched in nitrogen-15 in both seasons
  description: On Farquhar Atoll, the investigators sampled the upper 5 cm of coastal
    soil along lagoon-shore transects in March and August 2022. They compared South
    Island red-footed booby colonies and the Goëlettes tern colony with North Island,
    which had few breeding seabirds. Surface soil was more enriched in nitrogen-15
    in the booby colonies than at the reference site in both the wet and dry seasons
    (adjusted P = 0.04 in each season). The tern colony also had higher soil δ¹⁵N
    than the reference in both seasons (adjusted P = 0.008 and 0.01, respectively).
    The tern-colony soil had higher nutrient content in the multivariate comparison
    of soil properties with the reference island (adjusted P = 0.05) and with the
    booby island (adjusted P = 0.03). Across the island groups, the wet-season soil
    had lower nutrient content than the dry-season soil in the multivariate analysis
    of soil properties (PERMANOVA F₁,₃₅ = 7.01, P = 0.002).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field comparisons of seabird colony, isotope and seasonal nutrient
    observations on the three islands.
  finding_ids:
  - F1
  acceptance_checks:
  - Bind the observations to the top 5 cm of soil along the lagoon shore.
  - Distinguish the isotope comparison from the multivariate soil nutrient analysis.
  - Retain the one-island-per-group limitation.
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Authoritative study graph
limitations:
- Each colony group occurred on a different island. Colony identity, vegetation and
  island history can covary. South Island contributed coastal shrub habitat only.
- The investigators sampled the same transects during one wet and one dry season.
  The season comparison represents those two dates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T011056Z-tempest-applied-flood-window
  relationship: The TEMPEST review covered coastal forest soils in Maryland. This
    study compares seabird colonies, a reference island and two seasons on Farquhar
    Atoll.
```
