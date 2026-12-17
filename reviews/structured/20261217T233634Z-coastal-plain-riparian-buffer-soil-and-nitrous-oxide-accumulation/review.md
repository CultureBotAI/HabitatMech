# Potential denitrification and nitrous oxide accumulation in North Carolina riparian buffer soils

- Review: 20261217T233634Z-coastal-plain-riparian-buffer-soil-and-nitrous-oxide-accumulation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T23:33:04.736268Z
- Finished UTC: 2026-12-17T23:36:34.892333Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Hunt et al. compared unamended soils with glucose-plus-nitrate treatments in North Carolina streamside buffers. Separate anaerobic assays with and without acetylene distinguished potential denitrification from net nitrous oxide accumulation. These results use the marsh, forest and grass buffer soils downslope of cultivated fields. Mean potential denitrification rose from 170 to 742 µg N₂O-N per kilogram of soil per hour with glucose and nitrate in marsh soil. This site was sampled only in 2004. In soil from forested buffers below cultivated fields, mean potential denitrification rose from 44 to 209 µg N₂O-N per kilogram per hour with the combined amendment.

## Scope And Provenance

Laboratory assays on soils sampled from streamside buffers in the Herrings Marsh Run watershed.

Selection: A soil situated at the riparian interface between land and a freshwater stream or river.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9dc7eacd9798322159a3bc5afb15783ae686c1ad.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0a25c948fa | data/habitats/terrestrial/riparian_soil.yaml | generated | unclassified riparian soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0a25c948fa | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0a25c948fa | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0a25c948fa | The native validation passed. |

## Scientific And Domain Assessments

### Potential denitrification and nitrous oxide accumulation in North Carolina riparian buffer soils

evidence: supported. Targets: habitatmech:GOLD.0a25c948fa.

Hunt et al. compared unamended soils with glucose-plus-nitrate treatments in North Carolina streamside buffers. Separate anaerobic assays with and without acetylene distinguished potential denitrification from net nitrous oxide accumulation. These results use the marsh, forest and grass buffer soils downslope of cultivated fields. Mean potential denitrification rose from 170 to 742 µg N₂O-N per kilogram of soil per hour with glucose and nitrate in marsh soil. This site was sampled only in 2004. In soil from forested buffers below cultivated fields, mean potential denitrification rose from 44 to 209 µg N₂O-N per kilogram per hour with the combined amendment. In the grass buffers downslope of cultivated fields, mean nitrous oxide accumulation increased from 1 to 18 µg N₂O-N per kilogram of soil per hour with the combined amendment. The difference exceeded the site-specific least significant difference of 14 at the 5% level.

## Findings

### F1: Potential denitrification and nitrous oxide accumulation in North Carolina riparian buffer soils

minor / open / confirmed; issue key: coastal-plain-riparian-buffer-soil-and-nitrous-oxide-accumulation.

Hunt et al. compared unamended soils with glucose-plus-nitrate treatments in North Carolina streamside buffers. Separate anaerobic assays with and without acetylene distinguished potential denitrification from net nitrous oxide accumulation. These results use the marsh, forest and grass buffer soils downslope of cultivated fields. Mean potential denitrification rose from 170 to 742 µg N₂O-N per kilogram of soil per hour with glucose and nitrate in marsh soil. This site was sampled only in 2004. In soil from forested buffers below cultivated fields, mean potential denitrification rose from 44 to 209 µg N₂O-N per kilogram per hour with the combined amendment. In the grass buffers downslope of cultivated fields, mean nitrous oxide accumulation increased from 1 to 18 µg N₂O-N per kilogram of soil per hour with the combined amendment. The difference exceeded the site-specific least significant difference of 14 at the 5% level.

## Recommended Actions And Acceptance Checks

### ACT1

Add the study-specific comparisons and reference each measured endpoint.

