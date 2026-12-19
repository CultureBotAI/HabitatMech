# Review substrate use in mature and sieved commercial compost

- Review: 20261219T071022Z-flanders-commercial-compost-sieving-and-functional-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T07:08:07.878150Z
- Finished UTC: 2026-12-19T07:10:22.331977Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Five batches supplied mature and sieved material. Mean optical response increased in four batches and decreased in one. The within-batch comparisons detected no significant treatment differences in activity or functional Shannon diversity.

## Scope And Provenance

Evaluate the functional processing comparison in the five Flanders commercial compost batches.

Selection: Five batches of plant-waste compost came from five commercial facilities. The sieved coarse fraction and mature comparator share a source batch in every comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0dd69ef0c95d9021650b9b9bde910e4a6b0e32c0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f9bc260cd7 | data/habitats/engineered/commercial_compost.yaml | generated | commercial compost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f9bc260cd7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f9bc260cd7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f9bc260cd7 | The native validation passed. |

## Scientific And Domain Assessments

### Within-batch physical sieving, mean substrate-use activity, functional diversity and profile

evidence: supported. Targets: habitatmech:GOLD.f9bc260cd7.

One portion per batch and treatment supplied three assay repeats. Descriptive directions in Figure 9, technical uncertainty and the reported treatment nulls belong to the functional data. The earlier sequencing results have separate endpoints.

## Findings

### F1: The Flanders graph ends before the matched commercial-compost sieving comparison

minor / open / confirmed; issue key: flanders-commercial-compost-sieving-and-functional-response.

The existing Flanders graph contains five edges on batch origin, maturation, marker diversity and fungal composition. The same batches subsequently supplied a physically sieved fraction and a corresponding mature sample for a measured substrate-use comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the Flanders graph with the subsequent matched sieving comparison, measured substrate-use activity and diversity, and the reported profile null.

- Preserve all three graph IDs, previous nodes and edges, and earlier events.
- Verify five source batches, one sample per batch and treatment, and three technical replicates.
- Separate observed day-seven functional measures from marker diversity and from the multivariate profile test.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.f9bc260cd7; GOLD commercial compost material and existing Flanders study | supports | The record includes commercially produced mixed plant compost. The five batches were collected from five commercial facilities and the existing Flanders graph describes their earlier maturation. |
| E2 | DOI:10.3389/fmicb.2021.643679; Methods, Dataset and Treatments, Fig. 1 and statistical analysis | supports | Pot et al. took one batch from each of five commercial facilities in Flanders. Each mature batch was sampled before subdivision into blended, acidified and sieved portions. The sieve retained the coarser material in each batch. One processed sample per batch and treatment supplied three technical replicates for the carbon-use assay. |
| E3 | DOI:10.3389/fmicb.2021.643679; Printed page 15, Fig. 9, upper and lower panels, and Methods | supports | Figure 9 shows the mean day-seven average well color development (AWCD), a blank-corrected optical-density measure at 590 nm. For the mature and sieved samples in batches 1–5 the approximate means were 0.55 and 0.42, 0.81 and 1.17, 0.67 and 0.81, 0.10 and 0.62, and 0.32 and 1.13, respectively. The authors reported no significant processing effect on activity in their within-batch Kruskal–Wallis analyses using mature material as the reference. Error bars show standard errors from the technical replicates. The functional Shannon index in Figure 9 uses the distribution of day-seven optical responses across assay substrates. Approximate mature and sieved index values were 2.45 and near zero in batch 1, and 1.16 and 2.85 in batch 4. The authors detected no significant treatment effect on functional diversity in the within-batch analyses. The separate Shannon indices in Figures 4 and 8 describe bacterial or fungal marker profiles. |
| E4 | DOI:10.3389/fmicb.2021.643679; Original Results under Treatment Effects, Microbial Activity, reporting the analysis illustrated by Supplementary Fig. 6 | supports | In the treatment Results, the authors report no significant shift in relative carbon-use profiles with sieving, blending or acidification in the within-batch PERMANOVA. Supplementary Figure 6 is identified as a principal component display of those profiles. A sieving-specific P value and an equivalence bound are unavailable in this result. |

## Limits And Additional Notes

- Each facility contributed one compost batch. The comparison pairs materials by source batch. Technical replicates characterize assay variability within a sampled portion. The study reports within-batch tests and supplies no across-facility paired sieving test.
- Figure 9 reports day-seven substrate-use assay responses and their standard errors. Succession of the whole compost, bulk decomposition rate, and community cell counts were outside this endpoint.
- The multivariate null is described in the primary Results and attributed to Supplementary Figure 6. The separate supplementary graphic was not available in the locally archived source pair. The reported tests have no stated equivalence margin.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T071022Z-flanders-commercial-compost-sieving-and-functional-response
kind: record
repository: CultureBotAI/HabitatMech
title: Review substrate use in mature and sieved commercial compost
started_at: '2026-12-19T07:08:07.878150Z'
finished_at: '2026-12-19T07:10:22.331977Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the complete native graphs with the original published
    Methods, processing Results and Fig. 9. Independently read the paired plot markers
    and checked their direction with an additional reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Five batches supplied mature and sieved material. Mean optical response increased
  in four batches and decreased in one. The within-batch comparisons detected no significant
  treatment differences in activity or functional Shannon diversity.
