# Field tailings oxygen, freezing and pore-water chemistry under soil covers at Waite Amulet

- Review: 20261218T172545Z-waite-amulet-mine-tailings-cover-and-oxygen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T17:21:01.551625Z
- Finished UTC: 2026-12-18T17:25:45.186375Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The soil-covered plots had lower near-surface oxygen and no detected winter freezing in the underlying tailings. Tailings recovered from field lysimeters beneath these covers also had lower pore-water iron and sulfate concentrations than tailings from the uncovered lysimeter. Groundwater entered the lysimeters during the experiment.

## Scope And Provenance

In situ pore-gas and winter measurements and recovered tailings pore-water chemistry in a three-year field cover experiment.

Selection: Yanful and colleagues studied four test plots at the decommissioned Waite Amulet sulfide tailings impoundment near Rouyn-Noranda, Québec, from September 1990 to September 1993.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 781f676c0ea57513703ca858c12b5c9d8bfdb213.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000003 | data/habitats/terrestrial/mine_tailing.yaml | generated | mine tailing |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000003 | The native validation passed. |
| overlay | passed | True | ENVO:00000003 | The native validation passed. |
| strict | passed | True | ENVO:00000003 | The native validation passed. |

## Scientific And Domain Assessments

### Field tailings oxygen, freezing and pore-water chemistry under soil covers at Waite Amulet

evidence: supported. Targets: ENVO:00000003.

At one Québec impoundment, the investigators installed two clay-and-sand soil covers, one sand-and-membrane cover and one uncovered control on partially oxidized mine tailings. Each plot measured 20 × 20 m. The clay covers differed in initial compaction and water content. Each field lysimeter contained fresh tailings from the saturated part of this impoundment. The observations span September 1990 to September 1993. In July 1992 the uncovered tailings surface had 20.9% oxygen. The authors summarized the covered tailings surface as about 2.0%. In Figure 2, the deepest gas observations for the two covered plots lie about 1.05 m below the cover surface in the lower sand, above the 1.2 m tailings boundary. The uncovered profile has a reading at its tailings surface. The field oxygen-flux reduction of over 99.9% came from a transport model using the profiles. Water-content and temperature observations indicated that the upper 25 cm of exposed tailings reached subzero temperatures in winter and froze, while the tailings below the soil covers showed no freezing. The clay layer of the covers themselves did freeze. The paper gives no plot-specific minimum temperature, count of freeze events or statistical test for this contrast. After three years, pore water in the tailings recovered from the uncovered field lysimeter contained 5,000–20,000 mg/L total iron. The corresponding range for tailings from the two soil-covered lysimeters was 1,000–1,500 mg/L. Groundwater overtopped the lysimeters in spring 1992 and mixed with their pore water. The reported ranges have no sample counts or uncertainty estimates. Water recovered from this system did not isolate field acid production. After three years, the uncovered field lysimeter tailings had about 16,000–63,000 mg/L sulfate in their pore water, compared with 5,000–5,700 mg/L in the two soil-covered lysimeters. The authors estimated that only about one sixth of the covered tailings pore volume had flushed after groundwater entered. The separate post-test chemistry in Table 2 and the estimated 95.4% reduction in acid generation concern laboratory columns.

## Findings

### F1: Mine tailing lacks a measured field soil-cover comparison for near-surface oxygen and freezing

minor / open / confirmed; issue key: waite-amulet-mine-tailings-cover-and-oxygen.

The soil-covered plots had lower near-surface oxygen and no detected winter freezing in the underlying tailings. Tailings recovered from field lysimeters beneath these covers also had lower pore-water iron and sulfate concentrations than tailings from the uncovered lysimeter. Groundwater entered the lysimeters during the experiment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the study-specific field cover measurements, including their observation depths and the groundwater mixing qualification.