- Match each comparison to its study group and corresponding evidence.
- Verify the native overlay, review provenance and regenerated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riparian_soil.yaml; Native identity and source attestation | supports | A soil situated at the riparian interface between land and a freshwater stream or river. |
| E2 | https://doi.org/10.2134/jeq2006.0255; Methods, site descriptions and Table 3 | supports | Hunt et al. compared unamended soils with glucose-plus-nitrate treatments in North Carolina streamside buffers. Separate anaerobic assays with and without acetylene distinguished potential denitrification from net nitrous oxide accumulation. These results use the marsh, forest and grass buffer soils downslope of cultivated fields. |
| E3 | https://doi.org/10.2134/jeq2006.0255; Table 3, site C, with acetylene | supports | Mean potential denitrification rose from 170 to 742 µg N₂O-N per kilogram of soil per hour with glucose and nitrate in marsh soil. This site was sampled only in 2004. |
| E4 | https://doi.org/10.2134/jeq2006.0255; Table 3, site D, with acetylene | supports | In soil from forested buffers below cultivated fields, mean potential denitrification rose from 44 to 209 µg N₂O-N per kilogram per hour with the combined amendment. |
| E5 | https://doi.org/10.2134/jeq2006.0255; Table 3, site G, without acetylene | supports | In the grass buffers downslope of cultivated fields, mean nitrous oxide accumulation increased from 1 to 18 µg N₂O-N per kilogram of soil per hour with the combined amendment. The difference exceeded the site-specific least significant difference of 14 at the 5% level. |

## Limits And Additional Notes

- The measurements are anaerobic laboratory potentials. Actual nitrous oxide flux at the soil surface was outside this experiment.
- Glucose and nitrate were added together. The comparisons do not resolve separate carbon and nitrogen effects.
- The source record also has later pond-mat associations. This experiment is an independent example of its defined riparian soil material.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T233634Z-coastal-plain-riparian-buffer-soil-and-nitrous-oxide-accumulation
kind: record
repository: CultureBotAI/HabitatMech
title: Potential denitrification and nitrous oxide accumulation in North Carolina
  riparian buffer soils
started_at: '2026-12-17T23:33:04.736268Z'
finished_at: '2026-12-17T23:36:34.892333Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original methods, statistical results, observation
    units and sampled material against the native habitat and its source attestation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Hunt et al. compared unamended soils with glucose-plus-nitrate treatments
  in North Carolina streamside buffers. Separate anaerobic assays with and without
  acetylene distinguished potential denitrification from net nitrous oxide accumulation.
  These results use the marsh, forest and grass buffer soils downslope of cultivated
  fields. Mean potential denitrification rose from 170 to 742 µg N₂O-N per kilogram
  of soil per hour with glucose and nitrate in marsh soil. This site was sampled only
  in 2004. In soil from forested buffers below cultivated fields, mean potential denitrification
  rose from 44 to 209 µg N₂O-N per kilogram per hour with the combined amendment.
source:
  git_revision: 9dc7eacd9798322159a3bc5afb15783ae686c1ad
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/riparian_soil.yaml
    sha256: 70f044ef9bfd5b2f616abfe84ae6b67ff052b6ad5bf723e48ac96a22aa71a073
    role: target
  - path: reviews/structured/20261217T034946Z-lake-champlain-riparian-soil-phosphorus/review.yaml
    sha256: 560d0cab2c0887d7c1ada926649cf164b3e57ae4db03a012ecbcc296ecac7f0c
    role: context
targets:
- target_id: habitatmech:GOLD.0a25c948fa
  label: unclassified riparian soil
  path: data/habitats/terrestrial/riparian_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_soil.yaml
    role: Authoritative study graph