source:
  git_revision: 0dd69ef0c95d9021650b9b9bde910e4a6b0e32c0
  state: git_commit
  inputs:
  - path: curation/causal_graphs/commercial_compost.yaml
    sha256: ed9307600c44bfe8f85f306aa4a04325fdbfeebe3e02422a5d21a05cf0e48405
    role: context
  - path: data/habitats/engineered/commercial_compost.yaml
    sha256: 741cf177496a80ef9289c62d7cab406f0285c7243d043c10644b40c322722211
    role: target
  - path: reviews/structured/20261219T041444Z-flanders-commercial-compost-maturation-assays/review.yaml
    sha256: 5e41d7378a4b61f9584c8763b2994869cbd9c6726e16d426490e3f19f9d1a859
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.f9bc260cd7
  label: commercial compost
  path: data/habitats/engineered/commercial_compost.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/commercial_compost.yaml
    role: Authoritative study graph
scope:
  description: Evaluate the functional processing comparison in the five Flanders
    commercial compost batches.
  selection: Five batches of plant-waste compost came from five commercial facilities.
    The sieved coarse fraction and mature comparator share a source batch in every
    comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f9bc260cd7
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.f9bc260cd7
  locator: GOLD commercial compost material and existing Flanders study
  summary: The record includes commercially produced mixed plant compost. The five
    batches were collected from five commercial facilities and the existing Flanders
    graph describes their earlier maturation.
  snapshot_sha256: 741cf177496a80ef9289c62d7cab406f0285c7243d043c10644b40c322722211
  accessed_at: '2026-12-19T07:10:22.331977Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3389/fmicb.2021.643679
  locator: Methods, Dataset and Treatments, Fig. 1 and statistical analysis
  summary: Pot et al. took one batch from each of five commercial facilities in Flanders.
    Each mature batch was sampled before subdivision into blended, acidified and sieved
    portions. The sieve retained the coarser material in each batch. One processed
    sample per batch and treatment supplied three technical replicates for the carbon-use
    assay.
  snapshot_sha256: ec9b528e975ad2e015b1e803ad26180ac94295f41eda7d908cde0e5da7d88767
  accessed_at: '2026-12-19T07:10:22.331977Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3389/fmicb.2021.643679
  locator: Printed page 15, Fig. 9, upper and lower panels, and Methods
  summary: Figure 9 shows the mean day-seven average well color development (AWCD),
    a blank-corrected optical-density measure at 590 nm. For the mature and sieved
    samples in batches 1–5 the approximate means were 0.55 and 0.42, 0.81 and 1.17,
    0.67 and 0.81, 0.10 and 0.62, and 0.32 and 1.13, respectively. The authors reported
    no significant processing effect on activity in their within-batch Kruskal–Wallis
    analyses using mature material as the reference. Error bars show standard errors
    from the technical replicates. The functional Shannon index in Figure 9 uses the
    distribution of day-seven optical responses across assay substrates. Approximate
    mature and sieved index values were 2.45 and near zero in batch 1, and 1.16 and
    2.85 in batch 4. The authors detected no significant treatment effect on functional
    diversity in the within-batch analyses. The separate Shannon indices in Figures
    4 and 8 describe bacterial or fungal marker profiles.
  snapshot_sha256: 40316b9778acf0721aced1a4c223cd955de8255b115fee7191d650853adb7da9
  accessed_at: '2026-12-19T07:10:22.331977Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.3389/fmicb.2021.643679
  locator: Original Results under Treatment Effects, Microbial Activity, reporting
    the analysis illustrated by Supplementary Fig. 6
  summary: In the treatment Results, the authors report no significant shift in relative
    carbon-use profiles with sieving, blending or acidification in the within-batch
    PERMANOVA. Supplementary Figure 6 is identified as a principal component display
    of those profiles. A sieving-specific P value and an equivalence bound are unavailable
    in this result.
  snapshot_sha256: ec9b528e975ad2e015b1e803ad26180ac94295f41eda7d908cde0e5da7d88767
  accessed_at: '2026-12-19T07:10:22.331977Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/commercial_compost.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/flanders-commercial-compost-sieving-and-functional-response/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/flanders-commercial-compost-sieving-and-functional-response/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/flanders-commercial-compost-sieving-and-functional-response/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Within-batch physical sieving, mean substrate-use activity, functional diversity
    and profile
  outcome: supported
  summary: One portion per batch and treatment supplied three assay repeats. Descriptive
    directions in Figure 9, technical uncertainty and the reported treatment nulls
    belong to the functional data. The earlier sequencing results have separate endpoints.
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: flanders-commercial-compost-sieving-and-functional-response
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The Flanders graph ends before the matched commercial-compost sieving comparison
  description: The existing Flanders graph contains five edges on batch origin, maturation,
    marker diversity and fungal composition. The same batches subsequently supplied
    a physically sieved fraction and a corresponding mature sample for a measured
    substrate-use comparison.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/commercial_compost.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the Flanders graph with the subsequent matched sieving comparison,
    measured substrate-use activity and diversity, and the reported profile null.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all three graph IDs, previous nodes and edges, and earlier events.
  - Verify five source batches, one sample per batch and treatment, and three technical
    replicates.
  - Separate observed day-seven functional measures from marker diversity and from
    the multivariate profile test.
  target_ids:
  - habitatmech:GOLD.f9bc260cd7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/commercial_compost.yaml
    role: Authoritative study graph
limitations:
- Each facility contributed one compost batch. The comparison pairs materials by source
  batch. Technical replicates characterize assay variability within a sampled portion.
  The study reports within-batch tests and supplies no across-facility paired sieving
  test.
- Figure 9 reports day-seven substrate-use assay responses and their standard errors.
  Succession of the whole compost, bulk decomposition rate, and community cell counts
  were outside this endpoint.
- The multivariate null is described in the primary Results and attributed to Supplementary
  Figure 6. The separate supplementary graphic was not available in the locally archived
  source pair. The reported tests have no stated equivalence margin.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T041444Z-flanders-commercial-compost-maturation-assays
  relationship: The preceding review established the five commercial batches and their
    marker-diversity results during maturation. The subsequent within-batch sieving
    comparison uses community substrate-use assays.
```
