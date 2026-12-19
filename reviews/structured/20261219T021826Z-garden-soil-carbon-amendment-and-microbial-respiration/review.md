# Carbon additions produced a transient microbial respiration response in garden soil

- Review: 20261219T021826Z-garden-soil-carbon-amendment-and-microbial-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:12:19.344788Z
- Finished UTC: 2026-12-19T02:18:26.633483Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Glucose increased respiration in garden soil on the first day, both alone and with added nitrogen. The glucose-treated soils approached the control rate by day 54. Gelatine produced a later respiratory peak.

## Scope And Provenance

Meidute, Demoling and Bååth identify the experimental material as garden soil. The aliquots came from one soil, with water pH 6.5, 15.4% organic matter and 20% moisture. Its collection locality is unspecified in the accessible experimental description. The experiment is independent of the GOLD and PREGO attestations of the garden soil record. The early fold changes describe measured respiration relative to the corresponding control. The available text gives no pairwise P value or uncertainty for those folds. Day 54 similarity is descriptive. No source-specific isotope tracing establishes whether the extra carbon dioxide came from added carbon or pre-existing soil carbon.

Selection: Meidute, Demoling and Bååth identify the experimental material as garden soil. The aliquots came from one soil, with water pH 6.5, 15.4% organic matter and 20% moisture. Its collection locality is unspecified in the accessible experimental description. The experiment is independent of the GOLD and PREGO attestations of the garden soil record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9227ed42f1daf75de749a371785f25ccf11ad961.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002263 | data/habitats/terrestrial/garden_soil.yaml | generated | garden soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002263 | The native validation passed. |
| overlay | passed | True | ENVO:00002263 | The native validation passed. |
| strict | passed | True | ENVO:00002263 | The native validation passed. |

## Scientific And Domain Assessments

### Carbon additions produced a transient microbial respiration response in garden soil

evidence: supported. Targets: ENVO:00002263.

Meidute et al. describe garden soil with pH 6.5 in water, 15.4% organic matter and 20% moisture. Seven treatments used duplicate bottles of the same soil. The comparison group received the talc carrier without an added substrate. The investigators used soil respiration to quantify the metabolic response of the garden soil community. Figure 1 compares the first-day rate for each glucose treatment with the substrate-free control. Results, respiration rate, Figure 1A–B. On the first day the soil receiving glucose alone respired at approximately 10 times the rate of the contemporaneous control. This ratio is dimensionless and describes the total soil response. Results, respiration rate, Figure 1A–B. On the first day the rate with glucose and added nitrogen exceeded 15 times the control rate. Duplicate treatment bottles sampled one garden soil. The text provides no direct statistical test of this arm against glucose alone. In the gelatine arm, respiration peaked on day 4 and later declined to the control level. Meidute et al. compare the timing with the immediate response to glucose. They give no numerical peak height for this arm in the available Results passage. After the initial increases, Meidute et al. describe the glucose and glucose-plus-nitrogen respiration rates as similar to the control at day 54. These are repeated observations of the same treatment groups. The original Results passage reports no equivalence test.

## Findings

### F1: The garden soil record lacks a controlled carbon-substrate respiration response

minor / open / confirmed; issue key: garden-soil-carbon-amendment-and-microbial-respiration.

The four graphs cover horticultural soil properties and nitrous oxide. This experiment directly compared the timing of microbial respiration in the same garden soil across organic substrate treatments.

## Recommended Actions And Acceptance Checks

### ACT1

Add the response of soil respiration to labile carbon while retaining the four prior garden soil studies.

- Preserve both native source attestations and all four existing study graphs.
- Differentiate the first-day response relative to the carrier control, the gelatine peak and the day-54 result.
- Keep soil, bottle and measurement units separate and preserve the limits of source-specific carbon attribution.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00002263; Exact garden soil, independently attested by GOLD and PREGO. | supports | Meidute, Demoling and Bååth identify the experimental material as garden soil. The aliquots came from one soil, with water pH 6.5, 15.4% organic matter and 20% moisture. Its collection locality is unspecified in the accessible experimental description. The experiment is independent of the GOLD and PREGO attestations of the garden soil record. |
| E2 | DOI:10.1016/j.soilbio.2008.05.011; Published original Methods and Results sections in the indexed publisher preview. | supports | Glucose increased respiration in garden soil on the first day, both alone and with added nitrogen. The glucose-treated soils approached the control rate by day 54. Gelatine produced a later respiratory peak. |
| E3 | DOI:10.1016/j.soilbio.2008.05.011; Soil and experimental setup and Respiration rate, Figures 1A–B cited by the authors. | supports | The investigators divided the garden soil among duplicate bottles for each of seven treatments. The comparison group received the same talc carrier without added substrate. The rates are repeated observations from one laboratory soil experiment. The early fold changes describe measured respiration relative to the corresponding control. The available text gives no pairwise P value or uncertainty for those folds. Day 54 similarity is descriptive. No source-specific isotope tracing establishes whether the extra carbon dioxide came from added carbon or pre-existing soil carbon. |
| E4 | reviews/structured/20261218T050210Z-heinersreuth-garden-soil-net-nitrous-oxide/review.yaml; Heinersreuth oxygen and soil nitrous oxide case. | supports | The controlled carbon-addition experiment directly measures a different gas and respiratory endpoint. |

