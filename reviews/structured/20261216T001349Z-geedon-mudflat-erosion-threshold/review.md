# In situ sediment erosion thresholds in shorebird-exclosure plots at Geedon Saltings

- Review: 20261216T001349Z-geedon-mudflat-erosion-threshold
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:11:38.288934Z
- Finished UTC: 2026-12-16T00:13:49.228708Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At one Colne Estuary mudflat, the mean erosion threshold after 45 days was approximately 3.0 N/m² in shorebird exclosures and 0.65 N/m² in open plots.

## Scope And Provenance

A replicated field comparison of netted and open plots supplies a direct erosion-threshold measurement for the tidal mudflat.

Selection: One canonical intertidal mudflat landform with a preexisting sediment redox graph.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000241 | data/habitats/aquatic/tidal_mudflat.yaml | generated | tidal mudflat |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Original closed schema | passed | True | ENVO:00000241 | The complete target passed. |
| Strict original record | passed | True | ENVO:00000241 | The original record passed. |
| Proposed overlay | passed | True | ENVO:00000241 | The original redox graph and the two new field entries passed overlay validation. |
| Strict owner projection | passed | True | ENVO:00000241 | Exactly one owner changed in the independent projection and the complete target passed strict validation. |

## Scientific And Domain Assessments

### Geedon upper intertidal mudflat

identity: supported. Targets: ENVO:00000241.

The plots were situated on an intertidal mudflat alongside Geedon Saltings, with directly measured surface properties.

### Critical erosion threshold in open and netted plots

graph: supported. Targets: ENVO:00000241.

At one Colne Estuary mudflat, the mean erosion threshold after 45 days was approximately 3.0 N/m² in shorebird exclosures and 0.65 N/m² in open plots.

### Operational endpoint and strengths of inference

evidence: supported. Targets: ENVO:00000241.

The two treatments had different threshold means at day 45. The endpoint was sampled in six plots per group with three readings in each. The treatment P value exceeded the corrected criterion. Grazing, walking and light effects were not individually assigned.

## Findings

### F1: In situ sediment erosion thresholds in shorebird-exclosure plots at Geedon Saltings

minor / open / confirmed; issue key: geedon-tidal-mudflat-field-erosion-threshold.

A replicated field comparison of netted and open plots supplies a direct erosion-threshold measurement for the tidal mudflat.

## Recommended Actions And Acceptance Checks

### A1

Append the Geedon mudflat comparison while preserving every earlier graph, edge, protein example, evidence entry and event.

- Check day, graphical means, units, within-plot sampling and the reported treatment P value against Figure 3C, Table 3 and the Methods.
- Force a target canary. Replay the independent append on the Skidaway revision and verify all earlier bytes and event order.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/tidal_mudflat.yaml; C384 target and existing sediment redox graph | supports | The exact ENVO tidal mudflat record has three source attestations with distinct count units and one earlier redox graph. |
| E2 | reviews/structured/20261014T044032Z-tidal_mudflat/review.yaml; October physical identity, provenance, synonym finding | supports | The open synonym-scope finding concerns the use of wetland as an exact synonym. The new field comparison is independent of that issue. |
| E3 | https://doi.org/10.3389/fmars.2020.00685; Booty et al. (2020), Study Site, Experiment Design, Figure 1 and Assessment of Possible Experimental Artifacts | supports | At Geedon Saltings, one mudflat had ten open and ten netted plots established on 20 January 2017. The netting reduced light by 9.9% in a subsequent test. The plaster-dissolution comparison was nonsignificant. |
| E4 | https://public-pages-files-2025.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2020.00685/pdf; Booty et al. (2020), Figures 3C, Table 3 and Statistical Analysis | supports | On 6 March the authors measured six plots per arm with three within-plot readings per plot. Figure 3C shows means of approximately 0.65 and 3.0 N/m² in open and exclusion plots respectively. Table 3 gives treatment F(1,10) = 8.44, P = 0.016, above the 0.01 criterion stated in the Methods. |

