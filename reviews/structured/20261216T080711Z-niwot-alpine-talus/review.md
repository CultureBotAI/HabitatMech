# Soil inorganic nitrogen and net mineralization across plant cover on an alpine talus slope

- Review: 20261216T080711Z-niwot-alpine-talus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T08:04:50.624613Z
- Finished UTC: 2026-12-16T08:07:11.483344Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bieber and colleagues sampled the top 5 cm of fine soil in surface pockets on a south-facing talus slope above Green Lake 4, Colorado. They selected sites at elevations of 3,625, 3,675 and 3,725 m in July 1996. On July 18, initial extractable inorganic N averaged 1.95 ± 0.31 mg N/kg in sparsely vegetated soil and 6.56 ± 0.66 mg N/kg in densely vegetated soil (mean ± SE, P &lt; 0.001). The pool is the sum of extracted ammonium-N and nitrate-N.

## Scope And Provenance

Bieber and colleagues sampled the top 5 cm of fine soil in surface pockets on a south-facing talus slope above Green Lake 4, Colorado. They selected sites at elevations of 3,625, 3,675 and 3,725 m in July 1996.

Selection: Two GOLD Alpine soil paths ground to ENVO:00005741. The path through Unclassified carries no frozen assertion, and the other path has one ORGANISM assertion. The Colorado soils are independent field samples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 635e37de672f97b50d8f1a65776f8458c6b019d1.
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

### Observed plant cover and nitrogen pools and field-core net mineralization in alpine talus soil

evidence: supported. Targets: ENVO:00005741.

The sparse sites had 5%, 15% and 3% plant cover in order of increasing elevation. The dense sites had 90%, 93% and 80%. Each elevation contributed one site per cover class. On July 18, initial extractable inorganic N averaged 1.95 ± 0.31 mg N/kg in sparsely vegetated soil and 6.56 ± 0.66 mg N/kg in densely vegetated soil (mean ± SE, P &lt; 0.001). The pool is the sum of extracted ammonium-N and nitrate-N. Net mineralization averaged 0.39 ± 0.04 mg N/kg/day in the sparse sites and 2.49 ± 0.28 mg N/kg/day in the dense sites (mean ± SE, P = 0.03). The rate was calculated from the change in extractable ammonium plus nitrate in soil, adding inorganic N caught by resin below each core and dividing by elapsed days.

## Findings

### F1: Natural cover gradients and field-core nitrogen mineralization on alpine talus soil lack a studied example

minor / open / confirmed; issue key: niwot-alpine-talus.

Bieber and colleagues sampled the top 5 cm of fine soil in surface pockets on a south-facing talus slope above Green Lake 4, Colorado. They selected sites at elevations of 3,625, 3,675 and 3,725 m in July 1996. The sparse sites had 5%, 15% and 3% plant cover in order of increasing elevation. The dense sites had 90%, 93% and 80%. Each elevation contributed one site per cover class.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured initial inorganic nitrogen pool and estimated net mineralization rate in sparse and dense patches of alpine talus soil.

- Check the two exact numerical contrasts, the actual cover percentages, the elevation range, the timing and the field-core nitrogen budget.
- Preserve the original meadow and summit studies, all prior events and the two source attestations.
- Compare all native paths and records, regenerate the chosen owner, and run the strict native, overlay and evidence checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/alpine_soil.yaml; Alpine-soil definition, two GOLD source attestations, soil parent and two existing graphs | supports | Two GOLD Alpine soil paths ground to ENVO:00005741. The path through Unclassified carries no frozen assertion, and the other path has one ORGANISM assertion. The Colorado soils are independent field samples. |
| E2 | reviews/structured/20261215T141014Z-swiss-alpine-soil-and-summit-field-survey/review.yaml; Swiss GLORIA survey, alpine soil graph and prior study distinction | supports | The earlier graph on the Zhong alpine-meadow warming experiment and the Swiss GLORIA summit survey document other sites and measurements. Both graphs and all earlier curation events are retained. |
| E3 | DOI:10.1080/00040851.1998.12002900; Bieber et al. 1998, Fig. 1, Table 1, Methods and Results, Figs. 2–3, pp. 267–269; curator readback of publisher original | supports | On July 18, initial extractable inorganic N averaged 1.95 ± 0.31 mg N/kg in sparsely vegetated soil and 6.56 ± 0.66 mg N/kg in densely vegetated soil (mean ± SE, P &lt; 0.001). The pool is the sum of extracted ammonium-N and nitrate-N. Net mineralization averaged 0.39 ± 0.04 mg N/kg/day in the sparse sites and 2.49 ± 0.28 mg N/kg/day in the dense sites (mean ± SE, P = 0.03). The rate was calculated from the change in extractable ammonium plus nitrate in soil, adding inorganic N caught by resin below each core and dividing by elapsed days. |
| E4 | data/raw/GOLD_MANIFEST.yaml; Manifest-matched frozen GOLD graph containing both native alpine soil paths | supports | Two GOLD Alpine soil paths ground to ENVO:00005741. The path through Unclassified carries no frozen assertion, and the other path has one ORGANISM assertion. The Colorado soils are independent field samples. |

