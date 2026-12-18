# Effect of drag direction and plantar papillae on friction against loose quartz sand

- Review: 20261218T143929Z-quartz-sand-particle-size-and-ostrich-foot-friction
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T14:38:26.200118Z
- Finished UTC: 2026-12-18T14:39:29.019763Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On loose quartz sand, static friction against excised ostrich feet depended on pull direction and the presence of plantar papillae. In a separate fixed-grain experiment friction increased between the two sand-size treatments.

## Scope And Provenance

Loose 0.5–1 mm quartz sand and two sand-size treatments on fixed-grain boards in a laboratory drag assay.

Selection: The native sand record includes a GOLD soil path and independent BacDive and PREGO attestations. The experiment uses specified quartz material in the sand size range. It makes no assignment to an upstream specimen.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0643164375aac278bbf902c14963f4631812e318.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000017 | data/habitats/terrestrial/sand.yaml | generated | sand |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000017 | The native validation passed. |
| overlay | passed | True | ENVO:01000017 | The native validation passed. |
| strict | passed | True | ENVO:01000017 | The native validation passed. |

## Scientific And Domain Assessments

### Effect of drag direction and plantar papillae on friction against loose quartz sand

evidence: supported. Targets: ENVO:01000017.

Zhang et al. leveled and loosened a 200 mm bed of 0.5–1 mm quartz sand between tests. They measured the peak force before sliding and divided it by the 353.78 N normal load. Three excised left feet from female ostriches were dragged over loose sand in 36 directions at 10° intervals. Five pulls per foot and direction were technical repeats. With papillae intact, mean friction coefficients on loose sand were 0.30 at 0°, 0.41 at 90°, 0.61 at 180° and 0.33 at 270°. Each angle identifies the orientation of the foot relative to the pull. Two of the original feet were retested on the same type of loose sand after their plantar papillae were removed. At 180°, the pooled intact-foot mean was 0.61 and the mean after papilla removal was 0.54. Both sets reached their maximum at this angle. The orientation-by-foot-condition interaction had F = 6.62 (P &lt; 0.001). Figure 7 shows detectable differences at 10°–40°, 90° and 120°–350°. These repeated pulls used three intact feet and two retested feet. In a separate comparison the authors fixed single layers of grains to boards. The two sand-size treatments used 0.5–1 and 1–2 mm quartz and had surface roughness of 0.24 and 0.52 mm, respectively. In the fixed-board assay, the friction coefficient increased 12% from the finer to the coarser sand-size treatment when the feet were pulled along their axes.

## Findings

### F1: A quartz-sand experiment measures direction-dependent static friction

minor / open / confirmed; issue key: quartz-sand-particle-size-and-ostrich-foot-friction.

Zhang et al. leveled and loosened a 200 mm bed of 0.5–1 mm quartz sand between tests. They measured the peak force before sliding and divided it by the 353.78 N normal load. Three excised left feet from female ostriches were dragged over loose sand in 36 directions at 10° intervals. Five pulls per foot and direction were technical repeats. With papillae intact, mean friction coefficients on loose sand were 0.30 at 0°, 0.41 at 90°, 0.61 at 180° and 0.33 at 270°. Each angle identifies the orientation of the foot relative to the pull. Two of the original feet were retested on the same type of loose sand after their plantar papillae were removed. At 180°, the pooled intact-foot mean was 0.61 and the mean after papilla removal was 0.54. Both sets reached their maximum at this angle. The orientation-by-foot-condition interaction had F = 6.62 (P &lt; 0.001). Figure 7 shows detectable differences at 10°–40°, 90° and 120°–350°. These repeated pulls used three intact feet and two retested feet. In a separate comparison the authors fixed single layers of grains to boards. The two sand-size treatments used 0.5–1 and 1–2 mm quartz and had surface roughness of 0.24 and 0.52 mm, respectively. In the fixed-board assay, the friction coefficient increased 12% from the finer to the coarser sand-size treatment when the feet were pulled along their axes.

## Recommended Actions And Acceptance Checks

### ACT1

Append the controlled loose-sand friction measurements and the separate fixed-grain comparison.