## Limits And Additional Notes

- The early fold changes describe measured respiration relative to the corresponding control. The available text gives no pairwise P value or uncertainty for those folds. Day 54 similarity is descriptive. No source-specific isotope tracing establishes whether the extra carbon dioxide came from added carbon or pre-existing soil carbon.
- The investigators divided the garden soil among duplicate bottles for each of seven treatments. The comparison group received the same talc carrier without added substrate. The rates are repeated observations from one laboratory soil experiment.
- Only the visibly printed treatment descriptions and respiration comparisons. The complete article file and plot artwork were unavailable on the tested delivery routes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T021826Z-garden-soil-carbon-amendment-and-microbial-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon additions produced a transient microbial respiration response in garden
  soil
started_at: '2026-12-19T02:12:19.344788Z'
finished_at: '2026-12-19T02:18:26.633483Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary published Methods and Results visible in the
    publisher preview. An independent reader checked the treatment groups, day-one
    response and endpoint similarity. Numerical rates in absolute units were outside
    the available source extract.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Glucose increased respiration in garden soil on the first day, both alone
  and with added nitrogen. The glucose-treated soils approached the control rate by
  day 54. Gelatine produced a later respiratory peak.
source:
  git_revision: 9227ed42f1daf75de749a371785f25ccf11ad961
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/garden_soil.yaml
    sha256: 7a4c0a52f6eefe2b7bfad6998dde0d565428cebd62456929bcdf13a6d8e2670f
    role: target
  - path: reviews/structured/20261218T050210Z-heinersreuth-garden-soil-net-nitrous-oxide/review.yaml
    sha256: aef577b97d7866ff96f1dd062c37551e567db301bdf1171524b022d77976a244
    role: context
targets:
- target_id: ENVO:00002263
  label: garden soil
  path: data/habitats/terrestrial/garden_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
