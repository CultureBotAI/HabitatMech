# Bacterial community profiles from nutrient-treated Barcelona creosote soil

- Review: 20261219T174936Z-barcelona-creosote-soil-pooled-bacterial-community
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T17:47:44.268456Z
- Finished UTC: 2026-12-19T17:49:36.445071Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At days 21 and 45, the nutrient-treated soil had 19–22 detected bacterial fingerprint bands versus 22–24 in the matched comparison. The authors found a treatment difference across visits in scores on the second principal component of the band profiles.

## Scope And Provenance

The bacterial fingerprint and ordination measurements for the 2M and 4M arms of the existing Viñas soil microcosm comparison.

Selection: Creosote-contaminated surface soil field composite used in the existing Viñas graph on ENVO:00002117.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bca585f5122c5512447c7de7774264b2e732114b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002117 | data/habitats/terrestrial/creosote_contaminated_soil.yaml | generated | creosote contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002117 | The native validation passed. |
| overlay | passed | True | ENVO:00002117 | The native validation passed. |
| strict | passed | True | ENVO:00002117 | The native validation passed. |

## Scientific And Domain Assessments

### What community measurements accompany the chemical endpoints of the matched nutrient comparison?

evidence: concern. Targets: ENVO:00002117.

A single composite from the upper 20 cm of soil at a former wood-treatment site near Barcelona supplied three laboratory jars per treatment. Matched treatments 2M and 4M differed in nutrient addition. At the beginning and end of the 200-day experiment, correlations among individual replicate fingerprints exceeded 0.85. Each treatment profile in the time series used soil pooled in equal amounts from the three jars before DNA extraction. At days 21 and 45, the nutrient-treated soil had 19–22 detected bacterial fingerprint bands versus 22–24 in the matched comparison. The authors found a treatment difference across visits in scores on the second principal component of the band profiles.

## Findings

### F1: The nutrient graph omits the measured bacterial community profiles

minor / open / confirmed; issue key: barcelona-creosote-soil-pooled-bacterial-community.

A single composite from the upper 20 cm of soil at a former wood-treatment site near Barcelona supplied three laboratory jars per treatment. Matched treatments 2M and 4M differed in nutrient addition. At the beginning and end of the 200-day experiment, correlations among individual replicate fingerprints exceeded 0.85. Each treatment profile in the time series used soil pooled in equal amounts from the three jars before DNA extraction. At days 21 and 45, the nutrient-treated soil had 19–22 detected bacterial fingerprint bands versus 22–24 in the matched comparison. The authors found a treatment difference across visits in scores on the second principal component of the band profiles.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two bacterial community comparisons to the original nutrient-treatment graph and clarify the pooling of soil before fingerprinting.

- Preserve four existing edges, five nodes, three neighbouring studies and all earlier history.
- Separate the descriptive early band ranges from the reported test of scores on the second principal component.
- Identify the single field composite and pooled treatment profiles.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/creosote_contaminated_soil.yaml; creosote_contaminated_soil_vinas_nutrient_endpoint_contrasts | supports | The existing study represents the 2M and 4M comparison with four chemical and experimental-context edges. |
| E2 | PMID:16269736; Materials and Methods, replicate profiles and composite sampling | supports | A single composite from the upper 20 cm of soil at a former wood-treatment site near Barcelona supplied three laboratory jars per treatment. Matched treatments 2M and 4M differed in nutrient addition. At the beginning and end of the 200-day experiment, correlations among individual replicate fingerprints exceeded 0.85. Each treatment profile in the time series used soil pooled in equal amounts from the three jars before DNA extraction. |
| E3 | PMID:16269736; Results, DGGE profiles and Figure 2 | supports | Results and Figure 2. Across days 21 and 45 the pooled bacterial marker profiles contained 19–22 detected bands with nutrients (4M) and 22–24 without added nutrients (2M). The ranges overlap at 22. The authors give these counts descriptively and provide no date-specific test of the count difference. Bands measure fingerprint features and can include co-migrating sequences. Soil from three jars contributed to each treatment profile. |
| E4 | PMID:16269736; Results, principal-component analysis of the bacterial community and Figure 3 | supports | Results and Figure 3. The second principal component accounted for 24.0% of profile variation. Across sampling visits an ANOVA of scores on this axis distinguished 4M from 2M (P &lt; 0.05). The first component accounted for 35.9% and tracked both treatments relative to untreated soil across time. Each date contributes a single pooled soil profile per treatment. This comparison does not estimate between-jar variation or establish microbial mediation of hydrocarbon removal. |