- Identify the single exposed and two differently compacted soil-cover plots, with the membrane plot separate.
- Check the concentration summary against the actual Figure 2 sampling depths and the winter observations.
- Bind both three-year field lysimeter chemistry ranges and distinguish groundwater mixing and laboratory post-test results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mine_tailing.yaml; Native mine tailing record, GOLD terrestrial Soil &gt; Tailings source, two previously documented studies | supports | Yanful and colleagues studied four test plots at the decommissioned Waite Amulet sulfide tailings impoundment near Rouyn-Noranda, Québec, from September 1990 to September 1993. |
| E2 | https://doi.org/10.21000/JASMR94020138; Field Test Plots and Figure 1, pp. 139–140, plot material, lysimeter fill and monitoring dates | supports | At one Québec impoundment, the investigators installed two clay-and-sand soil covers, one sand-and-membrane cover and one uncovered control on partially oxidized mine tailings. Each plot measured 20 × 20 m. The clay covers differed in initial compaction and water content. Each field lysimeter contained fresh tailings from the saturated part of this impoundment. The observations span September 1990 to September 1993. |
| E3 | https://doi.org/10.21000/JASMR94020138; Oxygen Diffusion, Field Results, p. 143, Figure 2 depth axes and field model paragraph | supports | In July 1992 the uncovered tailings surface had 20.9% oxygen. The authors summarized the covered tailings surface as about 2.0%. In Figure 2, the deepest gas observations for the two covered plots lie about 1.05 m below the cover surface in the lower sand, above the 1.2 m tailings boundary. The uncovered profile has a reading at its tailings surface. The field oxygen-flux reduction of over 99.9% came from a transport model using the profiles. |
| E4 | https://doi.org/10.21000/JASMR94020138; Freeze-Thaw, p. 143, winter tailings and cover temperatures and water-content observations | supports | Water-content and temperature observations indicated that the upper 25 cm of exposed tailings reached subzero temperatures in winter and froze, while the tailings below the soil covers showed no freezing. The clay layer of the covers themselves did freeze. The paper gives no plot-specific minimum temperature, count of freeze events or statistical test for this contrast. |
| E5 | https://doi.org/10.21000/JASMR94020138; Field Results pp. 145–146, tailings recovered from field lysimeters after three years, total Fe and spring mixing | supports | After three years, pore water in the tailings recovered from the uncovered field lysimeter contained 5,000–20,000 mg/L total iron. The corresponding range for tailings from the two soil-covered lysimeters was 1,000–1,500 mg/L. Groundwater overtopped the lysimeters in spring 1992 and mixed with their pore water. The reported ranges have no sample counts or uncertainty estimates. Water recovered from this system did not isolate field acid production. |
| E6 | https://doi.org/10.21000/JASMR94020138; Field Results p. 146, sulfate in recovered tailings and flushing estimate, compared with laboratory Table 2 on p. 145 | supports | After three years, the uncovered field lysimeter tailings had about 16,000–63,000 mg/L sulfate in their pore water, compared with 5,000–5,700 mg/L in the two soil-covered lysimeters. The authors estimated that only about one sixth of the covered tailings pore volume had flushed after groundwater entered. The separate post-test chemistry in Table 2 and the estimated 95.4% reduction in acid generation concern laboratory columns. |

## Limits And Additional Notes

- One impoundment supplied all four plots. The two soil covers differed in compaction and initial moisture. No randomization or treatment-level significance tests are reported.
- The deepest measured gas points under the soil covers are in the basal sand. The authors give a covered tailings surface concentration in the Results. A modeled diffusive flux and the separately measured membrane profile have different denominators.
- Groundwater entered the lysimeters in spring 1992. The three-year pore-water concentrations integrate this mixing. The paper gives ranges without numbers of field water samples in each range. Laboratory columns used a different configuration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T172545Z-waite-amulet-mine-tailings-cover-and-oxygen
kind: record
repository: CultureBotAI/HabitatMech
title: Field tailings oxygen, freezing and pore-water chemistry under soil covers
  at Waite Amulet
started_at: '2026-12-18T17:21:01.551625Z'
finished_at: '2026-12-18T17:25:45.186375Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the society original and published figure, checked field
    sampling intervals and materials, and compared the numerical endpoints with a
    second reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The soil-covered plots had lower near-surface oxygen and no detected winter
  freezing in the underlying tailings. Tailings recovered from field lysimeters beneath
  these covers also had lower pore-water iron and sulfate concentrations than tailings
  from the uncovered lysimeter. Groundwater entered the lysimeters during the experiment.
source:
  git_revision: 781f676c0ea57513703ca858c12b5c9d8bfdb213
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mine_tailing.yaml
    sha256: b586d9369f6b6a95329179636f69f06a9a718f6c5af0c74735631f8b57892ae9
    role: target
  - path: reviews/structured/20261216T062450Z-iron-king-tailings-chemistry/review.yaml
    sha256: d282cfd4b967bb72e4c5221f02ccdc9f2bd60f8dc1d406f6e083cb0fb7a81c04
    role: context
