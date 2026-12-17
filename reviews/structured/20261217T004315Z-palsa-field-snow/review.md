# Snow removal and formation of a frozen peat core at Skallovarri

- Review: 20261217T004315Z-palsa-field-snow
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:41:55.658134Z
- Finished UTC: 2026-12-17T00:43:15.687351Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Repeated snow clearing deepened winter freezing compared with nearby undisturbed peat. Frozen peat survived consecutive summers within the cleared square and became the core of a young palsa.

## Scope And Provenance

Formation of persistent frozen peat in one experimental palsa at Skallovarri in 1976–79.

Selection: The habitat example is the new peat core that remained frozen through successive summers. The square began as unfrozen bog peat. This source is independent of the original GOLD membership.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5a866d3ac052a92457f8bfe3d3d0c82e7e321160.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.78b905bd97 | data/habitats/terrestrial/peat_permafrost.yaml | generated | palsa peat permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.78b905bd97 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.78b905bd97 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.78b905bd97 | The native validation passed. |

## Scientific And Domain Assessments

### Snow removal, winter frost penetration and persistence of frozen peat

evidence: supported. Targets: habitatmech:GOLD.78b905bd97.

At Skallovarri in northern Finland, one 5 × 5 m square was marked on flat unfrozen bog peat in October 1976. Snow was cleared 13, 8 and 4 times in three successive winters. Two frost gauges tracked the square and two nearby positions retained natural snow as a frozen peat core formed. In the first winter, frost penetrated about 78 cm at Point 2 inside the cleared square, about 48 cm at control Point 3 and less than 40 cm at control Point 4. In the second winter the maximum depths were 104 cm in the square, 64 cm at Point 3 and 45 cm at Point 4. Both control positions thawed completely by mid-August 1977. When surface freezing resumed in early October, about 35 cm of frozen peat still remained at the centre of the cleared plot. About 50 cm remained there at the end of the 1978 thaw season. Figure 3 tracks the continuing frozen layer into the third summer.

## Findings

### F1: A local field experiment measured the formation of a frozen peat core

minor / open / confirmed; issue key: palsa-field-snow.

At Skallovarri in northern Finland, one 5 × 5 m square was marked on flat unfrozen bog peat in October 1976. Snow was cleared 13, 8 and 4 times in three successive winters. Two frost gauges tracked the square and two nearby positions retained natural snow as a frozen peat core formed. In the first winter, frost penetrated about 78 cm at Point 2 inside the cleared square, about 48 cm at control Point 3 and less than 40 cm at control Point 4. In the second winter the maximum depths were 104 cm in the square, 64 cm at Point 3 and 45 cm at Point 4. Both control positions thawed completely by mid-August 1977. When surface freezing resumed in early October, about 35 cm of frozen peat still remained at the centre of the cleared plot. About 50 cm remained there at the end of the 1978 thaw season. Figure 3 tracks the continuing frozen layer into the third summer.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Skallovarri snow-removal comparison and keep the maximum winter frost depth distinct from the frozen thickness remaining after summer.

- Preserve both prior graphs and history bytes.
- Check the two winter frost depths and two summer residual thicknesses against the gauge design and field results.
- Validate one-owner regeneration, closed graph and evidence references.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/peat_permafrost.yaml; Native identity and source attestation | supports | The habitat example is the new peat core that remained frozen through successive summers. The square began as unfrozen bog peat. This source is independent of the original GOLD membership. |
| E2 | https://pubs.aina.ucalgary.ca/cpc/CPC4-36.pdf; Seppälä (1982), pp. 37–39, field design and Figure 3 | supports | At Skallovarri in northern Finland, one 5 × 5 m square was marked on flat unfrozen bog peat in October 1976. Snow was cleared 13, 8 and 4 times in three successive winters. Two frost gauges tracked the square and two nearby positions retained natural snow as a frozen peat core formed. |
| E3 | https://pubs.aina.ucalgary.ca/cpc/CPC4-36.pdf; Page 38, winter frost in the square and at control Points 3 and 4 | supports | In the first winter, frost penetrated about 78 cm at Point 2 inside the cleared square, about 48 cm at control Point 3 and less than 40 cm at control Point 4. In the second winter the maximum depths were 104 cm in the square, 64 cm at Point 3 and 45 cm at Point 4. |
| E4 | https://pubs.aina.ucalgary.ca/cpc/CPC4-36.pdf; Pages 38–39 and Figure 3, summer frost boundaries | supports | Both control positions thawed completely by mid-August 1977. When surface freezing resumed in early October, about 35 cm of frozen peat still remained at the centre of the cleared plot. About 50 cm remained there at the end of the 1978 thaw season. Figure 3 tracks the continuing frozen layer into the third summer. |