## Limits And Additional Notes

- The three vessels per treatment shared one field composite. Pooling soil before DNA extraction prevents estimation of between-vessel variation for each treatment and date.
- Detected bands can include different sequences. Their number cannot establish species richness or abundance. The early count ranges overlap, and no day-specific test accompanies them.
- The reported ANOVA concerns scores on the second principal component across visits. Parallel changes in extractable hydrocarbon concentrations do not demonstrate microbial mediation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T174936Z-barcelona-creosote-soil-pooled-bacterial-community
kind: record
repository: CultureBotAI/HabitatMech
title: Bacterial community profiles from nutrient-treated Barcelona creosote soil
started_at: '2026-12-19T17:47:44.268456Z'
finished_at: '2026-12-19T17:49:36.445071Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the primary results, figure captions, sampling design
    and existing graph. Two independent readers checked pooling, band ranges and the
    scope of the ordination test.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At days 21 and 45, the nutrient-treated soil had 19–22 detected bacterial
  fingerprint bands versus 22–24 in the matched comparison. The authors found a treatment
  difference across visits in scores on the second principal component of the band
  profiles.
source:
  git_revision: bca585f5122c5512447c7de7774264b2e732114b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/creosote_contaminated_soil.yaml
    sha256: a856284a88382f5f0b278b5375829e0218c22b993cd0bcee877116d5826d687e
    role: target
  - path: reviews/structured/20261219T002749Z-creosote-contaminated-sandy-soil-and-thermal-desorption/review.yaml
    sha256: 11548c2aa228301d71fdc3b0a339904d74508edeb327813c950aca56a20cb98e
    role: context
targets:
- target_id: ENVO:00002117
  label: creosote contaminated soil
  path: data/habitats/terrestrial/creosote_contaminated_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
