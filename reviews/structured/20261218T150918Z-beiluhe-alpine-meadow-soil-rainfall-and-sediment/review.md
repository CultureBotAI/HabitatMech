# Simulated rainfall and sediment loss from alpine meadow soil blocks in the Beiluhe basin

- Review: 20261218T150918Z-beiluhe-alpine-meadow-soil-rainfall-and-sediment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T15:07:39.917858Z
- Finished UTC: 2026-12-18T15:09:18.276435Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Simulated rainfall detached sediment from alpine meadow soil blocks. Between 5 and 40 minutes, cumulative sediment mass rose from approximately 23 to 96 g in surface soil from bare patches and from 7 to 42 g in surface soil from vegetated patches.

## Scope And Provenance

Controlled rainfall erosion of intact alpine meadow soil blocks from two patch types and four depths at one Beiluhe field site.

Selection: Both frozen GOLD paths identify alpine soil. Jiang et al. collected intact soil blocks from bare and vegetated patches in an alpine meadow at 4,635 m in the Beiluhe basin.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1f429135618830f5ef69a6fe4d4db28cffd862b1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005741 | data/habitats/terrestrial/alpine_soil.yaml | generated | alpine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005741 | The native validation passed. |
| overlay | passed | True | ENVO:00005741 | The native validation passed. |
| strict | passed | True | ENVO:00005741 | The native validation passed. |

## Scientific And Domain Assessments

### Simulated rainfall and sediment loss from alpine meadow soil blocks in the Beiluhe basin

evidence: supported. Targets: ENVO:00005741.

Three field plots in one alpine meadow contained pre-existing bare and vegetated patches. The authors collected three intact blocks per patch, plot and depth at 5, 15, 30 and 50 cm. They exposed 100-g sub-blocks to one laboratory rain intensity of 10 mm per minute for 40 minutes. Field dye infiltration and modeled subsurface flow were separate analyses. The investigators collected sediment every five minutes and weighed its dry mass. Figure 6 shows cumulative grams. At 5, 35 and 40 minutes, the 0–10 cm blocks yielded approximately 23, 91 and 96 g from bare patches, versus 7, 38 and 42 g from vegetated patches. Successive readings share the same blocks. For the first five minutes the Results report 3.4 times as much surface-layer sediment from bare as from vegetated patches and a 3.1-fold ratio at 10–20 cm. The latter ratio disagrees with Figure 6, whose open circles show approximately 21–22 versus 9 g. Patch cover was observed in the field and all blocks received the same imposed rainfall. The authors report lower cumulative sediment yields from vegetated patches than from bare patches in the upper three layers. At 40–60 cm the 40-minute curves reach approximately 88 and 73 g in bare and vegetated soil, respectively. The reported comparison detected no patch difference at this depth. Methods describe a t test between patch types and give no P value for this time point.

## Findings

### F1: Alpine soil lacks the measured rainfall erosion comparison on intact Beiluhe soil blocks

minor / open / confirmed; issue key: beiluhe-alpine-meadow-soil-rainfall-and-sediment.

Simulated rainfall detached sediment from alpine meadow soil blocks. Between 5 and 40 minutes, cumulative sediment mass rose from approximately 23 to 96 g in surface soil from bare patches and from 7 to 42 g in surface soil from vegetated patches.

## Recommended Actions And Acceptance Checks

### ACT1

Add laboratory rainfall and directly weighed sediment from bare and vegetated alpine meadow soil blocks.

- Verify field site, original patch classification, soil-block mass, rainfall units and time intervals.
- Read the upper and deep curves independently, retain the disagreement between the 10–20 cm values and the prose ratio, and bound the deep null.
- Confirm reproduction of earlier graphs and all five native files.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/alpine_soil.yaml; Two alpine-soil GOLD paths and four previous graph studies | supports | Both frozen GOLD paths identify alpine soil. Jiang et al. collected intact soil blocks from bare and vegetated patches in an alpine meadow at 4,635 m in the Beiluhe basin. |
| E2 | https://doi.org/10.1016/j.scitotenv.2020.142338; Sections 2.2, 2.3, 2.7 and Fig. 1, pp. 2–5 | supports | Three field plots in one alpine meadow contained pre-existing bare and vegetated patches. The authors collected three intact blocks per patch, plot and depth at 5, 15, 30 and 50 cm. They exposed 100-g sub-blocks to one laboratory rain intensity of 10 mm per minute for 40 minutes. Field dye infiltration and modeled subsurface flow were separate analyses. |
| E3 | https://doi.org/10.1016/j.scitotenv.2020.142338; Section 2.7 and Fig. 6A–B, pp. 4–5 and 8, solid circles | supports | The investigators collected sediment every five minutes and weighed its dry mass. Figure 6 shows cumulative grams. At 5, 35 and 40 minutes, the 0–10 cm blocks yielded approximately 23, 91 and 96 g from bare patches, versus 7, 38 and 42 g from vegetated patches. Successive readings share the same blocks. |
| E4 | https://doi.org/10.1016/j.scitotenv.2020.142338; Section 3.3 and Fig. 6A–B, pp. 7–8, first closed and open circles | supports | For the first five minutes the Results report 3.4 times as much surface-layer sediment from bare as from vegetated patches and a 3.1-fold ratio at 10–20 cm. The latter ratio disagrees with Figure 6, whose open circles show approximately 21–22 versus 9 g. Patch cover was observed in the field and all blocks received the same imposed rainfall. |
| E5 | https://doi.org/10.1016/j.scitotenv.2020.142338; Sections 2.8 and 3.3, Fig. 6A–B, pp. 5, 7–8, deepest layer triangles | supports | The authors report lower cumulative sediment yields from vegetated patches than from bare patches in the upper three layers. At 40–60 cm the 40-minute curves reach approximately 88 and 73 g in bare and vegetated soil, respectively. The reported comparison detected no patch difference at this depth. Methods describe a t test between patch types and give no P value for this time point. |

