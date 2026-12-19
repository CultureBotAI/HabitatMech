# Tillage and surface-soil microbial community profiles in the Boigneville arable plots

- Review: 20261219T203214Z-boigneville-arable-tillage-and-community-profiles
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T20:31:07.695073Z
- Finished UTC: 2026-12-19T20:32:14.452105Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The surface-soil profiles differed between NT and NN at 0.5, 4 and 11 months (one-way ANOSIM, P = 0.029 at each date). The pretreatment and 17-month contrasts were nonsignificant at the 0.05 threshold.

## Scope And Provenance

The same Boigneville field experiment and upper 5 cm of soil represented by the existing arable-land tillage graph.

Selection: The measured arable land at Boigneville provides the field context. The selected comparison is introducing tillage in historically untilled arable plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c523134314b982477cfbc501be702bb0256b6396.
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

### Surface-soil profiles of the targeted community after the introduction of tillage

evidence: supported. Targets: ENVO:01001177.

After 14 years of direct sowing, each of four original field plots was split into a newly tilled half (NT) and a continuously untilled half (NN). At each visit ten cores from the upper 5 cm were pooled within each treatment plot. The four historically tilled plots supplied a separate treatment pair. The surface-soil profiles differed between NT and NN at 0.5, 4 and 11 months (one-way ANOSIM, P = 0.029 at each date). The pretreatment and 17-month contrasts were nonsignificant at the 0.05 threshold.

## Findings

### F1: The tillage graph omits the time-resolved community structure result

minor / open / confirmed; issue key: boigneville-arable-tillage-and-community-profiles.

The existing graph represents the potential assay. Table 1 separately tests for a difference in the marker profiles of the targeted community at each visit.

## Recommended Actions And Acceptance Checks

### ACT1

Add the surface-soil community fingerprint comparison from Table 1 to the existing Boigneville tillage graph.

- Retain the two original Boigneville edges, the four historical field plot pairs and the independent potential-assay comparison.
- Record all five Table 1 results including both nonsignificant endpoints.
- Retain both neighboring studies and append one native curation event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:01001177; arable_land_attard2010_tillage_potential | supports | The existing graph provides the context and potential assay of NT versus NN. |
| E2 | DOI:10.1111/j.1462-2920.2009.02070.x; Table 1, p. 319, NT versus NN, upper 5 cm; Figure 4 | supports | The surface-soil profiles differed between NT and NN at 0.5, 4 and 11 months (one-way ANOSIM, P = 0.029 at each date). The pretreatment and 17-month contrasts were nonsignificant at the 0.05 threshold. |
| E3 | DOI:10.1111/j.1462-2920.2009.02070.x; Study site, treatments and soil sampling, p. 322; Figure 1, p. 317 | supports | After 14 years of direct sowing, each of four original field plots was split into a newly tilled half (NT) and a continuously untilled half (NN). At each visit ten cores from the upper 5 cm were pooled within each treatment plot. The four historically tilled plots supplied a separate treatment pair. The potential assay retained a treatment difference at month 17. |

## Limits And Additional Notes

- The marker fingerprints describe the structure of the targeted assemblage. They provide no absolute cell counts, species richness or direct field nitrite flux.
- The significance tests compare treatments separately on each sampling date. A nonsignificant month-17 result does not demonstrate that the profiles had become identical.
- Repeated visits and pooled cores do not increase the number of independently managed plots. The potential assay and the fingerprint comparison do not identify the organisms responsible for oxidation in the field.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T203214Z-boigneville-arable-tillage-and-community-profiles
kind: record
repository: CultureBotAI/HabitatMech
title: Tillage and surface-soil microbial community profiles in the Boigneville arable
  plots
started_at: '2026-12-19T20:31:07.695073Z'
finished_at: '2026-12-19T20:32:14.452105Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original printed table, Methods and figures. Cross-checked
    treatment, sampling units and significance against an independent original reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The surface-soil profiles differed between NT and NN at 0.5, 4 and 11 months
  (one-way ANOSIM, P = 0.029 at each date). The pretreatment and 17-month contrasts
  were nonsignificant at the 0.05 threshold.
