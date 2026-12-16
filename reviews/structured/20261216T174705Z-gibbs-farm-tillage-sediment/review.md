# Surface runoff and sediment export under two tillage systems at Gibbs Farm

- Review: 20261216T174705Z-gibbs-farm-tillage-sediment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T17:45:55.807041Z
- Finished UTC: 2026-12-16T17:47:05.959650Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across ten years at Gibbs Farm, the strip-tilled block produced about 41% less cumulative surface runoff and 87% lower estimated mean annual sediment export than the conventionally tilled block. Both blocks supported cotton and peanuts with winter cover crops. Each tillage system occupied one block containing three fields along the slope.

## Scope And Provenance

Surface water and sediment exported at the six agricultural field outlets of Gibbs Farm, Georgia, during 2000–2009.

Selection: The native ENVO field is land used to cultivate crops or graze livestock. Endale et al. measured runoff leaving bermed cotton–peanut fields at Gibbs Farm. The old Queensland study remains an independent experiment on a fertiliser treatment and field greenhouse-gas emissions. The current study supplies no new occurrence assertions for GOLD or PREGO.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000114 | data/habitats/terrestrial/agricultural_field.yaml | generated | agricultural field |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000114 | The native validation passed. |
| overlay | passed | True | ENVO:00000114 | The native validation passed. |
| strict | passed | True | ENVO:00000114 | The native validation passed. |

## Scientific And Domain Assessments

### Field export of surface water and sediment under two tillage systems

evidence: supported. Targets: ENVO:00000114.

Endale et al. randomly allocated tillage to two blocks at the University of Georgia Gibbs Farm in Tift County. The north block received conventional tillage with residue incorporation; the south block received strip tillage through the cover-crop mulch. Each block comprised three bermed 0.2 ha fields at upper, middle and lower slope positions. Surface runoff was monitored at the six field outlets during cotton–peanut production from 2000 through 2009. Calibrated flume measurements gave a mean ten-year cumulative runoff depth of 2,686 mm across the three conventional-tillage fields and 1,577 mm across the three strip-tillage fields, about 41% less under strip tillage. The values are cumulative field depths for 2000–2009: the Results report sums of 8,059 and 4,731 mm across the three fields in each treatment. Mean annual sediment export in field surface runoff was estimated at 1,823 kg ha⁻¹ yr⁻¹ under conventional tillage and 237 kg ha⁻¹ yr⁻¹ under strip tillage, about 87% lower in the strip-tilled block. The investigators estimated daily loads from measured runoff and suspended sediment concentrations. The flow-proportional samples covered 88–95% of the runoff volume.

## Findings

### F1: The agricultural field record lacks a long-term trial of tillage and sediment export

minor / open / confirmed; issue key: gibbs-farm-tillage-sediment.

Endale et al. randomly allocated tillage to two blocks at the University of Georgia Gibbs Farm in Tift County. The north block received conventional tillage with residue incorporation; the south block received strip tillage through the cover-crop mulch. Each block comprised three bermed 0.2 ha fields at upper, middle and lower slope positions. Surface runoff was monitored at the six field outlets during cotton–peanut production from 2000 through 2009. Calibrated flume measurements gave a mean ten-year cumulative runoff depth of 2,686 mm across the three conventional-tillage fields and 1,577 mm across the three strip-tillage fields, about 41% less under strip tillage. The values are cumulative field depths for 2000–2009: the Results report sums of 8,059 and 4,731 mm across the three fields in each treatment. Mean annual sediment export in field surface runoff was estimated at 1,823 kg ha⁻¹ yr⁻¹ under conventional tillage and 237 kg ha⁻¹ yr⁻¹ under strip tillage, about 87% lower in the strip-tilled block. The investigators estimated daily loads from measured runoff and suspended sediment concentrations. The flow-proportional samples covered 88–95% of the runoff volume.

## Recommended Actions And Acceptance Checks

### ACT1

Append the monitored Gibbs Farm tillage comparison and preserve the complete Queensland fertiliser graph, native identity, history and source scope.

