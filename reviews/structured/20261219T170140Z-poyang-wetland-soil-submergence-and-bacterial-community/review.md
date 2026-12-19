# Bacterial community observations under water-level treatments in Poyang lakeshore soil

- Review: 20261219T170140Z-poyang-wetland-soil-submergence-and-bacterial-community
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T16:59:40.344310Z
- Finished UTC: 2026-12-19T17:01:40.300158Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The maintained graph describes day-14 chemical pools. Independent inspection of the published community profiles and their supplemental indices supports a separate comparison at day 21. The original day-0 profiles and the omnibus table constrain causal interpretation.

## Scope And Provenance

Extend the existing Poyang Lake planted-soil mesocosm comparison with the day-21 microbial community measurements.

Selection: Root-zone soil around Carex cinerascens in outdoor mesocosms near northwestern Poyang Lake during the dry season. Deep water is compared with the planted wet-soil control.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4e7b4f44482dd0984c4894e267e82f61440b16ad.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b449dc6329 | data/habitats/terrestrial/wetland_zone.yaml | generated | lakeshore wetland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |

## Scientific And Domain Assessments

### Observed root-zone bacterial communities after 21 days of submergence

evidence: concern. Targets: habitatmech:GOLD.b449dc6329.

Three planted buckets per assigned water depth contained homogenized soil and sedges from one site on northwestern Poyang Lake. Different points in a bucket and repeated visits to the same bucket are subsamples. The paper does not state random allocation or independent field-soil donors. The main text reports group dissimilarity on day 21. Figure 3a shows the bucket-level observations at both dates. The first two weighted-UniFrac axes explain 52.0% and 12.9%. Of three day-21 points per selected group, SP12 has three negative axis-1 scores and SP0 has two positive. The day-21 distributions overlap in axis-1 range. Table S2 pools an unspecified set of groups or times; two omnibus procedures reject at .05, whereas Adonis P=.066 does not. No SP12 versus SP0 day-specific test is reported in this table.

## Findings

### F1: The graph omits bacterial community profiles measured in the same mesocosm experiment

minor / open / confirmed; issue key: poyang-wetland-soil-submergence-and-bacterial-community.

The maintained graph describes day-14 chemical pools. Independent inspection of the published community profiles and their supplemental indices supports a separate comparison at day 21. The original day-0 profiles and the omnibus table constrain causal interpretation.

## Recommended Actions And Acceptance Checks

### ACT1

Preserve the day-14 chemical pools and add two day-21 community comparisons with their baseline and statistical limits.

- Retain the three earlier graph edges, the other soil graphs, source attestations and history.
- Report water depth, specimen identity, three independently sampled mesocosms per arm and pre-existing day-0 differences.
- Distinguish visual day-21 profiles and alpha diversity from omnibus statistics and predicted functions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/wetland_zone.yaml; lakeshore_hao2023_submergence_nitrogen_pools | supports | The maintained graph describes day-14 chemical pools. Independent inspection of the published community profiles and their supplemental indices supports a separate comparison at day 21. The original day-0 profiles and the omnibus table constrain causal interpretation. |
| E2 | PMID:36683844; Hao et al., Submergence Experiments, Results on microbial structure, Figure 3a and caption | supports | Three planted buckets per assigned water depth contained homogenized soil and sedges from one site on northwestern Poyang Lake. Different points in a bucket and repeated visits to the same bucket are subsamples. The paper does not state random allocation or independent field-soil donors. The main text reports group dissimilarity on day 21. Figure 3a shows the bucket-level observations at both dates. The first two weighted-UniFrac axes explain 52.0% and 12.9%. Of three day-21 points per selected group, SP12 has three negative axis-1 scores and SP0 has two positive. The day-21 distributions overlap in axis-1 range. Table S2 pools an unspecified set of groups or times; two omnibus procedures reject at .05, whereas Adonis P=.066 does not. No SP12 versus SP0 day-specific test is reported in this table. |
| E3 | DOI:10.1007/s13157-022-01656-1; Original supplement, Figure S5, Figure S6 and Table S2 | supports | Figure S5 plots median Shannon and Simpson values from the same buckets at two dates. The 12-cm group was already higher at day 0. Figure S5 supplies no pairwise significance marks. Neither a differential change in diversity nor a nitrogen transformation rate was measured by the comparison stored in this graph. |

## Limits And Additional Notes

- Three planted buckets per assigned water depth contained homogenized soil and sedges from one site on northwestern Poyang Lake. Different points in a bucket and repeated visits to the same bucket are subsamples. The paper does not state random allocation or independent field-soil donors.
- Figure S5 plots median Shannon and Simpson values from the same buckets at two dates. The 12-cm group was already higher at day 0. Figure S5 supplies no pairwise significance marks. Neither a differential change in diversity nor a nitrogen transformation rate was measured by the comparison stored in this graph.
- Table S2 has no date, pairwise contrast, permutation restrictions or sample counts. The P values in the table qualify the common significance claim in the main text.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T170140Z-poyang-wetland-soil-submergence-and-bacterial-community
kind: record
repository: CultureBotAI/HabitatMech
title: Bacterial community observations under water-level treatments in Poyang lakeshore
  soil
started_at: '2026-12-19T16:59:40.344310Z'
finished_at: '2026-12-19T17:01:40.300158Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the investigators’ primary XML and original Figure
    3a with the cell values in Table S2 and the plotted boxes in Figure S5. Verified
    original data-file identities against the existing source register.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The maintained graph describes day-14 chemical pools. Independent inspection
  of the published community profiles and their supplemental indices supports a separate
  comparison at day 21. The original day-0 profiles and the omnibus table constrain
  causal interpretation.
