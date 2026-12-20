# Nitrous oxide and nitrate-derived nitrogen gases in compacted and uncompacted city park soil

- Review: 20261220T072149Z-urban-park-soil-compaction-and-nitrate-derived-gases
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T07:19:14.374885Z
- Finished UTC: 2026-12-20T07:21:49.605512Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Aerated compacted soil produced more nitrous oxide than uncompacted soil. The authors assigned a larger fraction of this gas to denitrification in compacted soil and detected no group difference in combined nitrate-derived nitrogen gases in a separate anaerobic assay.

## Scope And Provenance

Nitrous oxide production and isotope-based nitrogen gas comparisons in compacted and uncompacted urban park soil.

Selection: The investigators identify the material as urban park soil and designate uncompacted soil as the comparison. The original figures and abstract do not document the park location, the number of independent field units or how compaction was established.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ddfe10a0d90f873cae239daab47df62f5a25137b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.046cccd783 | data/habitats/terrestrial/city_park.yaml | generated | city park soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |

## Scientific And Domain Assessments

### How did nitrogen gas measurements in compacted park soil compare with uncompacted soil in each laboratory assay?

evidence: supported. Targets: habitatmech:GOLD.046cccd783.

Aerated compacted soil produced more nitrous oxide than uncompacted soil. The authors assigned a larger fraction of this gas to denitrification in compacted soil and detected no group difference in combined nitrate-derived nitrogen gases in a separate anaerobic assay.

## Findings

### F1: The existing city park soil graphs do not quantify the Li study's nitrous oxide production or separate tracer-based source estimates.

minor / open / confirmed; issue key: urban-park-soil-compaction-and-nitrate-derived-gases.

Aerated compacted soil produced more nitrous oxide than uncompacted soil. The authors assigned a larger fraction of this gas to denitrification in compacted soil and detected no group difference in combined nitrate-derived nitrogen gases in a separate anaerobic assay.

## Recommended Actions And Acceptance Checks

### ACT1

Add the urban park soil nitrogen gas comparisons alongside the four existing studies.

- Read both Figure 1 ordinates and the four Figure 2 bars across the axis break.
- Separate total gas measurement from denitrification source partition.
- Check the separate anaerobic isotope comparison and scope every unit and denominator.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/city_park.yaml; Native identity and source attestation | supports | The investigators identify the material as urban park soil and designate uncompacted soil as the comparison. The original figures and abstract do not document the park location, the number of independent field units or how compaction was established. |
| E2 | https://doi.org/10.1007/s11356-013-2355-9; Original abstract, three incubations and comparison groups. | supports | Li and colleagues compared compacted urban park soil with an uncompacted control in three laboratory incubations. The measurements included an unamended time series, an aerobic nitrate-15N assay and a separate anaerobic nitrate-15N assay. The publisher preview does not specify sampling depth, number of independent samples or how the compaction groups were established. |
| E3 | https://doi.org/10.1007/s11356-013-2355-9; Original Fig. 1a, 0–72 h N₂O time series and axis; abstract, original unamended assay. | supports | Figure 1a follows nitrous oxide nitrogen per gram dry soil over 72 hours without extra substrate. The final plotted values are about 2.2 ng N per g dry soil in compacted soil and 1.35 in uncompacted soil. The ordinate gives amount per mass with no hourly divisor. The graphic does not identify its error bars or number of independent samples. |
| E4 | https://doi.org/10.1007/s11356-013-2355-9; Original Fig. 2, axes, legend and four total N₂O bars; original abstract for precise values without inhibitor. | supports | In the aerobic labelled-nitrate assay, total nitrous oxide production without acetylene was 10.11 and 0.02 ng N per g dry soil per hour in compacted and uncompacted soil. Figure 2 displays both groups with and without acetylene on a broken scale. With acetylene the corresponding total nitrous oxide bars are about 79 and 0.11 in the same units. These bars do not directly measure dinitrogen. |
| E5 | https://doi.org/10.1007/s11356-013-2355-9; Original published abstract, aerobic nitrate-labelled experiment, source fractions and total denitrification estimates; Fig. 2 shows total N₂O in the inhibitor comparison. | supports | From the aerobic nitrate tracer and inhibition study, the authors attributed 96% of the emitted nitrous oxide in compacted soil and 36% in uncompacted soil to denitrification. They estimated total denitrification at up to 79.35 and 0.11 ng N per g soil per hour, respectively. The percentages describe the share of emitted nitrous oxide. The study does not measure nitrogen incorporation into microbial biomass or identify an organism responsible. |
| E6 | https://doi.org/10.1007/s11356-013-2355-9; Original abstract, final results on the anaerobic nitrate-label assay. | supports | In a separate anaerobic incubation with labelled nitrate, the authors detected no significant difference between compacted and uncompacted soil in the flux of labelled nitrogen in nitrous oxide plus dinitrogen. They also detected no difference in total nitrogen losses. The accessible report does not give numerical group means, sample count or a P value for these comparisons. |

