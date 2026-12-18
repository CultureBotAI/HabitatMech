# Final irrigation, soil water content and soil adhering to harvested tubers at Maragheh

- Review: 20261218T144046Z-maragheh-irrigation-and-soil-adhering-to-potato-tubers
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T14:39:40.485482Z
- Finished UTC: 2026-12-18T14:40:46.707428Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At one sandy loam field, irrigation five days before harvest left wetter soil and more dry mineral material per tonne of harvested tubers than irrigation fifteen days before harvest. The corresponding area-specific losses were calculated using tuber yield.

## Scope And Provenance

Independent 2017 field comparison of time since final irrigation, harvest moisture and adhering soil on manually harvested tubers.

Selection: The GOLD 5793 path ends in Stem tuber &gt; Soil. The investigators recovered mineral material attached to field-grown potato tubers. This Iranian experiment complements the Belgian ridge-soil survey already on the record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f365e37314aebf7d79a77909d3b2109ec6f45ea2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.61fa6361ee | data/habitats/host_associated/soil__ecf8b046.yaml | generated | stem tuber-associated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |

## Scientific And Domain Assessments

### Final irrigation, soil water content and soil adhering to harvested tubers at Maragheh

evidence: supported. Targets: habitatmech:GOLD.61fa6361ee.

At one sandy loam field at the University of Maragheh, the investigators recovered material adhering to manually harvested tubers in September 2017. Ten potato varieties occupied separate subplots within each main plot (Table 1 and §§2.2–2.5). Gravimetric water contents at 0–30 cm were 11.05, 5.85 and 4.68 g per 100 g at harvest, respectively five, ten and fifteen days after final irrigation (§§2.4.5, 2.5 and 3.1). The paper describes a randomized split-plot design with three replications, and also assigns the three schedules to plots 1–3. The number of independently irrigated plots per schedule is unclear. Results §3.1 reports 254 and 22 kg per tonne of net harvested tubers for the five- and fifteen-day schedules. Equation 1 includes dry adhering soil and rock fragments in the numerator. Manual harvest excluded separately lifted clods. The three-schedule omnibus test gave P &lt; 0.01. Cultivar and the cultivar-by-schedule interaction had no detected effect on the ratio. Results §3.1 reports estimated losses of 2.6 and 0.23 tonnes per hectare per harvest for the five- and fifteen-day schedules. Equation 2 scales the recovered mineral material per tonne of tubers by net tuber yield. The overall irrigation effect had P &lt; 0.01 and the cultivar effect had P &lt; 0.05. The interaction was nonsignificant.

## Findings

### F1: The existing tuber soil studies lack a controlled final-irrigation comparison at harvest

minor / open / confirmed; issue key: maragheh-irrigation-and-soil-adhering-to-potato-tubers.

At one sandy loam field, irrigation five days before harvest left wetter soil and more dry mineral material per tonne of harvested tubers than irrigation fifteen days before harvest. The corresponding area-specific losses were calculated using tuber yield.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Maragheh irrigation, soil water and adhering soil comparison with its mass and area denominators.

- Check field material, analytical denominators, water readings and the two irrigation endpoints against the original.
- Keep cultivar subplots distinct from irrigation units and check the limits of the tests.
- Verify the previously curated field graphs, source identity and five native outputs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/soil__ecf8b046.yaml; GOLD 5793 and three existing study graphs | supports | The GOLD 5793 path ends in Stem tuber &gt; Soil. The investigators recovered mineral material attached to field-grown potato tubers. This Iranian experiment complements the Belgian ridge-soil survey already on the record. |
| E2 | https://doi.org/10.34734/FZJ-2024-03379; Table 1 and §§2.2–2.4.1, pp. 75–76 | supports | At one sandy loam field at the University of Maragheh, the investigators recovered material adhering to manually harvested tubers in September 2017. Ten potato varieties occupied separate subplots within each main plot (Table 1 and §§2.2–2.5). |
| E3 | https://doi.org/10.34734/FZJ-2024-03379; §§2.4.5 and 2.5 and §3.1 p. 77, harvest water series | supports | Gravimetric water contents at 0–30 cm were 11.05, 5.85 and 4.68 g per 100 g at harvest, respectively five, ten and fifteen days after final irrigation (§§2.4.5, 2.5 and 3.1). The paper describes a randomized split-plot design with three replications, and also assigns the three schedules to plots 1–3. The number of independently irrigated plots per schedule is unclear. |
| E4 | https://doi.org/10.34734/FZJ-2024-03379; §2.4.1 Eq. 1 and §3.1 p. 77 adjacent to Fig. 2 | supports | Results §3.1 reports 254 and 22 kg per tonne of net harvested tubers for the five- and fifteen-day schedules. Equation 1 includes dry adhering soil and rock fragments in the numerator. Manual harvest excluded separately lifted clods. The three-schedule omnibus test gave P &lt; 0.01. Cultivar and the cultivar-by-schedule interaction had no detected effect on the ratio. |
| E5 | https://doi.org/10.34734/FZJ-2024-03379; §2.4.1 Eqs. 1–2 and §3.1 p. 77 adjacent to Fig. 2 | supports | Results §3.1 reports estimated losses of 2.6 and 0.23 tonnes per hectare per harvest for the five- and fifteen-day schedules. Equation 2 scales the recovered mineral material per tonne of tubers by net tuber yield. The overall irrigation effect had P &lt; 0.01 and the cultivar effect had P &lt; 0.05. The interaction was nonsignificant. |