## Limits And Additional Notes

- Plant cover and elevation were observed on one slope. The cores are subsamples within the sites. Differences between natural sites may also reflect soil depth, patch geometry or snow history. The rate describes the net inorganic-N budget of the field cores.
- The Methods label dense sites &gt;80% cover. The highest dense site is printed as 80% in Table 1.
- The abstract gives 0.27 mg N/kg/day for sparse-site net nitrification, while Results give 0.22 ± 0.04. Both graph endpoints concern other quantities.
- Two GOLD Alpine soil paths ground to ENVO:00005741. The path through Unclassified carries no frozen assertion, and the other path has one ORGANISM assertion. The Colorado soils are independent field samples.
- The earlier graph on the Zhong alpine-meadow warming experiment and the Swiss GLORIA summit survey document other sites and measurements. Both graphs and all earlier curation events are retained.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T080711Z-niwot-alpine-talus
kind: record
repository: CultureBotAI/HabitatMech
title: Soil inorganic nitrogen and net mineralization across plant cover on an alpine
  talus slope
started_at: '2026-12-16T08:04:50.624613Z'
finished_at: '2026-12-16T08:07:11.483344Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the primary publisher article and cross-checked
    the original table, reported concentration and net-rate means, field methods and
    inference with an independent reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Bieber and colleagues sampled the top 5 cm of fine soil in surface pockets
  on a south-facing talus slope above Green Lake 4, Colorado. They selected sites
  at elevations of 3,625, 3,675 and 3,725 m in July 1996. On July 18, initial extractable
  inorganic N averaged 1.95 ± 0.31 mg N/kg in sparsely vegetated soil and 6.56 ± 0.66
  mg N/kg in densely vegetated soil (mean ± SE, P < 0.001). The pool is the sum of
  extracted ammonium-N and nitrate-N.