targets:
- target_id: ENVO:00000003
  label: mine tailing
  path: data/habitats/terrestrial/mine_tailing.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_tailing.yaml
    role: Authoritative study graph
scope:
  description: In situ pore-gas and winter measurements and recovered tailings pore-water
    chemistry in a three-year field cover experiment.
  selection: Yanful and colleagues studied four test plots at the decommissioned Waite
    Amulet sulfide tailings impoundment near Rouyn-Noranda, Québec, from September
    1990 to September 1993.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000003
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mine_tailing.yaml
  locator: Native mine tailing record, GOLD terrestrial Soil > Tailings source, two
    previously documented studies
  summary: Yanful and colleagues studied four test plots at the decommissioned Waite
    Amulet sulfide tailings impoundment near Rouyn-Noranda, Québec, from September
    1990 to September 1993.
  snapshot_sha256: b586d9369f6b6a95329179636f69f06a9a718f6c5af0c74735631f8b57892ae9
  accessed_at: '2026-12-18T17:25:45.186375Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.21000/JASMR94020138
  locator: Field Test Plots and Figure 1, pp. 139–140, plot material, lysimeter fill
    and monitoring dates
  summary: At one Québec impoundment, the investigators installed two clay-and-sand
    soil covers, one sand-and-membrane cover and one uncovered control on partially
    oxidized mine tailings. Each plot measured 20 × 20 m. The clay covers differed
    in initial compaction and water content. Each field lysimeter contained fresh
    tailings from the saturated part of this impoundment. The observations span September
    1990 to September 1993.
  snapshot_sha256: 0c28d213f1a765411c75dcab500d7a48fc33462e021c16f7a6db610afac82359
  accessed_at: '2026-12-18T17:25:45.186375Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.21000/JASMR94020138
  locator: Oxygen Diffusion, Field Results, p. 143, Figure 2 depth axes and field
    model paragraph
  summary: In July 1992 the uncovered tailings surface had 20.9% oxygen. The authors
    summarized the covered tailings surface as about 2.0%. In Figure 2, the deepest
    gas observations for the two covered plots lie about 1.05 m below the cover surface
    in the lower sand, above the 1.2 m tailings boundary. The uncovered profile has
    a reading at its tailings surface. The field oxygen-flux reduction of over 99.9%
    came from a transport model using the profiles.
  snapshot_sha256: 0c28d213f1a765411c75dcab500d7a48fc33462e021c16f7a6db610afac82359
  accessed_at: '2026-12-18T17:25:45.186375Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.21000/JASMR94020138
  locator: Freeze-Thaw, p. 143, winter tailings and cover temperatures and water-content
    observations
  summary: Water-content and temperature observations indicated that the upper 25
    cm of exposed tailings reached subzero temperatures in winter and froze, while
    the tailings below the soil covers showed no freezing. The clay layer of the covers
    themselves did freeze. The paper gives no plot-specific minimum temperature, count
    of freeze events or statistical test for this contrast.
  snapshot_sha256: 0c28d213f1a765411c75dcab500d7a48fc33462e021c16f7a6db610afac82359
  accessed_at: '2026-12-18T17:25:45.186375Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.21000/JASMR94020138
  locator: Field Results pp. 145–146, tailings recovered from field lysimeters after
    three years, total Fe and spring mixing
  summary: After three years, pore water in the tailings recovered from the uncovered
    field lysimeter contained 5,000–20,000 mg/L total iron. The corresponding range
    for tailings from the two soil-covered lysimeters was 1,000–1,500 mg/L. Groundwater
    overtopped the lysimeters in spring 1992 and mixed with their pore water. The
    reported ranges have no sample counts or uncertainty estimates. Water recovered
    from this system did not isolate field acid production.
  snapshot_sha256: 0c28d213f1a765411c75dcab500d7a48fc33462e021c16f7a6db610afac82359
  accessed_at: '2026-12-18T17:25:45.186375Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.21000/JASMR94020138
  locator: Field Results p. 146, sulfate in recovered tailings and flushing estimate,
    compared with laboratory Table 2 on p. 145
  summary: After three years, the uncovered field lysimeter tailings had about 16,000–63,000
    mg/L sulfate in their pore water, compared with 5,000–5,700 mg/L in the two soil-covered
    lysimeters. The authors estimated that only about one sixth of the covered tailings
    pore volume had flushed after groundwater entered. The separate post-test chemistry
    in Table 2 and the estimated 95.4% reduction in acid generation concern laboratory
    columns.
  snapshot_sha256: 0c28d213f1a765411c75dcab500d7a48fc33462e021c16f7a6db610afac82359
  accessed_at: '2026-12-18T17:25:45.186375Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mine_tailing.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000003
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/waite-amulet-mine-tailings-cover-and-oxygen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000003
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/waite-amulet-mine-tailings-cover-and-oxygen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/waite-amulet-mine-tailings-cover-and-oxygen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000003
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field tailings oxygen, freezing and pore-water chemistry under soil covers
    at Waite Amulet
  outcome: supported
  summary: At one Québec impoundment, the investigators installed two clay-and-sand
    soil covers, one sand-and-membrane cover and one uncovered control on partially
    oxidized mine tailings. Each plot measured 20 × 20 m. The clay covers differed
    in initial compaction and water content. Each field lysimeter contained fresh
    tailings from the saturated part of this impoundment. The observations span September
    1990 to September 1993. In July 1992 the uncovered tailings surface had 20.9%
    oxygen. The authors summarized the covered tailings surface as about 2.0%. In
    Figure 2, the deepest gas observations for the two covered plots lie about 1.05
    m below the cover surface in the lower sand, above the 1.2 m tailings boundary.
    The uncovered profile has a reading at its tailings surface. The field oxygen-flux
    reduction of over 99.9% came from a transport model using the profiles. Water-content
    and temperature observations indicated that the upper 25 cm of exposed tailings
    reached subzero temperatures in winter and froze, while the tailings below the
    soil covers showed no freezing. The clay layer of the covers themselves did freeze.
    The paper gives no plot-specific minimum temperature, count of freeze events or
    statistical test for this contrast. After three years, pore water in the tailings
    recovered from the uncovered field lysimeter contained 5,000–20,000 mg/L total
    iron. The corresponding range for tailings from the two soil-covered lysimeters
    was 1,000–1,500 mg/L. Groundwater overtopped the lysimeters in spring 1992 and
    mixed with their pore water. The reported ranges have no sample counts or uncertainty
    estimates. Water recovered from this system did not isolate field acid production.
    After three years, the uncovered field lysimeter tailings had about 16,000–63,000
    mg/L sulfate in their pore water, compared with 5,000–5,700 mg/L in the two soil-covered
    lysimeters. The authors estimated that only about one sixth of the covered tailings
    pore volume had flushed after groundwater entered. The separate post-test chemistry
    in Table 2 and the estimated 95.4% reduction in acid generation concern laboratory
    columns.
  target_ids:
  - ENVO:00000003
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: waite-amulet-mine-tailings-cover-and-oxygen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Mine tailing lacks a measured field soil-cover comparison for near-surface
    oxygen and freezing
  description: The soil-covered plots had lower near-surface oxygen and no detected
    winter freezing in the underlying tailings. Tailings recovered from field lysimeters
    beneath these covers also had lower pore-water iron and sulfate concentrations
    than tailings from the uncovered lysimeter. Groundwater entered the lysimeters
    during the experiment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - ENVO:00000003
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_tailing.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the study-specific field cover measurements, including their observation
    depths and the groundwater mixing qualification.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the single exposed and two differently compacted soil-cover plots, with
    the membrane plot separate.
  - Check the concentration summary against the actual Figure 2 sampling depths and
    the winter observations.
  - Bind both three-year field lysimeter chemistry ranges and distinguish groundwater
    mixing and laboratory post-test results.
  target_ids:
  - ENVO:00000003
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_tailing.yaml
    role: Authoritative study graph
limitations:
- One impoundment supplied all four plots. The two soil covers differed in compaction
  and initial moisture. No randomization or treatment-level significance tests are
  reported.
- The deepest measured gas points under the soil covers are in the basal sand. The
  authors give a covered tailings surface concentration in the Results. A modeled
  diffusive flux and the separately measured membrane profile have different denominators.
- Groundwater entered the lysimeters in spring 1992. The three-year pore-water concentrations
  integrate this mixing. The paper gives ranges without numbers of field water samples
  in each range. Laboratory columns used a different configuration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T062450Z-iron-king-tailings-chemistry
  relationship: Iron King covered field compost and tailings chemistry. The Waite
    Amulet comparison concerns physical soil covers, winter freezing and separate
    pore-water constituents.
```