## Limits And Additional Notes

- The researchers established one treated square. Two gauges within it and two nearby positions with natural snow were spatial observations. A fifth gauge lay in a distinct thermokarst hollow. No independent treatment plots or randomized allocation were reported.
- The square began as unfrozen peat. Maximum winter frost depth, active-layer depth and the thickness that stayed frozen through summer are different quantities. Consecutive winters and summers followed the same plot.
- The natural palsas on this mire were already 1–3 m high. Figure 4 reports regional air temperatures at Kevo. The experimental mound elevation and conceptual contact with mineral till shown for mature palsas cannot establish heat flux, ice segregation or a mineral core in the treated square.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T004315Z-palsa-field-snow
kind: record
repository: CultureBotAI/HabitatMech
title: Snow removal and formation of a frozen peat core at Skallovarri
started_at: '2026-12-17T00:41:55.658134Z'
finished_at: '2026-12-17T00:43:15.687351Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the controlled plot, frost-gauge positions, winter depths
    and summer residual thickness against the field report and Figure 3.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Repeated snow clearing deepened winter freezing compared with nearby undisturbed
  peat. Frozen peat survived consecutive summers within the cleared square and became
  the core of a young palsa.
source:
  git_revision: 5a866d3ac052a92457f8bfe3d3d0c82e7e321160
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/peat_permafrost.yaml
    sha256: 3f1e07560dd6d4661b1ce7e46e445125ce40ebf7470646ff0904a0bf1f4c5bb9
    role: target
  - path: reviews/structured/20261216T074642Z-vaisjeaggi-deep-palsa-peat-conductivity/review.yaml
    sha256: c8b5ea0dab16fd0dc810026782370ad637bbff07c26e5bc8d4b97324d7330f68
    role: context
targets:
- target_id: habitatmech:GOLD.78b905bd97
  label: palsa peat permafrost
  path: data/habitats/terrestrial/peat_permafrost.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative study graph