- Confirm block-level allocation, outlet monitoring, units, dates and flow sampling in the original field study.
- Verify the quoted ten-year cumulative runoff and annual sediment means. Append the graph and preserve the earlier graph and historical events byte for byte.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_field.yaml; Native identity and source attestation | supports | The native ENVO field is land used to cultivate crops or graze livestock. Endale et al. measured runoff leaving bermed cotton–peanut fields at Gibbs Farm. The old Queensland study remains an independent experiment on a fertiliser treatment and field greenhouse-gas emissions. The current study supplies no new occurrence assertions for GOLD or PREGO. |
| E2 | https://doi.org/10.13031/trans.57.10554; Methods pp. 1612–1615, Figure 1. Allocation of treatment to whole blocks, positions of six monitored fields, cropping, monitoring and sediment calculations. | supports | Endale et al. randomly allocated tillage to two blocks at the University of Georgia Gibbs Farm in Tift County. The north block received conventional tillage with residue incorporation; the south block received strip tillage through the cover-crop mulch. Each block comprised three bermed 0.2 ha fields at upper, middle and lower slope positions. Surface runoff was monitored at the six field outlets during cotton–peanut production from 2000 through 2009. |
| E3 | https://doi.org/10.13031/trans.57.10554; Results pp. 1616–1617, Figure 2d–f: ten-year cumulative runoff curves and annual runoff by field. Discussion p. 1623 gives means of the three cumulative field depths. | supports | Calibrated flume measurements gave a mean ten-year cumulative runoff depth of 2,686 mm across the three conventional-tillage fields and 1,577 mm across the three strip-tillage fields, about 41% less under strip tillage. The values are cumulative field depths for 2000–2009: the Results report sums of 8,059 and 4,731 mm across the three fields in each treatment. |
| E4 | https://doi.org/10.13031/trans.57.10554; Results pp. 1618–1619 and Figure 3. Annual total sediment export in each tillage block and mean across years. Collection and load estimation on pp. 1614–1615. | supports | Mean annual sediment export in field surface runoff was estimated at 1,823 kg ha⁻¹ yr⁻¹ under conventional tillage and 237 kg ha⁻¹ yr⁻¹ under strip tillage, about 87% lower in the strip-tilled block. The investigators estimated daily loads from measured runoff and suspended sediment concentrations. The flow-proportional samples covered 88–95% of the runoff volume. |

## Limits And Additional Notes

- Tillage was assigned to two whole blocks, one per treatment. The three upper, middle and lower fields in each block are monitored positions within the assigned block. One farm, ten repeated years and comparisons within slope positions do not establish six independently randomized tillage units. Differences specific to block location can contribute.
- The study included natural rain, supplemental irrigation, a winter cover crop and rotational cotton–peanut management. Both blocks retained crop residues, with incorporation by conventional tillage. Tillage and the resulting placement of crop residues were not independently varied.
- The two monitoring summaries have different denominators. The 2,686 and 1,577 mm runoff depths summarize the full ten years; the Discussion refers to these as annual, but Figures 2d–f and the sums across fields establish their cumulative basis. The sediment loads of 1,823 and 237 kg ha⁻¹ yr⁻¹ are annual means.
- The instruments measured outlet runoff stage and used flume calibration curves for discharge. Filtered dry sediment mass per sampled water volume supplied concentration. Sediment loads are estimates from daily concentration and flow. Very shallow flows and some events lacked samples. None of these quantities measures subsurface drainage or export through the receiving river.
- The study tests normalized runoff and sediment-loss coefficients at individual slope positions. No pairwise P value or uncertainty reported for the two overall ten-year runoff depths or the annual sediment means is assigned to these descriptive comparisons.
- The native ENVO field is land used to cultivate crops or graze livestock. Endale et al. measured runoff leaving bermed cotton–peanut fields at Gibbs Farm. The old Queensland study remains an independent experiment on a fertiliser treatment and field greenhouse-gas emissions. The current study supplies no new occurrence assertions for GOLD or PREGO.
- The December follow-up resolved the field’s GOLD context-parent and flattened synonym-scope findings as F6 and F7. The regulated agricultural land-use parent, original field synonyms and source-specific counts are preserved. The new crop-field outlet measurements are separate from both the Queensland fertilizer trial and the red-soil rainfall-tank experiment under the runoff-water owner.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T174705Z-gibbs-farm-tillage-sediment
kind: record
repository: CultureBotAI/HabitatMech
title: Surface runoff and sediment export under two tillage systems at Gibbs Farm
started_at: '2026-12-16T17:45:55.807041Z'
finished_at: '2026-12-16T17:47:05.959650Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the journal paper’s allocation, outlet measurements,
    cumulative depths and estimated sediment loads, and obtained independent review
    of these quantities and the block-level sampling design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across ten years at Gibbs Farm, the strip-tilled block produced about 41%
  less cumulative surface runoff and 87% lower estimated mean annual sediment export
  than the conventionally tilled block. Both blocks supported cotton and peanuts with
  winter cover crops. Each tillage system occupied one block containing three fields
  along the slope.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_field.yaml
    sha256: 73faf28e336f60a615ce6cbb0c68be5397b46680442ceabad5e482904a72e8a3
    role: target
  - path: reviews/structured/20261212T195003Z-agricultural-field-current-proposal/review.yaml
    sha256: 4bc323ba57212dd9344727c40070dcf3839c2d8b40ec03bf3e75a074732cd4ad
    role: context
  - path: reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml
    sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
    role: context