source:
  git_revision: 635e37de672f97b50d8f1a65776f8458c6b019d1
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/alpine_soil.yaml
    sha256: df046310466f1e6009c306469b3cf16f5dedb72a405f9f5962652bed74e03ec9
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261215T141014Z-swiss-alpine-soil-and-summit-field-survey/review.yaml
    sha256: 6892363fcad9179af3f76e27fba55cb50210bc9281e4f89c4304f5bf6689a2a4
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
  description: Bieber and colleagues sampled the top 5 cm of fine soil in surface
    pockets on a south-facing talus slope above Green Lake 4, Colorado. They selected
    sites at elevations of 3,625, 3,675 and 3,725 m in July 1996.
  selection: Two GOLD Alpine soil paths ground to ENVO:00005741. The path through
    Unclassified carries no frozen assertion, and the other path has one ORGANISM
    assertion. The Colorado soils are independent field samples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005741
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/alpine_soil.yaml
  locator: Alpine-soil definition, two GOLD source attestations, soil parent and two
    existing graphs
  summary: Two GOLD Alpine soil paths ground to ENVO:00005741. The path through Unclassified
    carries no frozen assertion, and the other path has one ORGANISM assertion. The
    Colorado soils are independent field samples.
  snapshot_sha256: df046310466f1e6009c306469b3cf16f5dedb72a405f9f5962652bed74e03ec9
  accessed_at: '2026-12-16T08:07:11.483344Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261215T141014Z-swiss-alpine-soil-and-summit-field-survey/review.yaml
  locator: Swiss GLORIA survey, alpine soil graph and prior study distinction
  summary: The earlier graph on the Zhong alpine-meadow warming experiment and the
    Swiss GLORIA summit survey document other sites and measurements. Both graphs
    and all earlier curation events are retained.
  snapshot_sha256: 6892363fcad9179af3f76e27fba55cb50210bc9281e4f89c4304f5bf6689a2a4
  accessed_at: '2026-12-16T08:07:11.483344Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1080/00040851.1998.12002900
  locator: Bieber et al. 1998, Fig. 1, Table 1, Methods and Results, Figs. 2–3, pp.
    267–269; curator readback of publisher original
  summary: On July 18, initial extractable inorganic N averaged 1.95 ± 0.31 mg N/kg
    in sparsely vegetated soil and 6.56 ± 0.66 mg N/kg in densely vegetated soil (mean
    ± SE, P < 0.001). The pool is the sum of extracted ammonium-N and nitrate-N. Net
    mineralization averaged 0.39 ± 0.04 mg N/kg/day in the sparse sites and 2.49 ±
    0.28 mg N/kg/day in the dense sites (mean ± SE, P = 0.03). The rate was calculated
    from the change in extractable ammonium plus nitrate in soil, adding inorganic
    N caught by resin below each core and dividing by elapsed days.
  snapshot_sha256: 1973ad44b889a0491f02719efb5bf6b6b4751c8ef5d7be21514f43087c6b6ef4
  accessed_at: '2026-12-16T08:07:11.483344Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: data/raw/GOLD_MANIFEST.yaml
  locator: Manifest-matched frozen GOLD graph containing both native alpine soil paths
  summary: Two GOLD Alpine soil paths ground to ENVO:00005741. The path through Unclassified
    carries no frozen assertion, and the other path has one ORGANISM assertion. The
    Colorado soils are independent field samples.
  snapshot_sha256: 412d07e8cd6e3964f6a3ede584bb6a32c60d717846e031ea451a85224bc6ad83
  accessed_at: '2026-12-16T08:07:11.483344Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/niwot-alpine-talus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/niwot-alpine-talus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/niwot-alpine-talus/projected.tsv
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
  topic: Observed plant cover and nitrogen pools and field-core net mineralization
    in alpine talus soil
  outcome: supported
  summary: The sparse sites had 5%, 15% and 3% plant cover in order of increasing
    elevation. The dense sites had 90%, 93% and 80%. Each elevation contributed one
    site per cover class. On July 18, initial extractable inorganic N averaged 1.95
    ± 0.31 mg N/kg in sparsely vegetated soil and 6.56 ± 0.66 mg N/kg in densely vegetated
    soil (mean ± SE, P < 0.001). The pool is the sum of extracted ammonium-N and nitrate-N.
    Net mineralization averaged 0.39 ± 0.04 mg N/kg/day in the sparse sites and 2.49
    ± 0.28 mg N/kg/day in the dense sites (mean ± SE, P = 0.03). The rate was calculated
    from the change in extractable ammonium plus nitrate in soil, adding inorganic
    N caught by resin below each core and dividing by elapsed days.
  target_ids:
  - ENVO:00005741
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: niwot-alpine-talus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Natural cover gradients and field-core nitrogen mineralization on alpine
    talus soil lack a studied example
  description: Bieber and colleagues sampled the top 5 cm of fine soil in surface
    pockets on a south-facing talus slope above Green Lake 4, Colorado. They selected
    sites at elevations of 3,625, 3,675 and 3,725 m in July 1996. The sparse sites
    had 5%, 15% and 3% plant cover in order of increasing elevation. The dense sites
    had 90%, 93% and 80%. Each elevation contributed one site per cover class.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured initial inorganic nitrogen pool and estimated net
    mineralization rate in sparse and dense patches of alpine talus soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the two exact numerical contrasts, the actual cover percentages, the elevation
    range, the timing and the field-core nitrogen budget.
  - Preserve the original meadow and summit studies, all prior events and the two
    source attestations.
  - Compare all native paths and records, regenerate the chosen owner, and run the
    strict native, overlay and evidence checks.
  target_ids:
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
limitations:
- Plant cover and elevation were observed on one slope. The cores are subsamples within
  the sites. Differences between natural sites may also reflect soil depth, patch
  geometry or snow history. The rate describes the net inorganic-N budget of the field
  cores.
- The Methods label dense sites >80% cover. The highest dense site is printed as 80%
  in Table 1.
- The abstract gives 0.27 mg N/kg/day for sparse-site net nitrification, while Results
  give 0.22 ± 0.04. Both graph endpoints concern other quantities.
- Two GOLD Alpine soil paths ground to ENVO:00005741. The path through Unclassified
  carries no frozen assertion, and the other path has one ORGANISM assertion. The
  Colorado soils are independent field samples.
- The earlier graph on the Zhong alpine-meadow warming experiment and the Swiss GLORIA
  summit survey document other sites and measurements. Both graphs and all earlier
  curation events are retained.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T141014Z-swiss-alpine-soil-and-summit-field-survey
  relationship: The Swiss summit example is a separate soil chemistry and community
    survey.
```