## Limits And Additional Notes

- Patch cover and depth were pre-existing. The simulator applied one rain intensity. The design did not isolate effects of vegetation removal or rainfall intensity.
- The weights in Figure 6 are cumulative. Its sampled masses describe laboratory detachment from blocks. Field sediment export was unmeasured in this comparison.
- The 10–20 cm first-interval ratio in Results §3.3 disagrees with Figure 6. Figure 6 supplies curves without group-specific error bars.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T150918Z-beiluhe-alpine-meadow-soil-rainfall-and-sediment
kind: record
repository: CultureBotAI/HabitatMech
title: Simulated rainfall and sediment loss from alpine meadow soil blocks in the
  Beiluhe basin
started_at: '2026-12-18T15:07:39.917858Z'
finished_at: '2026-12-18T15:09:18.276435Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the institution-hosted original PDF, inspected its Figure
    6 and compared its first five-minute ratios with Results §3.3. A second reader
    independently checked the plotted values and the deepest-layer null.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Simulated rainfall detached sediment from alpine meadow soil blocks. Between
  5 and 40 minutes, cumulative sediment mass rose from approximately 23 to 96 g in
  surface soil from bare patches and from 7 to 42 g in surface soil from vegetated
  patches.
source:
  git_revision: 1f429135618830f5ef69a6fe4d4db28cffd862b1
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/alpine_soil.yaml
    sha256: bb9c13961b09d7c970e8eec4697236186dac1d632e0ab66e34c9b34ef140adec
    role: target
  - path: reviews/structured/20261218T070301Z-hohe-mut-alpine-field-soil-lipids-and-ammonium/review.yaml
    sha256: 20c6ba85aa9f40a37eba457d59162360535cb7305c2a5e0ff4a06fcb4b1e32e3
    role: context
targets:
- target_id: ENVO:00005741
  label: alpine soil
  path: data/habitats/terrestrial/alpine_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