targets:
- target_id: ENVO:00000114
  label: agricultural field
  path: data/habitats/terrestrial/agricultural_field.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_field.yaml
    role: Authoritative study graph
scope:
  description: Surface water and sediment exported at the six agricultural field outlets
    of Gibbs Farm, Georgia, during 2000–2009.
  selection: The native ENVO field is land used to cultivate crops or graze livestock.
    Endale et al. measured runoff leaving bermed cotton–peanut fields at Gibbs Farm.
    The old Queensland study remains an independent experiment on a fertiliser treatment
    and field greenhouse-gas emissions. The current study supplies no new occurrence
    assertions for GOLD or PREGO.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000114
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_field.yaml
  locator: Native identity and source attestation
  summary: The native ENVO field is land used to cultivate crops or graze livestock.
    Endale et al. measured runoff leaving bermed cotton–peanut fields at Gibbs Farm.
    The old Queensland study remains an independent experiment on a fertiliser treatment
    and field greenhouse-gas emissions. The current study supplies no new occurrence
    assertions for GOLD or PREGO.
  snapshot_sha256: 73faf28e336f60a615ce6cbb0c68be5397b46680442ceabad5e482904a72e8a3
  accessed_at: '2026-12-16T17:47:05.959650Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.13031/trans.57.10554
  locator: Methods pp. 1612–1615, Figure 1. Allocation of treatment to whole blocks,
    positions of six monitored fields, cropping, monitoring and sediment calculations.
  summary: Endale et al. randomly allocated tillage to two blocks at the University
    of Georgia Gibbs Farm in Tift County. The north block received conventional tillage
    with residue incorporation; the south block received strip tillage through the
    cover-crop mulch. Each block comprised three bermed 0.2 ha fields at upper, middle
    and lower slope positions. Surface runoff was monitored at the six field outlets
    during cotton–peanut production from 2000 through 2009.
  snapshot_sha256: 5e22a108cf696689b9466f0f02b3dad4931bc1f34bc6239d3ad2b1342e9de849
  accessed_at: '2026-12-16T17:47:05.959650Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.13031/trans.57.10554
  locator: 'Results pp. 1616–1617, Figure 2d–f: ten-year cumulative runoff curves
    and annual runoff by field. Discussion p. 1623 gives means of the three cumulative
    field depths.'
  summary: 'Calibrated flume measurements gave a mean ten-year cumulative runoff depth
    of 2,686 mm across the three conventional-tillage fields and 1,577 mm across the
    three strip-tillage fields, about 41% less under strip tillage. The values are
    cumulative field depths for 2000–2009: the Results report sums of 8,059 and 4,731
    mm across the three fields in each treatment.'
  snapshot_sha256: a1284a7be7534e6383e4fda8f0f250d249a04318193e7bdf02b84cf5ab0f805a
  accessed_at: '2026-12-16T17:47:05.959650Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.13031/trans.57.10554
  locator: Results pp. 1618–1619 and Figure 3. Annual total sediment export in each
    tillage block and mean across years. Collection and load estimation on pp. 1614–1615.
  summary: Mean annual sediment export in field surface runoff was estimated at 1,823
    kg ha⁻¹ yr⁻¹ under conventional tillage and 237 kg ha⁻¹ yr⁻¹ under strip tillage,
    about 87% lower in the strip-tilled block. The investigators estimated daily loads
    from measured runoff and suspended sediment concentrations. The flow-proportional
    samples covered 88–95% of the runoff volume.
  snapshot_sha256: 0e8292c59d0b40809d1692401591b46472f30b6cd0a3adc25627a7adbc370021
  accessed_at: '2026-12-16T17:47:05.959650Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_field.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000114
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gibbs-farm-tillage-sediment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000114
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gibbs-farm-tillage-sediment/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gibbs-farm-tillage-sediment/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000114
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field export of surface water and sediment under two tillage systems
  outcome: supported
  summary: 'Endale et al. randomly allocated tillage to two blocks at the University
    of Georgia Gibbs Farm in Tift County. The north block received conventional tillage
    with residue incorporation; the south block received strip tillage through the
    cover-crop mulch. Each block comprised three bermed 0.2 ha fields at upper, middle
    and lower slope positions. Surface runoff was monitored at the six field outlets
    during cotton–peanut production from 2000 through 2009. Calibrated flume measurements
    gave a mean ten-year cumulative runoff depth of 2,686 mm across the three conventional-tillage
    fields and 1,577 mm across the three strip-tillage fields, about 41% less under
    strip tillage. The values are cumulative field depths for 2000–2009: the Results
    report sums of 8,059 and 4,731 mm across the three fields in each treatment. Mean
    annual sediment export in field surface runoff was estimated at 1,823 kg ha⁻¹
    yr⁻¹ under conventional tillage and 237 kg ha⁻¹ yr⁻¹ under strip tillage, about
    87% lower in the strip-tilled block. The investigators estimated daily loads from
    measured runoff and suspended sediment concentrations. The flow-proportional samples
    covered 88–95% of the runoff volume.'
  target_ids:
  - ENVO:00000114
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: gibbs-farm-tillage-sediment
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The agricultural field record lacks a long-term trial of tillage and sediment
    export
  description: 'Endale et al. randomly allocated tillage to two blocks at the University
    of Georgia Gibbs Farm in Tift County. The north block received conventional tillage
    with residue incorporation; the south block received strip tillage through the
    cover-crop mulch. Each block comprised three bermed 0.2 ha fields at upper, middle
    and lower slope positions. Surface runoff was monitored at the six field outlets
    during cotton–peanut production from 2000 through 2009. Calibrated flume measurements
    gave a mean ten-year cumulative runoff depth of 2,686 mm across the three conventional-tillage
    fields and 1,577 mm across the three strip-tillage fields, about 41% less under
    strip tillage. The values are cumulative field depths for 2000–2009: the Results
    report sums of 8,059 and 4,731 mm across the three fields in each treatment. Mean
    annual sediment export in field surface runoff was estimated at 1,823 kg ha⁻¹
    yr⁻¹ under conventional tillage and 237 kg ha⁻¹ yr⁻¹ under strip tillage, about
    87% lower in the strip-tilled block. The investigators estimated daily loads from
    measured runoff and suspended sediment concentrations. The flow-proportional samples
    covered 88–95% of the runoff volume.'
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00000114
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_field.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the monitored Gibbs Farm tillage comparison and preserve the
    complete Queensland fertiliser graph, native identity, history and source scope.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm block-level allocation, outlet monitoring, units, dates and flow sampling
    in the original field study.
  - Verify the quoted ten-year cumulative runoff and annual sediment means. Append
    the graph and preserve the earlier graph and historical events byte for byte.
  target_ids:
  - ENVO:00000114
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_field.yaml
    role: Authoritative study graph