source:
  git_revision: 4e7b4f44482dd0984c4894e267e82f61440b16ad
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_zone.yaml
    sha256: 1ae86edbeb8d3620ecd59de67872e040ddf9e1a51d94dbe288ee23bcc1688f7e
    role: target
  - path: reviews/structured/20261219T020725Z-east-lake-poyang-shoal-soil-temperature-and-respiration/review.yaml
    sha256: 04f3443f67445ab577eb364673b15992e79a6b212318f2d93f06eaa4a6860608
    role: context
targets:
- target_id: habitatmech:GOLD.b449dc6329
  label: lakeshore wetland zone soil
  path: data/habitats/terrestrial/wetland_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
scope:
  description: Extend the existing Poyang Lake planted-soil mesocosm comparison with
    the day-21 microbial community measurements.
  selection: Root-zone soil around Carex cinerascens in outdoor mesocosms near northwestern
    Poyang Lake during the dry season. Deep water is compared with the planted wet-soil
    control.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b449dc6329
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/wetland_zone.yaml
  locator: lakeshore_hao2023_submergence_nitrogen_pools
  summary: The maintained graph describes day-14 chemical pools. Independent inspection
    of the published community profiles and their supplemental indices supports a
    separate comparison at day 21. The original day-0 profiles and the omnibus table
    constrain causal interpretation.
  snapshot_sha256: fed626688c0b097abb7f26e73448c62cfd80c2519e33bddf1b7b898900c1ea7e
  accessed_at: '2026-12-19T17:01:40.300158Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:36683844
  locator: Hao et al., Submergence Experiments, Results on microbial structure, Figure
    3a and caption
  summary: Three planted buckets per assigned water depth contained homogenized soil
    and sedges from one site on northwestern Poyang Lake. Different points in a bucket
    and repeated visits to the same bucket are subsamples. The paper does not state
    random allocation or independent field-soil donors. The main text reports group
    dissimilarity on day 21. Figure 3a shows the bucket-level observations at both
    dates. The first two weighted-UniFrac axes explain 52.0% and 12.9%. Of three day-21
    points per selected group, SP12 has three negative axis-1 scores and SP0 has two
    positive. The day-21 distributions overlap in axis-1 range. Table S2 pools an
    unspecified set of groups or times; two omnibus procedures reject at .05, whereas
    Adonis P=.066 does not. No SP12 versus SP0 day-specific test is reported in this
    table.
  snapshot_sha256: b246c7ded426d5d691ba664c9f5cb9ef8bff89a2eb2b930abd85706f6ccdc641
  accessed_at: '2026-12-19T17:01:40.300158Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s13157-022-01656-1
  locator: Original supplement, Figure S5, Figure S6 and Table S2
  summary: Figure S5 plots median Shannon and Simpson values from the same buckets
    at two dates. The 12-cm group was already higher at day 0. Figure S5 supplies
    no pairwise significance marks. Neither a differential change in diversity nor
    a nitrogen transformation rate was measured by the comparison stored in this graph.
  snapshot_sha256: 0f100c28599190665bbd891dac21695dd8358b585cba2f6a1f16b62b4fcea9d0
  accessed_at: '2026-12-19T17:01:40.300158Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/poyang-wetland-soil-submergence-and-bacterial-community/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/poyang-wetland-soil-submergence-and-bacterial-community/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/poyang-wetland-soil-submergence-and-bacterial-community/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Observed root-zone bacterial communities after 21 days of submergence
  outcome: concern
  summary: Three planted buckets per assigned water depth contained homogenized soil
    and sedges from one site on northwestern Poyang Lake. Different points in a bucket
    and repeated visits to the same bucket are subsamples. The paper does not state
    random allocation or independent field-soil donors. The main text reports group
    dissimilarity on day 21. Figure 3a shows the bucket-level observations at both
    dates. The first two weighted-UniFrac axes explain 52.0% and 12.9%. Of three day-21
    points per selected group, SP12 has three negative axis-1 scores and SP0 has two
    positive. The day-21 distributions overlap in axis-1 range. Table S2 pools an
    unspecified set of groups or times; two omnibus procedures reject at .05, whereas
    Adonis P=.066 does not. No SP12 versus SP0 day-specific test is reported in this
    table.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: poyang-wetland-soil-submergence-and-bacterial-community
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The graph omits bacterial community profiles measured in the same mesocosm
    experiment
  description: The maintained graph describes day-14 chemical pools. Independent inspection
    of the published community profiles and their supplemental indices supports a
    separate comparison at day 21. The original day-0 profiles and the omnibus table
    constrain causal interpretation.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Preserve the day-14 chemical pools and add two day-21 community comparisons
    with their baseline and statistical limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the three earlier graph edges, the other soil graphs, source attestations
    and history.
  - Report water depth, specimen identity, three independently sampled mesocosms per
    arm and pre-existing day-0 differences.
  - Distinguish visual day-21 profiles and alpha diversity from omnibus statistics
    and predicted functions.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
limitations:
- Three planted buckets per assigned water depth contained homogenized soil and sedges
  from one site on northwestern Poyang Lake. Different points in a bucket and repeated
  visits to the same bucket are subsamples. The paper does not state random allocation
  or independent field-soil donors.
- Figure S5 plots median Shannon and Simpson values from the same buckets at two dates.
  The 12-cm group was already higher at day 0. Figure S5 supplies no pairwise significance
  marks. Neither a differential change in diversity nor a nitrogen transformation
  rate was measured by the comparison stored in this graph.
- Table S2 has no date, pairwise contrast, permutation restrictions or sample counts.
  The P values in the table qualify the common significance claim in the main text.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T020725Z-east-lake-poyang-shoal-soil-temperature-and-respiration
  relationship: follows_up
```