- Match the size and depth of the loose bed and distinguish it from the fixed boards.
- Check drag direction, foot counts and the intact and trimmed peak coefficients.
- Check the orientation-by-condition statistic and distinguish technical repeats from independent feet.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sand.yaml; Native identity and source attestation | supports | The native sand record includes a GOLD soil path and independent BacDive and PREGO attestations. The experiment uses specified quartz material in the sand size range. It makes no assignment to an upstream specimen. |
| E2 | https://doi.org/10.1007/s10237-020-01409-1; Methods §§2.3–2.6 | supports | Zhang et al. leveled and loosened a 200 mm bed of 0.5–1 mm quartz sand between tests. They measured the peak force before sliding and divided it by the 353.78 N normal load. |
| E3 | https://doi.org/10.1007/s10237-020-01409-1; Methods §§2.1 and 2.6; Fig. 2 | supports | Three excised left feet from female ostriches were dragged over loose sand in 36 directions at 10° intervals. Five pulls per foot and direction were technical repeats. |
| E4 | https://doi.org/10.1007/s10237-020-01409-1; Results §3.4; Figs. 5 and 7 | supports | With papillae intact, mean friction coefficients on loose sand were 0.30 at 0°, 0.41 at 90°, 0.61 at 180° and 0.33 at 270°. Each angle identifies the orientation of the foot relative to the pull. |
| E5 | https://doi.org/10.1007/s10237-020-01409-1; Methods §2.7 and Fig. 6 | supports | Two of the original feet were retested on the same type of loose sand after their plantar papillae were removed. |
| E6 | https://doi.org/10.1007/s10237-020-01409-1; Results §§3.4–3.5 and Fig. 7 | supports | At 180°, the pooled intact-foot mean was 0.61 and the mean after papilla removal was 0.54. Both sets reached their maximum at this angle. |
| E7 | https://doi.org/10.1007/s10237-020-01409-1; Results §3.5 and Table 3 | supports | The orientation-by-foot-condition interaction had F = 6.62 (P &lt; 0.001). Figure 7 shows detectable differences at 10°–40°, 90° and 120°–350°. These repeated pulls used three intact feet and two retested feet. |
| E8 | https://doi.org/10.1007/s10237-020-01409-1; Methods §2.5 and Fig. 4 | supports | In a separate comparison the authors fixed single layers of grains to boards. The two sand-size treatments used 0.5–1 and 1–2 mm quartz and had surface roughness of 0.24 and 0.52 mm, respectively. |
| E9 | https://doi.org/10.1007/s10237-020-01409-1; Results §3.2 and Fig. 4 | supports | In the fixed-board assay, the friction coefficient increased 12% from the finer to the coarser sand-size treatment when the feet were pulled along their axes. |

## Limits And Additional Notes

- The independent biological material comprised three excised feet. Repeated pulls on the same feet matter when interpreting the reported ANOVA.
- The fixed-grain board test measured a different contact from the loose bed. Grain size and surface roughness changed together on the boards. The third, 2–4 mm board treatment falls outside the sand-size comparison used here.
- The measurements describe a controlled drag test at a specified load. Live running ostriches and field soils were outside its scope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T143929Z-quartz-sand-particle-size-and-ostrich-foot-friction
kind: record
repository: CultureBotAI/HabitatMech
title: Effect of drag direction and plantar papillae on friction against loose quartz
  sand
started_at: '2026-12-18T14:38:26.200118Z'
finished_at: '2026-12-18T14:39:29.019763Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the loose bed, fixed boards, foot counts, technical
    repeats, angular results and interaction against the published original.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On loose quartz sand, static friction against excised ostrich feet depended
  on pull direction and the presence of plantar papillae. In a separate fixed-grain
  experiment friction increased between the two sand-size treatments.
source:
  git_revision: 0643164375aac278bbf902c14963f4631812e318
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sand.yaml
    sha256: 47572c014ece21ed44b2d871108119bd4b96f60794bcb96ddca27664eaa173d3
    role: target
  - path: reviews/structured/20261216T162234Z-guanzhong-sand-lysimeters/review.yaml
    sha256: b026fa8c0b8b1330aae09aafe68207d9fbe5f3599bc7fa3a6471db80d2d6419b
    role: context
targets:
- target_id: ENVO:01000017
  label: sand
  path: data/habitats/terrestrial/sand.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