limitations:
- Tillage was assigned to two whole blocks, one per treatment. The three upper, middle
  and lower fields in each block are monitored positions within the assigned block.
  One farm, ten repeated years and comparisons within slope positions do not establish
  six independently randomized tillage units. Differences specific to block location
  can contribute.
- The study included natural rain, supplemental irrigation, a winter cover crop and
  rotational cotton–peanut management. Both blocks retained crop residues, with incorporation
  by conventional tillage. Tillage and the resulting placement of crop residues were
  not independently varied.
- The two monitoring summaries have different denominators. The 2,686 and 1,577 mm
  runoff depths summarize the full ten years; the Discussion refers to these as annual,
  but Figures 2d–f and the sums across fields establish their cumulative basis. The
  sediment loads of 1,823 and 237 kg ha⁻¹ yr⁻¹ are annual means.
- The instruments measured outlet runoff stage and used flume calibration curves for
  discharge. Filtered dry sediment mass per sampled water volume supplied concentration.
  Sediment loads are estimates from daily concentration and flow. Very shallow flows
  and some events lacked samples. None of these quantities measures subsurface drainage
  or export through the receiving river.
- The study tests normalized runoff and sediment-loss coefficients at individual slope
  positions. No pairwise P value or uncertainty reported for the two overall ten-year
  runoff depths or the annual sediment means is assigned to these descriptive comparisons.
- The native ENVO field is land used to cultivate crops or graze livestock. Endale
  et al. measured runoff leaving bermed cotton–peanut fields at Gibbs Farm. The old
  Queensland study remains an independent experiment on a fertiliser treatment and
  field greenhouse-gas emissions. The current study supplies no new occurrence assertions
  for GOLD or PREGO.
- The December follow-up resolved the field’s GOLD context-parent and flattened synonym-scope
  findings as F6 and F7. The regulated agricultural land-use parent, original field
  synonyms and source-specific counts are preserved. The new crop-field outlet measurements
  are separate from both the Queensland fertilizer trial and the red-soil rainfall-tank
  experiment under the runoff-water owner.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T121918Z-twenty-four-owners-applied-followup
  relationship: The December follow-up resolved the field’s GOLD context-parent and
    flattened synonym-scope findings as F6 and F7. The regulated agricultural land-use
    parent, original field synonyms and source-specific counts are preserved. The
    new crop-field outlet measurements are separate from both the Queensland fertilizer
    trial and the red-soil rainfall-tank experiment under the runoff-water owner.
```