## Limits And Additional Notes

- The comparison describes critical erosion thresholds estimated with a cohesive strength meter in six plots per arm on one estuarine mudflat. Three readings per plot were subsamples. The study did not measure actual sediment loss from these plots.
- No pretreatment erosion threshold was measured. The two arms combined bird access and netting. A flow proxy showed no detectable difference (P = 0.322) and a later sunny-day test found 9.9% shading.
- The reported treatment P = 0.016 exceeds the 0.01 Bonferroni criterion stated in the Methods. The graphical means describe the observed day-45 comparison. No mechanism or effect outside the studied plots is inferred.
- The existing mudflat redox graph and the earlier synonym-scope finding are separate. The later Skidaway revision requires a separate replay of the independent append.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T001349Z-geedon-mudflat-erosion-threshold
kind: record
repository: CultureBotAI/HabitatMech
title: In situ sediment erosion thresholds in shorebird-exclosure plots at Geedon
  Saltings
started_at: '2026-12-16T00:11:38.288934Z'
finished_at: '2026-12-16T00:13:49.228708Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected original study and source-identity records,
    retained the earlier record context, and checked the proposed native projection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/tidal_mudflat.yaml
    sha256: 823e66ef6471b930b964aca7e5884de4b0816db10eaa999fd64497a489f08f4e
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/aquatic/tidal_mudflat.yaml
    sha256: 4f05684144334d7fa975c016f8103d81beb03ce53d3ac0bfb873c8415eab2219
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261014T044032Z-tidal_mudflat/review.yaml
    sha256: 2043b168445da5a349c64761006e2a28b814c92ca7faee96f15bda17e9b65a15
    role: context
targets:
- target_id: ENVO:00000241
  path: data/habitats/aquatic/tidal_mudflat.yaml
  kind: generated
  label: tidal mudflat
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tidal_mudflat.yaml
    role: Maintained tidal mudflat mechanism overlay
scope:
  description: A replicated field comparison of netted and open plots supplies a direct
    erosion-threshold measurement for the tidal mudflat.
  selection: One canonical intertidal mudflat landform with a preexisting sediment
    redox graph.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000241
summary: At one Colne Estuary mudflat, the mean erosion threshold after 45 days was
  approximately 3.0 N/m² in shorebird exclosures and 0.65 N/m² in open plots.
checks:
- check_id: C1
  name: Original closed schema
  command: just validate data/habitats/aquatic/tidal_mudflat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000241
  summary: The complete target passed.
- check_id: C2
  name: Strict original record
  command: just validate-strict data/habitats/aquatic/tidal_mudflat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000241
  summary: The original record passed.
- check_id: C3
  name: Proposed overlay
  command: just validate-causal .temp/geedon-mudflat-shorebird-exclusion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000241
  summary: The original redox graph and the two new field entries passed overlay validation.
- check_id: C4
  name: Strict owner projection
  command: just validate-strict .temp/geedon-mudflat-shorebird-exclusion/tidal_mudflat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000241
  summary: Exactly one owner changed in the independent projection and the complete
    target passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/tidal_mudflat.yaml
  locator: C384 target and existing sediment redox graph
  summary: The exact ENVO tidal mudflat record has three source attestations with
    distinct count units and one earlier redox graph.
  support: supports
  accessed_at: '2026-12-16T00:13:49.188410Z'
  snapshot_sha256: 4f05684144334d7fa975c016f8103d81beb03ce53d3ac0bfb873c8415eab2219
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261014T044032Z-tidal_mudflat/review.yaml
  locator: October physical identity, provenance, synonym finding
  summary: The open synonym-scope finding concerns the use of wetland as an exact
    synonym. The new field comparison is independent of that issue.
  support: supports
  accessed_at: '2026-12-16T00:13:49.188410Z'
  snapshot_sha256: 2043b168445da5a349c64761006e2a28b814c92ca7faee96f15bda17e9b65a15
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2020.00685
  locator: Booty et al. (2020), Study Site, Experiment Design, Figure 1 and Assessment
    of Possible Experimental Artifacts
  summary: At Geedon Saltings, one mudflat had ten open and ten netted plots established
    on 20 January 2017. The netting reduced light by 9.9% in a subsequent test. The
    plaster-dissolution comparison was nonsignificant.
  support: supports
  accessed_at: '2026-12-16T00:13:49.188410Z'