## Limits And Additional Notes

- The three-replication design and assignment of schedules to plots 1–3 leave main-plot replication unclear. The ten cultivar subplots do not establish ten independent water treatments.
- The loss ratio includes rock fragments under Eq. 1. The authors inferred the adhesion mechanism without measuring a force.
- The authors estimated per-area removal from net tuber yield. The original snapshot is an extract of the article text. Quantity transcriptions use Results §3.1.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T144046Z-maragheh-irrigation-and-soil-adhering-to-potato-tubers
kind: record
repository: CultureBotAI/HabitatMech
title: Final irrigation, soil water content and soil adhering to harvested tubers
  at Maragheh
started_at: '2026-12-18T14:39:40.485482Z'
finished_at: '2026-12-18T14:40:46.707428Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the deposited original and checked its physical outcomes
    in Methods §§2.2–2.5 and Results §3.1. A second reader checked the mass denominator
    and main-plot ambiguity.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At one sandy loam field, irrigation five days before harvest left wetter
  soil and more dry mineral material per tonne of harvested tubers than irrigation
  fifteen days before harvest. The corresponding area-specific losses were calculated
  using tuber yield.
source:
  git_revision: f365e37314aebf7d79a77909d3b2109ec6f45ea2
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/soil__ecf8b046.yaml
    sha256: 53b645c30431244de403fd05f6eceb12b5c681c0ee16235eb731dafb2e2c4818
    role: target
  - path: reviews/structured/20261217T113245Z-castletownroche-potato-tuber-soil-sulfur/review.yaml
    sha256: cc21a1a953f1b3c9a70a7fa8ec78556241810b94bac227ad2e087df50bb7055b
    role: context
targets:
- target_id: habitatmech:GOLD.61fa6361ee
  label: stem tuber-associated soil
  path: data/habitats/host_associated/soil__ecf8b046.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