scope:
  description: Formation of persistent frozen peat in one experimental palsa at Skallovarri
    in 1976–79.
  selection: The habitat example is the new peat core that remained frozen through
    successive summers. The square began as unfrozen bog peat. This source is independent
    of the original GOLD membership.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.78b905bd97
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/peat_permafrost.yaml
  locator: Native identity and source attestation
  summary: The habitat example is the new peat core that remained frozen through successive
    summers. The square began as unfrozen bog peat. This source is independent of
    the original GOLD membership.
  snapshot_sha256: 3f1e07560dd6d4661b1ce7e46e445125ce40ebf7470646ff0904a0bf1f4c5bb9
  accessed_at: '2026-12-17T00:43:15.687351Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://pubs.aina.ucalgary.ca/cpc/CPC4-36.pdf
  locator: Seppälä (1982), pp. 37–39, field design and Figure 3
  summary: At Skallovarri in northern Finland, one 5 × 5 m square was marked on flat
    unfrozen bog peat in October 1976. Snow was cleared 13, 8 and 4 times in three
    successive winters. Two frost gauges tracked the square and two nearby positions
    retained natural snow as a frozen peat core formed.
  snapshot_sha256: 69720c6a0c064997fa5e5e78815108ec148a4cc11352e22b73258a65bc529fae
  accessed_at: '2026-12-17T00:43:15.687351Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://pubs.aina.ucalgary.ca/cpc/CPC4-36.pdf
  locator: Page 38, winter frost in the square and at control Points 3 and 4
  summary: In the first winter, frost penetrated about 78 cm at Point 2 inside the
    cleared square, about 48 cm at control Point 3 and less than 40 cm at control
    Point 4. In the second winter the maximum depths were 104 cm in the square, 64
    cm at Point 3 and 45 cm at Point 4.
  snapshot_sha256: 69720c6a0c064997fa5e5e78815108ec148a4cc11352e22b73258a65bc529fae
  accessed_at: '2026-12-17T00:43:15.687351Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://pubs.aina.ucalgary.ca/cpc/CPC4-36.pdf
  locator: Pages 38–39 and Figure 3, summer frost boundaries
  summary: Both control positions thawed completely by mid-August 1977. When surface
    freezing resumed in early October, about 35 cm of frozen peat still remained at
    the centre of the cleared plot. About 50 cm remained there at the end of the 1978
    thaw season. Figure 3 tracks the continuing frozen layer into the third summer.
  snapshot_sha256: 69720c6a0c064997fa5e5e78815108ec148a4cc11352e22b73258a65bc529fae
  accessed_at: '2026-12-17T00:43:15.687351Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/peat_permafrost.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/palsa-field-snow/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/palsa-field-snow/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/palsa-field-snow/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Snow removal, winter frost penetration and persistence of frozen peat
  outcome: supported
  summary: At Skallovarri in northern Finland, one 5 × 5 m square was marked on flat
    unfrozen bog peat in October 1976. Snow was cleared 13, 8 and 4 times in three
    successive winters. Two frost gauges tracked the square and two nearby positions
    retained natural snow as a frozen peat core formed. In the first winter, frost
    penetrated about 78 cm at Point 2 inside the cleared square, about 48 cm at control
    Point 3 and less than 40 cm at control Point 4. In the second winter the maximum
    depths were 104 cm in the square, 64 cm at Point 3 and 45 cm at Point 4. Both
    control positions thawed completely by mid-August 1977. When surface freezing
    resumed in early October, about 35 cm of frozen peat still remained at the centre
    of the cleared plot. About 50 cm remained there at the end of the 1978 thaw season.
    Figure 3 tracks the continuing frozen layer into the third summer.
  target_ids:
  - habitatmech:GOLD.78b905bd97
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: palsa-field-snow
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A local field experiment measured the formation of a frozen peat core
  description: At Skallovarri in northern Finland, one 5 × 5 m square was marked on
    flat unfrozen bog peat in October 1976. Snow was cleared 13, 8 and 4 times in
    three successive winters. Two frost gauges tracked the square and two nearby positions
    retained natural snow as a frozen peat core formed. In the first winter, frost
    penetrated about 78 cm at Point 2 inside the cleared square, about 48 cm at control
    Point 3 and less than 40 cm at control Point 4. In the second winter the maximum
    depths were 104 cm in the square, 64 cm at Point 3 and 45 cm at Point 4. Both
    control positions thawed completely by mid-August 1977. When surface freezing
    resumed in early October, about 35 cm of frozen peat still remained at the centre
    of the cleared plot. About 50 cm remained there at the end of the 1978 thaw season.
    Figure 3 tracks the continuing frozen layer into the third summer.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.78b905bd97
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Skallovarri snow-removal comparison and keep the maximum winter
    frost depth distinct from the frozen thickness remaining after summer.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both prior graphs and history bytes.
  - Check the two winter frost depths and two summer residual thicknesses against
    the gauge design and field results.
  - Validate one-owner regeneration, closed graph and evidence references.
  target_ids:
  - habitatmech:GOLD.78b905bd97
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative study graph
limitations:
- The researchers established one treated square. Two gauges within it and two nearby
  positions with natural snow were spatial observations. A fifth gauge lay in a distinct
  thermokarst hollow. No independent treatment plots or randomized allocation were
  reported.
- The square began as unfrozen peat. Maximum winter frost depth, active-layer depth
  and the thickness that stayed frozen through summer are different quantities. Consecutive
  winters and summers followed the same plot.
- The natural palsas on this mire were already 1–3 m high. Figure 4 reports regional
  air temperatures at Kevo. The experimental mound elevation and conceptual contact
  with mineral till shown for mature palsas cannot establish heat flux, ice segregation
  or a mineral core in the treated square.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T074642Z-vaisjeaggi-deep-palsa-peat-conductivity
  relationship: The preceding study measured thermal conductivity of already frozen
    Vaisjeäggi peat in the laboratory. Its graph and the earlier pond-water incubation
    both remain. Skallovarri supplied an independent field experiment.
```