source:
  git_revision: c523134314b982477cfbc501be702bb0256b6396
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/arable_land.yaml
    sha256: 8a3d939a7389902d9d7f210e5fb383207460c1a631f71585f36e6b4fe3e29a56
    role: target
  - path: reviews/structured/20261218T050918Z-woburn-arable-land-runoff-and-soil-loss/review.yaml
    sha256: 5bdccd15f3f5d6dcf903d1972636c8998cfe824cadbda93dde4162e6dc29243c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  description: The same Boigneville field experiment and upper 5 cm of soil represented
    by the existing arable-land tillage graph.
  selection: The measured arable land at Boigneville provides the field context. The
    selected comparison is introducing tillage in historically untilled arable plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001177
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:01001177
  locator: arable_land_attard2010_tillage_potential
  summary: The existing graph provides the context and potential assay of NT versus
    NN.
  snapshot_sha256: 8a3d939a7389902d9d7f210e5fb383207460c1a631f71585f36e6b4fe3e29a56
  accessed_at: '2026-12-19T20:32:14.452105Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/j.1462-2920.2009.02070.x
  locator: Table 1, p. 319, NT versus NN, upper 5 cm; Figure 4
  summary: The surface-soil profiles differed between NT and NN at 0.5, 4 and 11 months
    (one-way ANOSIM, P = 0.029 at each date). The pretreatment and 17-month contrasts
    were nonsignificant at the 0.05 threshold.
  snapshot_sha256: f1daed7316722032f46b1d37ef44004d5d2f9e830e1192a2d838d923fb727326
  accessed_at: '2026-12-19T20:32:14.452105Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/j.1462-2920.2009.02070.x
  locator: Study site, treatments and soil sampling, p. 322; Figure 1, p. 317
  summary: After 14 years of direct sowing, each of four original field plots was
    split into a newly tilled half (NT) and a continuously untilled half (NN). At
    each visit ten cores from the upper 5 cm were pooled within each treatment plot.
    The four historically tilled plots supplied a separate treatment pair. The potential
    assay retained a treatment difference at month 17.
  snapshot_sha256: f1daed7316722032f46b1d37ef44004d5d2f9e830e1192a2d838d923fb727326
  accessed_at: '2026-12-19T20:32:14.452105Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/boigneville-arable-tillage-and-community-profiles/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001177
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/boigneville-arable-tillage-and-community-profiles/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/boigneville-arable-tillage-and-community-profiles/projected.tsv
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
  topic: Surface-soil profiles of the targeted community after the introduction of
    tillage
  outcome: supported
  summary: After 14 years of direct sowing, each of four original field plots was
    split into a newly tilled half (NT) and a continuously untilled half (NN). At
    each visit ten cores from the upper 5 cm were pooled within each treatment plot.
    The four historically tilled plots supplied a separate treatment pair. The surface-soil
    profiles differed between NT and NN at 0.5, 4 and 11 months (one-way ANOSIM, P
    = 0.029 at each date). The pretreatment and 17-month contrasts were nonsignificant
    at the 0.05 threshold.
  target_ids:
  - ENVO:01001177
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: boigneville-arable-tillage-and-community-profiles
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The tillage graph omits the time-resolved community structure result
  description: The existing graph represents the potential assay. Table 1 separately
    tests for a difference in the marker profiles of the targeted community at each
    visit.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:01001177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the surface-soil community fingerprint comparison from Table 1
    to the existing Boigneville tillage graph.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the two original Boigneville edges, the four historical field plot pairs
    and the independent potential-assay comparison.
  - Record all five Table 1 results including both nonsignificant endpoints.
  - Retain both neighboring studies and append one native curation event.
  target_ids:
  - ENVO:01001177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Authoritative study graph
limitations:
- The marker fingerprints describe the structure of the targeted assemblage. They
  provide no absolute cell counts, species richness or direct field nitrite flux.
- The significance tests compare treatments separately on each sampling date. A nonsignificant
  month-17 result does not demonstrate that the profiles had become identical.
- Repeated visits and pooled cores do not increase the number of independently managed
  plots. The potential assay and the fingerprint comparison do not identify the organisms
  responsible for oxidation in the field.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T050918Z-woburn-arable-land-runoff-and-soil-loss
  relationship: follows_up
```