scope:
  description: Independent 2017 field comparison of time since final irrigation, harvest
    moisture and adhering soil on manually harvested tubers.
  selection: The GOLD 5793 path ends in Stem tuber > Soil. The investigators recovered
    mineral material attached to field-grown potato tubers. This Iranian experiment
    complements the Belgian ridge-soil survey already on the record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.61fa6361ee
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/soil__ecf8b046.yaml
  locator: GOLD 5793 and three existing study graphs
  summary: The GOLD 5793 path ends in Stem tuber > Soil. The investigators recovered
    mineral material attached to field-grown potato tubers. This Iranian experiment
    complements the Belgian ridge-soil survey already on the record.
  snapshot_sha256: 53b645c30431244de403fd05f6eceb12b5c681c0ee16235eb731dafb2e2c4818
  accessed_at: '2026-12-18T14:40:46.707428Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.34734/FZJ-2024-03379
  locator: Table 1 and §§2.2–2.4.1, pp. 75–76
  summary: At one sandy loam field at the University of Maragheh, the investigators
    recovered material adhering to manually harvested tubers in September 2017. Ten
    potato varieties occupied separate subplots within each main plot (Table 1 and
    §§2.2–2.5).
  snapshot_sha256: c35d91eb6fb96c0287c371bf20c6c4dd79aadaf6f341629dbc26c91851d03864
  accessed_at: '2026-12-18T14:40:46.707428Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.34734/FZJ-2024-03379
  locator: §§2.4.5 and 2.5 and §3.1 p. 77, harvest water series
  summary: Gravimetric water contents at 0–30 cm were 11.05, 5.85 and 4.68 g per 100
    g at harvest, respectively five, ten and fifteen days after final irrigation (§§2.4.5,
    2.5 and 3.1). The paper describes a randomized split-plot design with three replications,
    and also assigns the three schedules to plots 1–3. The number of independently
    irrigated plots per schedule is unclear.
  snapshot_sha256: c35d91eb6fb96c0287c371bf20c6c4dd79aadaf6f341629dbc26c91851d03864
  accessed_at: '2026-12-18T14:40:46.707428Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.34734/FZJ-2024-03379
  locator: §2.4.1 Eq. 1 and §3.1 p. 77 adjacent to Fig. 2
  summary: Results §3.1 reports 254 and 22 kg per tonne of net harvested tubers for
    the five- and fifteen-day schedules. Equation 1 includes dry adhering soil and
    rock fragments in the numerator. Manual harvest excluded separately lifted clods.
    The three-schedule omnibus test gave P < 0.01. Cultivar and the cultivar-by-schedule
    interaction had no detected effect on the ratio.
  snapshot_sha256: c35d91eb6fb96c0287c371bf20c6c4dd79aadaf6f341629dbc26c91851d03864
  accessed_at: '2026-12-18T14:40:46.707428Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.34734/FZJ-2024-03379
  locator: §2.4.1 Eqs. 1–2 and §3.1 p. 77 adjacent to Fig. 2
  summary: Results §3.1 reports estimated losses of 2.6 and 0.23 tonnes per hectare
    per harvest for the five- and fifteen-day schedules. Equation 2 scales the recovered
    mineral material per tonne of tubers by net tuber yield. The overall irrigation
    effect had P < 0.01 and the cultivar effect had P < 0.05. The interaction was
    nonsignificant.
  snapshot_sha256: c35d91eb6fb96c0287c371bf20c6c4dd79aadaf6f341629dbc26c91851d03864
  accessed_at: '2026-12-18T14:40:46.707428Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/soil__ecf8b046.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/maragheh-irrigation-and-soil-adhering-to-potato-tubers/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/maragheh-irrigation-and-soil-adhering-to-potato-tubers/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/maragheh-irrigation-and-soil-adhering-to-potato-tubers/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Final irrigation, soil water content and soil adhering to harvested tubers
    at Maragheh
  outcome: supported
  summary: At one sandy loam field at the University of Maragheh, the investigators
    recovered material adhering to manually harvested tubers in September 2017. Ten
    potato varieties occupied separate subplots within each main plot (Table 1 and
    §§2.2–2.5). Gravimetric water contents at 0–30 cm were 11.05, 5.85 and 4.68 g
    per 100 g at harvest, respectively five, ten and fifteen days after final irrigation
    (§§2.4.5, 2.5 and 3.1). The paper describes a randomized split-plot design with
    three replications, and also assigns the three schedules to plots 1–3. The number
    of independently irrigated plots per schedule is unclear. Results §3.1 reports
    254 and 22 kg per tonne of net harvested tubers for the five- and fifteen-day
    schedules. Equation 1 includes dry adhering soil and rock fragments in the numerator.
    Manual harvest excluded separately lifted clods. The three-schedule omnibus test
    gave P < 0.01. Cultivar and the cultivar-by-schedule interaction had no detected
    effect on the ratio. Results §3.1 reports estimated losses of 2.6 and 0.23 tonnes
    per hectare per harvest for the five- and fifteen-day schedules. Equation 2 scales
    the recovered mineral material per tonne of tubers by net tuber yield. The overall
    irrigation effect had P < 0.01 and the cultivar effect had P < 0.05. The interaction
    was nonsignificant.
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: maragheh-irrigation-and-soil-adhering-to-potato-tubers
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing tuber soil studies lack a controlled final-irrigation comparison
    at harvest
  description: At one sandy loam field, irrigation five days before harvest left wetter
    soil and more dry mineral material per tonne of harvested tubers than irrigation
    fifteen days before harvest. The corresponding area-specific losses were calculated
    using tuber yield.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Maragheh irrigation, soil water and adhering soil comparison
    with its mass and area denominators.
  finding_ids:
  - F1
  acceptance_checks:
  - Check field material, analytical denominators, water readings and the two irrigation
    endpoints against the original.
  - Keep cultivar subplots distinct from irrigation units and check the limits of
    the tests.
  - Verify the previously curated field graphs, source identity and five native outputs.
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
limitations:
- The three-replication design and assignment of schedules to plots 1–3 leave main-plot
  replication unclear. The ten cultivar subplots do not establish ten independent
  water treatments.
- The loss ratio includes rock fragments under Eq. 1. The authors inferred the adhesion
  mechanism without measuring a force.
- The authors estimated per-area removal from net tuber yield. The original snapshot
  is an extract of the article text. Quantity transcriptions use Results §3.1.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T113245Z-castletownroche-potato-tuber-soil-sulfur
  relationship: The predecessor covers sulfur assimilation potential in Irish tuber
    soil. Its review concerns an independent experiment.
```