- evidence_id: E4
  kind: primary_source
  reference: https://public-pages-files-2025.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2020.00685/pdf
  locator: Booty et al. (2020), Figures 3C, Table 3 and Statistical Analysis
  summary: On 6 March the authors measured six plots per arm with three within-plot
    readings per plot. Figure 3C shows means of approximately 0.65 and 3.0 N/m² in
    open and exclusion plots respectively. Table 3 gives treatment F(1,10) = 8.44,
    P = 0.016, above the 0.01 criterion stated in the Methods.
  support: supports
  accessed_at: '2026-12-16T00:13:49.188410Z'
  snapshot_sha256: bfb529f8576dc0abd26723034dd27d5813913d3690f23e2ac0cc406edd564f1d
assessments:
- assessment_id: A1
  area: identity
  topic: Geedon upper intertidal mudflat
  outcome: supported
  target_ids:
  - ENVO:00000241
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The plots were situated on an intertidal mudflat alongside Geedon Saltings,
    with directly measured surface properties.
- assessment_id: A2
  area: graph
  topic: Critical erosion threshold in open and netted plots
  outcome: supported
  target_ids:
  - ENVO:00000241
  evidence_ids:
  - E3
  - E4
  summary: At one Colne Estuary mudflat, the mean erosion threshold after 45 days
    was approximately 3.0 N/m² in shorebird exclosures and 0.65 N/m² in open plots.
- assessment_id: A3
  area: evidence
  topic: Operational endpoint and strengths of inference
  outcome: supported
  target_ids:
  - ENVO:00000241
  evidence_ids:
  - E3
  - E4
  summary: The two treatments had different threshold means at day 45. The endpoint
    was sampled in six plots per group with three readings in each. The treatment
    P value exceeded the corrected criterion. Grazing, walking and light effects were
    not individually assigned.
findings:
- finding_id: F1
  issue_key: geedon-tidal-mudflat-field-erosion-threshold
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: In situ sediment erosion thresholds in shorebird-exclosure plots at Geedon
    Saltings
  description: A replicated field comparison of netted and open plots supplies a direct
    erosion-threshold measurement for the tidal mudflat.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00000241
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tidal_mudflat.yaml
    role: Maintained tidal mudflat mechanism overlay
actions:
- action_id: A1
  description: Append the Geedon mudflat comparison while preserving every earlier
    graph, edge, protein example, evidence entry and event.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000241
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tidal_mudflat.yaml
    role: Maintained tidal mudflat mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check day, graphical means, units, within-plot sampling and the reported treatment
    P value against Figure 3C, Table 3 and the Methods.
  - Force a target canary. Replay the independent append on the Skidaway revision
    and verify all earlier bytes and event order.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261014T044032Z-tidal_mudflat
  relationship: Preserves the open October synonym-scope finding.
limitations:
- The comparison describes critical erosion thresholds estimated with a cohesive strength
  meter in six plots per arm on one estuarine mudflat. Three readings per plot were
  subsamples. The study did not measure actual sediment loss from these plots.
- No pretreatment erosion threshold was measured. The two arms combined bird access
  and netting. A flow proxy showed no detectable difference (P = 0.322) and a later
  sunny-day test found 9.9% shading.
- The reported treatment P = 0.016 exceeds the 0.01 Bonferroni criterion stated in
  the Methods. The graphical means describe the observed day-45 comparison. No mechanism
  or effect outside the studied plots is inferred.
- The existing mudflat redox graph and the earlier synonym-scope finding are separate.
  The later Skidaway revision requires a separate replay of the independent append.
```