## Limits And Additional Notes

- The accessible original does not establish sampling depth, numbers of independent sites or assay units, or whether compaction was imposed in the laboratory or observed at collection.
- Figure 1 gives gas quantity per gram dry soil and Figure 2 gives total nitrous oxide nitrogen per gram dry soil per hour. The images do not define the error bars or identify independent replicates.
- Attribution to denitrification depends on the isotope and inhibitor interpretation. This study does not identify the organisms responsible or measure microbial biomass tracer or in situ park emissions.
- The anaerobic null is a separate assay comparison. Numerical group means, errors and a numerical P value were unavailable in the accessible original.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T072149Z-urban-park-soil-compaction-and-nitrate-derived-gases
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrous oxide and nitrate-derived nitrogen gases in compacted and uncompacted
  city park soil
started_at: '2026-12-20T07:19:14.374885Z'
finished_at: '2026-12-20T07:21:49.605512Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Inspected both original Springer figures and the investigators’
    published abstract. Compared the plot scales, gas species and reported model estimates
    with an independent reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Aerated compacted soil produced more nitrous oxide than uncompacted soil.
  The authors assigned a larger fraction of this gas to denitrification in compacted
  soil and detected no group difference in combined nitrate-derived nitrogen gases
  in a separate anaerobic assay.
source:
  git_revision: ddfe10a0d90f873cae239daab47df62f5a25137b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/city_park.yaml
    sha256: d7ff7d0c0d019ef2f54167facf9350e75f96d0304fb798c66df2fc8709fa88e8
    role: target
  - path: reviews/structured/20261219T165908Z-linan-city-park-soil-ammonia-oxidation-community-markers/review.yaml
    sha256: 212779f265d5645a65f586087e63426f9611cbaa1a0f2cd9be8db90ba2f7e808
    role: context
targets:
- target_id: habitatmech:GOLD.046cccd783
  label: city park soil
  path: data/habitats/terrestrial/city_park.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