scope:
  description: Laboratory assays on soils sampled from streamside buffers in the Herrings
    Marsh Run watershed.
  selection: A soil situated at the riparian interface between land and a freshwater
    stream or river.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0a25c948fa
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riparian_soil.yaml
  locator: Native identity and source attestation
  summary: A soil situated at the riparian interface between land and a freshwater
    stream or river.
  snapshot_sha256: 70f044ef9bfd5b2f616abfe84ae6b67ff052b6ad5bf723e48ac96a22aa71a073
  accessed_at: '2026-12-17T23:36:34.892333Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2006.0255
  locator: Methods, site descriptions and Table 3
  summary: Hunt et al. compared unamended soils with glucose-plus-nitrate treatments
    in North Carolina streamside buffers. Separate anaerobic assays with and without
    acetylene distinguished potential denitrification from net nitrous oxide accumulation.
    These results use the marsh, forest and grass buffer soils downslope of cultivated
    fields.
  snapshot_sha256: ce39c1afc16b5a2ba46eb3c10a2e20f934bf255ad995012b9cf99631595abbb3
  accessed_at: '2026-12-17T23:36:34.892333Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2006.0255
  locator: Table 3, site C, with acetylene
  summary: Mean potential denitrification rose from 170 to 742 µg N₂O-N per kilogram
    of soil per hour with glucose and nitrate in marsh soil. This site was sampled
    only in 2004.
  snapshot_sha256: ce39c1afc16b5a2ba46eb3c10a2e20f934bf255ad995012b9cf99631595abbb3
  accessed_at: '2026-12-17T23:36:34.892333Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2006.0255
  locator: Table 3, site D, with acetylene
  summary: In soil from forested buffers below cultivated fields, mean potential denitrification
    rose from 44 to 209 µg N₂O-N per kilogram per hour with the combined amendment.
  snapshot_sha256: ce39c1afc16b5a2ba46eb3c10a2e20f934bf255ad995012b9cf99631595abbb3
  accessed_at: '2026-12-17T23:36:34.892333Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2006.0255
  locator: Table 3, site G, without acetylene
  summary: In the grass buffers downslope of cultivated fields, mean nitrous oxide
    accumulation increased from 1 to 18 µg N₂O-N per kilogram of soil per hour with
    the combined amendment. The difference exceeded the site-specific least significant
    difference of 14 at the 5% level.
  snapshot_sha256: ce39c1afc16b5a2ba46eb3c10a2e20f934bf255ad995012b9cf99631595abbb3
  accessed_at: '2026-12-17T23:36:34.892333Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/riparian_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/coastal-plain-riparian-buffer-soil-and-nitrous-oxide-accumulation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/coastal-plain-riparian-buffer-soil-and-nitrous-oxide-accumulation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/coastal-plain-riparian-buffer-soil-and-nitrous-oxide-accumulation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Potential denitrification and nitrous oxide accumulation in North Carolina
    riparian buffer soils
  outcome: supported
  summary: Hunt et al. compared unamended soils with glucose-plus-nitrate treatments
    in North Carolina streamside buffers. Separate anaerobic assays with and without
    acetylene distinguished potential denitrification from net nitrous oxide accumulation.
    These results use the marsh, forest and grass buffer soils downslope of cultivated
    fields. Mean potential denitrification rose from 170 to 742 µg N₂O-N per kilogram
    of soil per hour with glucose and nitrate in marsh soil. This site was sampled
    only in 2004. In soil from forested buffers below cultivated fields, mean potential
    denitrification rose from 44 to 209 µg N₂O-N per kilogram per hour with the combined
    amendment. In the grass buffers downslope of cultivated fields, mean nitrous oxide
    accumulation increased from 1 to 18 µg N₂O-N per kilogram of soil per hour with
    the combined amendment. The difference exceeded the site-specific least significant
    difference of 14 at the 5% level.
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: coastal-plain-riparian-buffer-soil-and-nitrous-oxide-accumulation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Potential denitrification and nitrous oxide accumulation in North Carolina
    riparian buffer soils
  description: Hunt et al. compared unamended soils with glucose-plus-nitrate treatments
    in North Carolina streamside buffers. Separate anaerobic assays with and without
    acetylene distinguished potential denitrification from net nitrous oxide accumulation.
    These results use the marsh, forest and grass buffer soils downslope of cultivated
    fields. Mean potential denitrification rose from 170 to 742 µg N₂O-N per kilogram
    of soil per hour with glucose and nitrate in marsh soil. This site was sampled
    only in 2004. In soil from forested buffers below cultivated fields, mean potential
    denitrification rose from 44 to 209 µg N₂O-N per kilogram per hour with the combined
    amendment. In the grass buffers downslope of cultivated fields, mean nitrous oxide
    accumulation increased from 1 to 18 µg N₂O-N per kilogram of soil per hour with
    the combined amendment. The difference exceeded the site-specific least significant
    difference of 14 at the 5% level.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the study-specific comparisons and reference each measured endpoint.
  finding_ids:
  - F1
  acceptance_checks:
  - Match each comparison to its study group and corresponding evidence.
  - Verify the native overlay, review provenance and regenerated record.
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_soil.yaml
    role: Authoritative study graph
limitations:
- The measurements are anaerobic laboratory potentials. Actual nitrous oxide flux
  at the soil surface was outside this experiment.
- Glucose and nitrate were added together. The comparisons do not resolve separate
  carbon and nitrogen effects.
- The source record also has later pond-mat associations. This experiment is an independent
  example of its defined riparian soil material.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T034946Z-lake-champlain-riparian-soil-phosphorus
  relationship: Complements the Champlain phosphorus study with direct gas measurements
    on different soils.
```