scope:
  description: The bacterial fingerprint and ordination measurements for the 2M and
    4M arms of the existing Viñas soil microcosm comparison.
  selection: Creosote-contaminated surface soil field composite used in the existing
    Viñas graph on ENVO:00002117.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002117
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/creosote_contaminated_soil.yaml
  locator: creosote_contaminated_soil_vinas_nutrient_endpoint_contrasts
  summary: The existing study represents the 2M and 4M comparison with four chemical
    and experimental-context edges.
  snapshot_sha256: 13a2b56dcc055efd974abafec32c3cfce1de11c5a9751fcff1f08c0d4ca8a014
  accessed_at: '2026-12-19T17:49:36.445071Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:16269736
  locator: Materials and Methods, replicate profiles and composite sampling
  summary: A single composite from the upper 20 cm of soil at a former wood-treatment
    site near Barcelona supplied three laboratory jars per treatment. Matched treatments
    2M and 4M differed in nutrient addition. At the beginning and end of the 200-day
    experiment, correlations among individual replicate fingerprints exceeded 0.85.
    Each treatment profile in the time series used soil pooled in equal amounts from
    the three jars before DNA extraction.
  snapshot_sha256: ef699acd181499315fdf819826ad743a61ff9b34543f0470e8ff7c85e96ea1fd
  accessed_at: '2026-12-19T17:49:36.445071Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:16269736
  locator: Results, DGGE profiles and Figure 2
  summary: Results and Figure 2. Across days 21 and 45 the pooled bacterial marker
    profiles contained 19–22 detected bands with nutrients (4M) and 22–24 without
    added nutrients (2M). The ranges overlap at 22. The authors give these counts
    descriptively and provide no date-specific test of the count difference. Bands
    measure fingerprint features and can include co-migrating sequences. Soil from
    three jars contributed to each treatment profile.
  snapshot_sha256: ef699acd181499315fdf819826ad743a61ff9b34543f0470e8ff7c85e96ea1fd
  accessed_at: '2026-12-19T17:49:36.445071Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:16269736
  locator: Results, principal-component analysis of the bacterial community and Figure
    3
  summary: Results and Figure 3. The second principal component accounted for 24.0%
    of profile variation. Across sampling visits an ANOVA of scores on this axis distinguished
    4M from 2M (P < 0.05). The first component accounted for 35.9% and tracked both
    treatments relative to untreated soil across time. Each date contributes a single
    pooled soil profile per treatment. This comparison does not estimate between-jar
    variation or establish microbial mediation of hydrocarbon removal.
  snapshot_sha256: ef699acd181499315fdf819826ad743a61ff9b34543f0470e8ff7c85e96ea1fd
  accessed_at: '2026-12-19T17:49:36.445071Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/creosote_contaminated_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/barcelona-creosote-soil-pooled-bacterial-community/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/barcelona-creosote-soil-pooled-bacterial-community/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/barcelona-creosote-soil-pooled-bacterial-community/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: What community measurements accompany the chemical endpoints of the matched
    nutrient comparison?
  outcome: concern
  summary: A single composite from the upper 20 cm of soil at a former wood-treatment
    site near Barcelona supplied three laboratory jars per treatment. Matched treatments
    2M and 4M differed in nutrient addition. At the beginning and end of the 200-day
    experiment, correlations among individual replicate fingerprints exceeded 0.85.
    Each treatment profile in the time series used soil pooled in equal amounts from
    the three jars before DNA extraction. At days 21 and 45, the nutrient-treated
    soil had 19–22 detected bacterial fingerprint bands versus 22–24 in the matched
    comparison. The authors found a treatment difference across visits in scores on
    the second principal component of the band profiles.
  target_ids:
  - ENVO:00002117
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: barcelona-creosote-soil-pooled-bacterial-community
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The nutrient graph omits the measured bacterial community profiles
  description: A single composite from the upper 20 cm of soil at a former wood-treatment
    site near Barcelona supplied three laboratory jars per treatment. Matched treatments
    2M and 4M differed in nutrient addition. At the beginning and end of the 200-day
    experiment, correlations among individual replicate fingerprints exceeded 0.85.
    Each treatment profile in the time series used soil pooled in equal amounts from
    the three jars before DNA extraction. At days 21 and 45, the nutrient-treated
    soil had 19–22 detected bacterial fingerprint bands versus 22–24 in the matched
    comparison. The authors found a treatment difference across visits in scores on
    the second principal component of the band profiles.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002117
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two bacterial community comparisons to the original nutrient-treatment
    graph and clarify the pooling of soil before fingerprinting.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve four existing edges, five nodes, three neighbouring studies and all earlier
    history.
  - Separate the descriptive early band ranges from the reported test of scores on
    the second principal component.
  - Identify the single field composite and pooled treatment profiles.
  target_ids:
  - ENVO:00002117
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- The three vessels per treatment shared one field composite. Pooling soil before
  DNA extraction prevents estimation of between-vessel variation for each treatment
  and date.
- Detected bands can include different sequences. Their number cannot establish species
  richness or abundance. The early count ranges overlap, and no day-specific test
  accompanies them.
- The reported ANOVA concerns scores on the second principal component across visits.
  Parallel changes in extractable hydrocarbon concentrations do not demonstrate microbial
  mediation.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T002749Z-creosote-contaminated-sandy-soil-and-thermal-desorption
  relationship: follows_up
```