scope:
  description: Nitrous oxide production and isotope-based nitrogen gas comparisons
    in compacted and uncompacted urban park soil.
  selection: The investigators identify the material as urban park soil and designate
    uncompacted soil as the comparison. The original figures and abstract do not document
    the park location, the number of independent field units or how compaction was
    established.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.046cccd783
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/city_park.yaml
  locator: Native identity and source attestation
  summary: The investigators identify the material as urban park soil and designate
    uncompacted soil as the comparison. The original figures and abstract do not document
    the park location, the number of independent field units or how compaction was
    established.
  snapshot_sha256: d7ff7d0c0d019ef2f54167facf9350e75f96d0304fb798c66df2fc8709fa88e8
  accessed_at: '2026-12-20T07:21:49.605512Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-013-2355-9
  locator: Original abstract, three incubations and comparison groups.
  summary: Li and colleagues compared compacted urban park soil with an uncompacted
    control in three laboratory incubations. The measurements included an unamended
    time series, an aerobic nitrate-15N assay and a separate anaerobic nitrate-15N
    assay. The publisher preview does not specify sampling depth, number of independent
    samples or how the compaction groups were established.
  snapshot_sha256: c582e96fb86393f1d968fb281d1f8ecf19cb7279586ecebd61e0b0c91bab1ef7
  accessed_at: '2026-12-20T07:21:49.605512Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-013-2355-9
  locator: Original Fig. 1a, 0–72 h N₂O time series and axis; abstract, original unamended
    assay.
  summary: Figure 1a follows nitrous oxide nitrogen per gram dry soil over 72 hours
    without extra substrate. The final plotted values are about 2.2 ng N per g dry
    soil in compacted soil and 1.35 in uncompacted soil. The ordinate gives amount
    per mass with no hourly divisor. The graphic does not identify its error bars
    or number of independent samples.
  snapshot_sha256: c2c643972384657c19483f9d0f27efb12bda5e36af8c68c6c495af6744687a4f
  accessed_at: '2026-12-20T07:21:49.605512Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-013-2355-9
  locator: Original Fig. 2, axes, legend and four total N₂O bars; original abstract
    for precise values without inhibitor.
  summary: In the aerobic labelled-nitrate assay, total nitrous oxide production without
    acetylene was 10.11 and 0.02 ng N per g dry soil per hour in compacted and uncompacted
    soil. Figure 2 displays both groups with and without acetylene on a broken scale.
    With acetylene the corresponding total nitrous oxide bars are about 79 and 0.11
    in the same units. These bars do not directly measure dinitrogen.
  snapshot_sha256: 9fb183f95529d0f97ddf5f9304864c99701314190b440f9616841535dcfda4d0
  accessed_at: '2026-12-20T07:21:49.605512Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-013-2355-9
  locator: Original published abstract, aerobic nitrate-labelled experiment, source
    fractions and total denitrification estimates; Fig. 2 shows total N₂O in the inhibitor
    comparison.
  summary: From the aerobic nitrate tracer and inhibition study, the authors attributed
    96% of the emitted nitrous oxide in compacted soil and 36% in uncompacted soil
    to denitrification. They estimated total denitrification at up to 79.35 and 0.11
    ng N per g soil per hour, respectively. The percentages describe the share of
    emitted nitrous oxide. The study does not measure nitrogen incorporation into
    microbial biomass or identify an organism responsible.
  snapshot_sha256: c582e96fb86393f1d968fb281d1f8ecf19cb7279586ecebd61e0b0c91bab1ef7
  accessed_at: '2026-12-20T07:21:49.605512Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-013-2355-9
  locator: Original abstract, final results on the anaerobic nitrate-label assay.
  summary: In a separate anaerobic incubation with labelled nitrate, the authors detected
    no significant difference between compacted and uncompacted soil in the flux of
    labelled nitrogen in nitrous oxide plus dinitrogen. They also detected no difference
    in total nitrogen losses. The accessible report does not give numerical group
    means, sample count or a P value for these comparisons.
  snapshot_sha256: c582e96fb86393f1d968fb281d1f8ecf19cb7279586ecebd61e0b0c91bab1ef7
  accessed_at: '2026-12-20T07:21:49.605512Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/city_park.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/urban-park-soil-compaction-and-nitrate-derived-gases/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/urban-park-soil-compaction-and-nitrate-derived-gases/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/urban-park-soil-compaction-and-nitrate-derived-gases/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did nitrogen gas measurements in compacted park soil compare with uncompacted
    soil in each laboratory assay?
  outcome: supported
  summary: Aerated compacted soil produced more nitrous oxide than uncompacted soil.
    The authors assigned a larger fraction of this gas to denitrification in compacted
    soil and detected no group difference in combined nitrate-derived nitrogen gases
    in a separate anaerobic assay.
  target_ids:
  - habitatmech:GOLD.046cccd783
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: urban-park-soil-compaction-and-nitrate-derived-gases
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing city park soil graphs do not quantify the Li study's nitrous
    oxide production or separate tracer-based source estimates.
  description: Aerated compacted soil produced more nitrous oxide than uncompacted
    soil. The authors assigned a larger fraction of this gas to denitrification in
    compacted soil and detected no group difference in combined nitrate-derived nitrogen
    gases in a separate anaerobic assay.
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
  - habitatmech:GOLD.046cccd783
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the urban park soil nitrogen gas comparisons alongside the four
    existing studies.
  finding_ids:
  - F1
  acceptance_checks:
  - Read both Figure 1 ordinates and the four Figure 2 bars across the axis break.
  - Separate total gas measurement from denitrification source partition.
  - Check the separate anaerobic isotope comparison and scope every unit and denominator.
  target_ids:
  - habitatmech:GOLD.046cccd783
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
limitations:
- The accessible original does not establish sampling depth, numbers of independent
  sites or assay units, or whether compaction was imposed in the laboratory or observed
  at collection.
- Figure 1 gives gas quantity per gram dry soil and Figure 2 gives total nitrous oxide
  nitrogen per gram dry soil per hour. The images do not define the error bars or
  identify independent replicates.
- Attribution to denitrification depends on the isotope and inhibitor interpretation.
  This study does not identify the organisms responsible or measure microbial biomass
  tracer or in situ park emissions.
- The anaerobic null is a separate assay comparison. Numerical group means, errors
  and a numerical P value were unavailable in the accessible original.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T165908Z-linan-city-park-soil-ammonia-oxidation-community-markers
  relationship: follows_up
```
