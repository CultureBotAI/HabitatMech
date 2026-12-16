# Topsoil carbon and nitrogen under long-term arable cropping at Highfield

- Review: 20261216T063358Z-highfield-arable-land-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T06:32:04.593364Z
- Finished UTC: 2026-12-16T06:33:58.750022Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In three blocks of the Highfield experiment in 2008, topsoil from long-term arable plots had lower organic carbon and total nitrogen concentrations than topsoil from permanent grass in the same blocks. Grass was sampled in April and arable land in September.

## Scope And Provenance

Long-term arable and permanent-grass plots on the silty clay loam of the Highfield experiment at Rothamsted, England. The measurements represent the upper 23 cm in three blocks in 2008.

Selection: The arable treatment comprises plots brought into continuous arable cropping on former permanent grassland. The existing graph describes a separate tillage and nitrite oxidation experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001177 | data/habitats/terrestrial/arable_land.yaml | generated | arable land |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01001177 | The native validation passed. |
| overlay | passed | True | ENVO:01001177 | The native validation passed. |
| strict | passed | True | ENVO:01001177 | The native validation passed. |

## Scientific And Domain Assessments

### Long-term land management and paired topsoil carbon and nitrogen concentrations

evidence: supported. Targets: ENVO:01001177.

The publicly deposited workbook identifies plot pairs by block, management, actual sampling date and soil depth. In each of the three continuous-grass comparisons both measured concentrations were lower on arable plots.

## Findings

### F1: Highfield has paired measurements of topsoil carbon and nitrogen under long-term arable and grass management

minor / open / confirmed; issue key: highfield-arable-land-carbon.

The publicly deposited workbook identifies plot pairs by block, management, actual sampling date and soil depth. In each of the three continuous-grass comparisons both measured concentrations were lower on arable plots.

## Recommended Actions And Acceptance Checks

### ACT1

Add the block-matched 2008 Highfield concentrations and the two sampling dates to the arable-land record.

- Compare both concentration fields in the workbook with the corresponding rows in the archived CSV.
- Confirm treatment codes A and Gc, the actual sampling dates and the grass plot excluded from the block comparison under note 7.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/arable_land.yaml; Native identity and source attestation | supports | The arable treatment comprises plots brought into continuous arable cropping on former permanent grassland. The existing graph describes a separate tillage and nitrite oxidation experiment. |
| E2 | https://doi.org/10.23637/rrn1-HLAsoc4814-01; Blyth et al. (2023), Highfield Ley-arable experiment soil chemical properties, 1948–2014. Worksheets soil_data (rows 261, 265, 270, 272, 281 and 284), rotation_factor_data, fields_metadata and notes_data (notes 7 and 11). | supports | The 2008 records give organic carbon and total nitrogen concentrations for three blocks with paired continuous-arable and permanent-grass plots. The archive reports separate spring and autumn sampling dates. |

## Limits And Additional Notes

- Grass and arable land were sampled in different months of 2008. The comparison describes these management systems at this site without separating season from management.
- The values are concentrations by mass. Carbon stocks, annual losses and soil below 23 cm were outside this comparison. The block 3 grass plot had been ploughed accidentally.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T063358Z-highfield-arable-land-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Topsoil carbon and nitrogen under long-term arable cropping at Highfield
started_at: '2026-12-16T06:32:04.593364Z'
finished_at: '2026-12-16T06:33:58.750022Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked plot history, treatment definitions, sampling depth
    and dates, analytical methods and all six paired-site worksheet rows against the
    authors’ separate CSV deposit.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In three blocks of the Highfield experiment in 2008, topsoil from long-term
  arable plots had lower organic carbon and total nitrogen concentrations than topsoil
  from permanent grass in the same blocks. Grass was sampled in April and arable land
  in September.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/arable_land.yaml
    sha256: 2a91b3ddf9db80575dcf3bc16edbc217a7bc3814f0ecd40fba55ef3c4fd7a1f9
    role: target
  - path: reviews/structured/20261211T123654Z-arable-graphs-rebased/review.yaml
    sha256: 00cc5f14c2f6c3e05c605795dd388de9c6a73a6a0752c6122e77fc6f41bae903
    role: context
targets:
- target_id: ENVO:01001177
  label: arable land
  path: data/habitats/terrestrial/arable_land.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Authoritative study graph
scope:
  description: Long-term arable and permanent-grass plots on the silty clay loam of
    the Highfield experiment at Rothamsted, England. The measurements represent the
    upper 23 cm in three blocks in 2008.
  selection: The arable treatment comprises plots brought into continuous arable cropping
    on former permanent grassland. The existing graph describes a separate tillage
    and nitrite oxidation experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001177
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/arable_land.yaml
  locator: Native identity and source attestation
  summary: The arable treatment comprises plots brought into continuous arable cropping
    on former permanent grassland. The existing graph describes a separate tillage
    and nitrite oxidation experiment.
  snapshot_sha256: 2a91b3ddf9db80575dcf3bc16edbc217a7bc3814f0ecd40fba55ef3c4fd7a1f9
  accessed_at: '2026-12-16T06:33:58.750022Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.23637/rrn1-HLAsoc4814-01
  locator: Blyth et al. (2023), Highfield Ley-arable experiment soil chemical properties,
    1948–2014. Worksheets soil_data (rows 261, 265, 270, 272, 281 and 284), rotation_factor_data,
    fields_metadata and notes_data (notes 7 and 11).
  summary: The 2008 records give organic carbon and total nitrogen concentrations
    for three blocks with paired continuous-arable and permanent-grass plots. The
    archive reports separate spring and autumn sampling dates.
  snapshot_sha256: b7336d7bf0bf94d9f37c99e83838be3b8f24df895071d00f1cd75387c5d0f1a9
  accessed_at: '2026-12-16T06:33:58.750022Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/arable_land.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001177
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/highfield-arable-land-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001177
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/highfield-arable-land-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/highfield-arable-land-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001177
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Long-term land management and paired topsoil carbon and nitrogen concentrations
  outcome: supported
  summary: The publicly deposited workbook identifies plot pairs by block, management,
    actual sampling date and soil depth. In each of the three continuous-grass comparisons
    both measured concentrations were lower on arable plots.
  target_ids:
  - ENVO:01001177
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: highfield-arable-land-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Highfield has paired measurements of topsoil carbon and nitrogen under long-term
    arable and grass management
  description: The publicly deposited workbook identifies plot pairs by block, management,
    actual sampling date and soil depth. In each of the three continuous-grass comparisons
    both measured concentrations were lower on arable plots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:01001177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the block-matched 2008 Highfield concentrations and the two sampling
    dates to the arable-land record.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare both concentration fields in the workbook with the corresponding rows
    in the archived CSV.
  - Confirm treatment codes A and Gc, the actual sampling dates and the grass plot
    excluded from the block comparison under note 7.
  target_ids:
  - ENVO:01001177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Authoritative study graph
limitations:
- Grass and arable land were sampled in different months of 2008. The comparison describes
  these management systems at this site without separating season from management.
- The values are concentrations by mass. Carbon stocks, annual losses and soil below
  23 cm were outside this comparison. The block 3 grass plot had been ploughed accidentally.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123654Z-arable-graphs-rebased
  relationship: The earlier review established the arable-land identity and the scope
    of the tillage study. Here the comparison is the long-term cropping regime at
    Highfield.
```