scope:
  description: Loose 0.5–1 mm quartz sand and two sand-size treatments on fixed-grain
    boards in a laboratory drag assay.
  selection: The native sand record includes a GOLD soil path and independent BacDive
    and PREGO attestations. The experiment uses specified quartz material in the sand
    size range. It makes no assignment to an upstream specimen.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000017
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sand.yaml
  locator: Native identity and source attestation
  summary: The native sand record includes a GOLD soil path and independent BacDive
    and PREGO attestations. The experiment uses specified quartz material in the sand
    size range. It makes no assignment to an upstream specimen.
  snapshot_sha256: 47572c014ece21ed44b2d871108119bd4b96f60794bcb96ddca27664eaa173d3
  accessed_at: '2026-12-18T14:39:29.019763Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10237-020-01409-1
  locator: Methods §§2.3–2.6
  summary: Zhang et al. leveled and loosened a 200 mm bed of 0.5–1 mm quartz sand
    between tests. They measured the peak force before sliding and divided it by the
    353.78 N normal load.
  snapshot_sha256: 275aafd9d86f649f34d999e164cdc1af46e67ed574f4b43acc3163cd3096df20
  accessed_at: '2026-12-18T14:39:29.019763Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10237-020-01409-1
  locator: Methods §§2.1 and 2.6; Fig. 2
  summary: Three excised left feet from female ostriches were dragged over loose sand
    in 36 directions at 10° intervals. Five pulls per foot and direction were technical
    repeats.
  snapshot_sha256: 275aafd9d86f649f34d999e164cdc1af46e67ed574f4b43acc3163cd3096df20
  accessed_at: '2026-12-18T14:39:29.019763Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10237-020-01409-1
  locator: Results §3.4; Figs. 5 and 7
  summary: With papillae intact, mean friction coefficients on loose sand were 0.30
    at 0°, 0.41 at 90°, 0.61 at 180° and 0.33 at 270°. Each angle identifies the orientation
    of the foot relative to the pull.
  snapshot_sha256: 275aafd9d86f649f34d999e164cdc1af46e67ed574f4b43acc3163cd3096df20
  accessed_at: '2026-12-18T14:39:29.019763Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10237-020-01409-1
  locator: Methods §2.7 and Fig. 6
  summary: Two of the original feet were retested on the same type of loose sand after
    their plantar papillae were removed.
  snapshot_sha256: 275aafd9d86f649f34d999e164cdc1af46e67ed574f4b43acc3163cd3096df20
  accessed_at: '2026-12-18T14:39:29.019763Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s10237-020-01409-1
  locator: Results §§3.4–3.5 and Fig. 7
  summary: At 180°, the pooled intact-foot mean was 0.61 and the mean after papilla
    removal was 0.54. Both sets reached their maximum at this angle.
  snapshot_sha256: 275aafd9d86f649f34d999e164cdc1af46e67ed574f4b43acc3163cd3096df20
  accessed_at: '2026-12-18T14:39:29.019763Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1007/s10237-020-01409-1
  locator: Results §3.5 and Table 3
  summary: The orientation-by-foot-condition interaction had F = 6.62 (P < 0.001).
    Figure 7 shows detectable differences at 10°–40°, 90° and 120°–350°. These repeated
    pulls used three intact feet and two retested feet.
  snapshot_sha256: 275aafd9d86f649f34d999e164cdc1af46e67ed574f4b43acc3163cd3096df20
  accessed_at: '2026-12-18T14:39:29.019763Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1007/s10237-020-01409-1
  locator: Methods §2.5 and Fig. 4
  summary: In a separate comparison the authors fixed single layers of grains to boards.
    The two sand-size treatments used 0.5–1 and 1–2 mm quartz and had surface roughness
    of 0.24 and 0.52 mm, respectively.
  snapshot_sha256: 275aafd9d86f649f34d999e164cdc1af46e67ed574f4b43acc3163cd3096df20
  accessed_at: '2026-12-18T14:39:29.019763Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.1007/s10237-020-01409-1
  locator: Results §3.2 and Fig. 4
  summary: In the fixed-board assay, the friction coefficient increased 12% from the
    finer to the coarser sand-size treatment when the feet were pulled along their
    axes.
  snapshot_sha256: 275aafd9d86f649f34d999e164cdc1af46e67ed574f4b43acc3163cd3096df20
  accessed_at: '2026-12-18T14:39:29.019763Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sand.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/quartz-sand-particle-size-and-ostrich-foot-friction/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/quartz-sand-particle-size-and-ostrich-foot-friction/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/quartz-sand-particle-size-and-ostrich-foot-friction/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effect of drag direction and plantar papillae on friction against loose quartz
    sand
  outcome: supported
  summary: Zhang et al. leveled and loosened a 200 mm bed of 0.5–1 mm quartz sand
    between tests. They measured the peak force before sliding and divided it by the
    353.78 N normal load. Three excised left feet from female ostriches were dragged
    over loose sand in 36 directions at 10° intervals. Five pulls per foot and direction
    were technical repeats. With papillae intact, mean friction coefficients on loose
    sand were 0.30 at 0°, 0.41 at 90°, 0.61 at 180° and 0.33 at 270°. Each angle identifies
    the orientation of the foot relative to the pull. Two of the original feet were
    retested on the same type of loose sand after their plantar papillae were removed.
    At 180°, the pooled intact-foot mean was 0.61 and the mean after papilla removal
    was 0.54. Both sets reached their maximum at this angle. The orientation-by-foot-condition
    interaction had F = 6.62 (P < 0.001). Figure 7 shows detectable differences at
    10°–40°, 90° and 120°–350°. These repeated pulls used three intact feet and two
    retested feet. In a separate comparison the authors fixed single layers of grains
    to boards. The two sand-size treatments used 0.5–1 and 1–2 mm quartz and had surface
    roughness of 0.24 and 0.52 mm, respectively. In the fixed-board assay, the friction
    coefficient increased 12% from the finer to the coarser sand-size treatment when
    the feet were pulled along their axes.
  target_ids:
  - ENVO:01000017
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
findings:
- finding_id: F1
  issue_key: quartz-sand-particle-size-and-ostrich-foot-friction
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A quartz-sand experiment measures direction-dependent static friction
  description: Zhang et al. leveled and loosened a 200 mm bed of 0.5–1 mm quartz sand
    between tests. They measured the peak force before sliding and divided it by the
    353.78 N normal load. Three excised left feet from female ostriches were dragged
    over loose sand in 36 directions at 10° intervals. Five pulls per foot and direction
    were technical repeats. With papillae intact, mean friction coefficients on loose
    sand were 0.30 at 0°, 0.41 at 90°, 0.61 at 180° and 0.33 at 270°. Each angle identifies
    the orientation of the foot relative to the pull. Two of the original feet were
    retested on the same type of loose sand after their plantar papillae were removed.
    At 180°, the pooled intact-foot mean was 0.61 and the mean after papilla removal
    was 0.54. Both sets reached their maximum at this angle. The orientation-by-foot-condition
    interaction had F = 6.62 (P < 0.001). Figure 7 shows detectable differences at
    10°–40°, 90° and 120°–350°. These repeated pulls used three intact feet and two
    retested feet. In a separate comparison the authors fixed single layers of grains
    to boards. The two sand-size treatments used 0.5–1 and 1–2 mm quartz and had surface
    roughness of 0.24 and 0.52 mm, respectively. In the fixed-board assay, the friction
    coefficient increased 12% from the finer to the coarser sand-size treatment when
    the feet were pulled along their axes.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  target_ids:
  - ENVO:01000017
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the controlled loose-sand friction measurements and the separate
    fixed-grain comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the size and depth of the loose bed and distinguish it from the fixed boards.
  - Check drag direction, foot counts and the intact and trimmed peak coefficients.
  - Check the orientation-by-condition statistic and distinguish technical repeats
    from independent feet.
  target_ids:
  - ENVO:01000017
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
limitations:
- The independent biological material comprised three excised feet. Repeated pulls
  on the same feet matter when interpreting the reported ANOVA.
- The fixed-grain board test measured a different contact from the loose bed. Grain
  size and surface roughness changed together on the boards. The third, 2–4 mm board
  treatment falls outside the sand-size comparison used here.
- The measurements describe a controlled drag test at a specified load. Live running
  ostriches and field soils were outside its scope.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T162234Z-guanzhong-sand-lysimeters
  relationship: follows_up
```