scope:
  description: Controlled rainfall erosion of intact alpine meadow soil blocks from
    two patch types and four depths at one Beiluhe field site.
  selection: Both frozen GOLD paths identify alpine soil. Jiang et al. collected intact
    soil blocks from bare and vegetated patches in an alpine meadow at 4,635 m in
    the Beiluhe basin.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005741
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/alpine_soil.yaml
  locator: Two alpine-soil GOLD paths and four previous graph studies
  summary: Both frozen GOLD paths identify alpine soil. Jiang et al. collected intact
    soil blocks from bare and vegetated patches in an alpine meadow at 4,635 m in
    the Beiluhe basin.
  snapshot_sha256: bb9c13961b09d7c970e8eec4697236186dac1d632e0ab66e34c9b34ef140adec
  accessed_at: '2026-12-18T15:09:18.276435Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2020.142338
  locator: Sections 2.2, 2.3, 2.7 and Fig. 1, pp. 2–5
  summary: Three field plots in one alpine meadow contained pre-existing bare and
    vegetated patches. The authors collected three intact blocks per patch, plot and
    depth at 5, 15, 30 and 50 cm. They exposed 100-g sub-blocks to one laboratory
    rain intensity of 10 mm per minute for 40 minutes. Field dye infiltration and
    modeled subsurface flow were separate analyses.
  snapshot_sha256: b50a84ccfbd6c434c9e7f0218af51139f7b9e409b446df30885147f194b5be19
  accessed_at: '2026-12-18T15:09:18.276435Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2020.142338
  locator: Section 2.7 and Fig. 6A–B, pp. 4–5 and 8, solid circles
  summary: The investigators collected sediment every five minutes and weighed its
    dry mass. Figure 6 shows cumulative grams. At 5, 35 and 40 minutes, the 0–10 cm
    blocks yielded approximately 23, 91 and 96 g from bare patches, versus 7, 38 and
    42 g from vegetated patches. Successive readings share the same blocks.
  snapshot_sha256: b50a84ccfbd6c434c9e7f0218af51139f7b9e409b446df30885147f194b5be19
  accessed_at: '2026-12-18T15:09:18.276435Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2020.142338
  locator: Section 3.3 and Fig. 6A–B, pp. 7–8, first closed and open circles
  summary: For the first five minutes the Results report 3.4 times as much surface-layer
    sediment from bare as from vegetated patches and a 3.1-fold ratio at 10–20 cm.
    The latter ratio disagrees with Figure 6, whose open circles show approximately
    21–22 versus 9 g. Patch cover was observed in the field and all blocks received
    the same imposed rainfall.
  snapshot_sha256: b50a84ccfbd6c434c9e7f0218af51139f7b9e409b446df30885147f194b5be19
  accessed_at: '2026-12-18T15:09:18.276435Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2020.142338
  locator: Sections 2.8 and 3.3, Fig. 6A–B, pp. 5, 7–8, deepest layer triangles
  summary: The authors report lower cumulative sediment yields from vegetated patches
    than from bare patches in the upper three layers. At 40–60 cm the 40-minute curves
    reach approximately 88 and 73 g in bare and vegetated soil, respectively. The
    reported comparison detected no patch difference at this depth. Methods describe
    a t test between patch types and give no P value for this time point.
  snapshot_sha256: b50a84ccfbd6c434c9e7f0218af51139f7b9e409b446df30885147f194b5be19
  accessed_at: '2026-12-18T15:09:18.276435Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/alpine_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/beiluhe-alpine-meadow-soil-rainfall-and-sediment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/beiluhe-alpine-meadow-soil-rainfall-and-sediment/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/beiluhe-alpine-meadow-soil-rainfall-and-sediment/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Simulated rainfall and sediment loss from alpine meadow soil blocks in the
    Beiluhe basin
  outcome: supported
  summary: Three field plots in one alpine meadow contained pre-existing bare and
    vegetated patches. The authors collected three intact blocks per patch, plot and
    depth at 5, 15, 30 and 50 cm. They exposed 100-g sub-blocks to one laboratory
    rain intensity of 10 mm per minute for 40 minutes. Field dye infiltration and
    modeled subsurface flow were separate analyses. The investigators collected sediment
    every five minutes and weighed its dry mass. Figure 6 shows cumulative grams.
    At 5, 35 and 40 minutes, the 0–10 cm blocks yielded approximately 23, 91 and 96
    g from bare patches, versus 7, 38 and 42 g from vegetated patches. Successive
    readings share the same blocks. For the first five minutes the Results report
    3.4 times as much surface-layer sediment from bare as from vegetated patches and
    a 3.1-fold ratio at 10–20 cm. The latter ratio disagrees with Figure 6, whose
    open circles show approximately 21–22 versus 9 g. Patch cover was observed in
    the field and all blocks received the same imposed rainfall. The authors report
    lower cumulative sediment yields from vegetated patches than from bare patches
    in the upper three layers. At 40–60 cm the 40-minute curves reach approximately
    88 and 73 g in bare and vegetated soil, respectively. The reported comparison
    detected no patch difference at this depth. Methods describe a t test between
    patch types and give no P value for this time point.
  target_ids:
  - ENVO:00005741
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: beiluhe-alpine-meadow-soil-rainfall-and-sediment
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Alpine soil lacks the measured rainfall erosion comparison on intact Beiluhe
    soil blocks
  description: Simulated rainfall detached sediment from alpine meadow soil blocks.
    Between 5 and 40 minutes, cumulative sediment mass rose from approximately 23
    to 96 g in surface soil from bare patches and from 7 to 42 g in surface soil from
    vegetated patches.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add laboratory rainfall and directly weighed sediment from bare and
    vegetated alpine meadow soil blocks.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify field site, original patch classification, soil-block mass, rainfall units
    and time intervals.
  - Read the upper and deep curves independently, retain the disagreement between
    the 10–20 cm values and the prose ratio, and bound the deep null.
  - Confirm reproduction of earlier graphs and all five native files.
  target_ids:
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
limitations:
- Patch cover and depth were pre-existing. The simulator applied one rain intensity.
  The design did not isolate effects of vegetation removal or rainfall intensity.
- The weights in Figure 6 are cumulative. Its sampled masses describe laboratory detachment
  from blocks. Field sediment export was unmeasured in this comparison.
- The 10–20 cm first-interval ratio in Results §3.3 disagrees with Figure 6. Figure
  6 supplies curves without group-specific error bars.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T070301Z-hohe-mut-alpine-field-soil-lipids-and-ammonium
  relationship: The Hohe Mut review concerns snowmelt and soil chemistry. The Beiluhe
    study concerns the physical detachment of sediment under simulated rain.
```