scope:
  description: Meidute, Demoling and Bååth identify the experimental material as garden
    soil. The aliquots came from one soil, with water pH 6.5, 15.4% organic matter
    and 20% moisture. Its collection locality is unspecified in the accessible experimental
    description. The experiment is independent of the GOLD and PREGO attestations
    of the garden soil record. The early fold changes describe measured respiration
    relative to the corresponding control. The available text gives no pairwise P
    value or uncertainty for those folds. Day 54 similarity is descriptive. No source-specific
    isotope tracing establishes whether the extra carbon dioxide came from added carbon
    or pre-existing soil carbon.
  selection: Meidute, Demoling and Bååth identify the experimental material as garden
    soil. The aliquots came from one soil, with water pH 6.5, 15.4% organic matter
    and 20% moisture. Its collection locality is unspecified in the accessible experimental
    description. The experiment is independent of the GOLD and PREGO attestations
    of the garden soil record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002263
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00002263
  locator: Exact garden soil, independently attested by GOLD and PREGO.
  summary: Meidute, Demoling and Bååth identify the experimental material as garden
    soil. The aliquots came from one soil, with water pH 6.5, 15.4% organic matter
    and 20% moisture. Its collection locality is unspecified in the accessible experimental
    description. The experiment is independent of the GOLD and PREGO attestations
    of the garden soil record.
  snapshot_sha256: 7a4c0a52f6eefe2b7bfad6998dde0d565428cebd62456929bcdf13a6d8e2670f
  accessed_at: '2026-12-19T02:18:26.633483Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2008.05.011
  locator: Published original Methods and Results sections in the indexed publisher
    preview.
  summary: Glucose increased respiration in garden soil on the first day, both alone
    and with added nitrogen. The glucose-treated soils approached the control rate
    by day 54. Gelatine produced a later respiratory peak.
  snapshot_sha256: b6bcff4761e460bd6a2a4286dcf0c1bdb28e731f054017db4f9a2fe3795eae78
  accessed_at: '2026-12-19T02:18:26.633483Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2008.05.011
  locator: Soil and experimental setup and Respiration rate, Figures 1A–B cited by
    the authors.
  summary: The investigators divided the garden soil among duplicate bottles for each
    of seven treatments. The comparison group received the same talc carrier without
    added substrate. The rates are repeated observations from one laboratory soil
    experiment. The early fold changes describe measured respiration relative to the
    corresponding control. The available text gives no pairwise P value or uncertainty
    for those folds. Day 54 similarity is descriptive. No source-specific isotope
    tracing establishes whether the extra carbon dioxide came from added carbon or
    pre-existing soil carbon.
  snapshot_sha256: 8f827427a9c3ab5d6c997dfdfea7d8d1011a971ac98161f28e39c46671dd5adc
  accessed_at: '2026-12-19T02:18:26.633483Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261218T050210Z-heinersreuth-garden-soil-net-nitrous-oxide/review.yaml
  locator: Heinersreuth oxygen and soil nitrous oxide case.
  summary: The controlled carbon-addition experiment directly measures a different
    gas and respiratory endpoint.
  snapshot_sha256: aef577b97d7866ff96f1dd062c37551e567db301bdf1171524b022d77976a244
  accessed_at: '2026-12-19T02:18:26.633483Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/garden-soil-carbon-amendment-and-microbial-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/garden-soil-carbon-amendment-and-microbial-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/garden-soil-carbon-amendment-and-microbial-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon additions produced a transient microbial respiration response in garden
    soil
  outcome: supported
  summary: Meidute et al. describe garden soil with pH 6.5 in water, 15.4% organic
    matter and 20% moisture. Seven treatments used duplicate bottles of the same soil.
    The comparison group received the talc carrier without an added substrate. The
    investigators used soil respiration to quantify the metabolic response of the
    garden soil community. Figure 1 compares the first-day rate for each glucose treatment
    with the substrate-free control. Results, respiration rate, Figure 1A–B. On the
    first day the soil receiving glucose alone respired at approximately 10 times
    the rate of the contemporaneous control. This ratio is dimensionless and describes
    the total soil response. Results, respiration rate, Figure 1A–B. On the first
    day the rate with glucose and added nitrogen exceeded 15 times the control rate.
    Duplicate treatment bottles sampled one garden soil. The text provides no direct
    statistical test of this arm against glucose alone. In the gelatine arm, respiration
    peaked on day 4 and later declined to the control level. Meidute et al. compare
    the timing with the immediate response to glucose. They give no numerical peak
    height for this arm in the available Results passage. After the initial increases,
    Meidute et al. describe the glucose and glucose-plus-nitrogen respiration rates
    as similar to the control at day 54. These are repeated observations of the same
    treatment groups. The original Results passage reports no equivalence test.
  target_ids:
  - ENVO:00002263
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: garden-soil-carbon-amendment-and-microbial-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The garden soil record lacks a controlled carbon-substrate respiration response
  description: The four graphs cover horticultural soil properties and nitrous oxide.
    This experiment directly compared the timing of microbial respiration in the same
    garden soil across organic substrate treatments.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002263
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the response of soil respiration to labile carbon while retaining
    the four prior garden soil studies.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both native source attestations and all four existing study graphs.
  - Differentiate the first-day response relative to the carrier control, the gelatine
    peak and the day-54 result.
  - Keep soil, bottle and measurement units separate and preserve the limits of source-specific
    carbon attribution.
  target_ids:
  - ENVO:00002263
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Authoritative study graph
limitations:
- The early fold changes describe measured respiration relative to the corresponding
  control. The available text gives no pairwise P value or uncertainty for those folds.
  Day 54 similarity is descriptive. No source-specific isotope tracing establishes
  whether the extra carbon dioxide came from added carbon or pre-existing soil carbon.
- The investigators divided the garden soil among duplicate bottles for each of seven
  treatments. The comparison group received the same talc carrier without added substrate.
  The rates are repeated observations from one laboratory soil experiment.
- Only the visibly printed treatment descriptions and respiration comparisons. The
  complete article file and plot artwork were unavailable on the tested delivery routes.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T050210Z-heinersreuth-garden-soil-net-nitrous-oxide
  relationship: The prior study concerned soil nitrous oxide and oxygen. This independent
    study examines community respiration.
```
