# Soil phosphorus transfer in tomato mycorrhizas

- Review: 20261215T230526Z-mycorrhizal-phosphate-tracer
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T23:03:45.115533Z
- Finished UTC: 2026-12-15T23:05:26.632730Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Tracer from soil accessible to hyphae and inaccessible to roots reached tomatoes colonized by either studied Glomus isolate. The estimated share of phosphorus supplied by the fungal route differed between isolates at five and six weeks.

## Scope And Provenance

The two tomato and Glomus combinations in the 2004 compartmented-pot study.

Selection: The BTO owner represents an association of fungal mycelium with a plant root. The experiment studies that association directly and traces a nutrient from soil to the host.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0000893 | data/habitats/host_associated/mycorrhiza.yaml | generated | mycorrhiza |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | BTO:0000893 | The native validation passed. |
| overlay | passed | True | BTO:0000893 | The native validation passed. |
| strict | passed | True | BTO:0000893 | The native validation passed. |

## Scientific And Domain Assessments

### Fungal transport of phosphorus from soil to tomato

evidence: supported. Targets: BTO:0000893.

The authors verified root colonization, monitored tracer transfer, measured total plant phosphorus and estimated each fungal pathway's contribution accounting for unequal hyphal length densities.

## Findings

### F1: The native mycorrhiza record has no graph for soil-to-plant nutrient transport

minor / open / confirmed; issue key: mycorrhizal-phosphate-tracer.

A growth-room tracer experiment directly compares tomato root associations with different fungi under a common pot design.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two tomato associations and their measured participation in phosphorus uptake.

- Distinguish fungal contribution from any increase in total phosphorus or growth.
- Report the corrected pathway percentages as estimates for weeks five and six.
- Keep the host cultivar and fungal isolates tied to the original experiment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/mycorrhiza.yaml; BTO definition, GOLD source and current graph coverage | supports | The native record represents the fungus–root association. |
| E2 | https://doi.org/10.1111/j.1469-8137.2004.01039.x; Plants and fungi, compartmented pots, Figures 5c to 7c and pathway contribution results | supports | The tracer measurements and hyphal density correction quantify contrasting fungal contributions to phosphorus uptake by tomato. |

## Limits And Additional Notes

- Hyphal density and tracer specific activity enter the estimates of proportional transfer.
- The results are specific to arbuscular associations in a low-phosphorus pot experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T230526Z-mycorrhizal-phosphate-tracer
kind: record
repository: CultureBotAI/HabitatMech
title: Soil phosphorus transfer in tomato mycorrhizas
started_at: '2026-12-15T23:03:45.115533Z'
finished_at: '2026-12-15T23:05:26.632730Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original 2004 article through Wiley TDM and the
    publisher web copy, comparing controls, fungal isolate labels and Figures 5c,
    6c and 7c.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Tracer from soil accessible to hyphae and inaccessible to roots reached tomatoes
  colonized by either studied Glomus isolate. The estimated share of phosphorus supplied
  by the fungal route differed between isolates at five and six weeks.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/mycorrhiza.yaml
    sha256: bcd085ff09d9ce1501815cf40e6c8b776509efa2acc48c48dd587db9573dec10
    role: target
targets:
- target_id: BTO:0000893
  label: mycorrhiza
  path: data/habitats/host_associated/mycorrhiza.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mycorrhiza.yaml
    role: Authoritative study graph
scope:
  description: The two tomato and Glomus combinations in the 2004 compartmented-pot
    study.
  selection: The BTO owner represents an association of fungal mycelium with a plant
    root. The experiment studies that association directly and traces a nutrient from
    soil to the host.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - BTO:0000893
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/mycorrhiza.yaml
  locator: BTO definition, GOLD source and current graph coverage
  summary: The native record represents the fungus–root association.
  snapshot_sha256: bcd085ff09d9ce1501815cf40e6c8b776509efa2acc48c48dd587db9573dec10
  accessed_at: '2026-12-15T23:05:26.632730Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1469-8137.2004.01039.x
  locator: Plants and fungi, compartmented pots, Figures 5c to 7c and pathway contribution
    results
  summary: The tracer measurements and hyphal density correction quantify contrasting
    fungal contributions to phosphorus uptake by tomato.
  snapshot_sha256: 9eb638af3ab6a838f36177908e1df3716021aca261dc4b13e19fe4f31c341fa3
  accessed_at: '2026-12-15T23:05:26.632730Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/mycorrhiza.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0000893
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/mycorrhizal-phosphate-tracer/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0000893
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/mycorrhizal-phosphate-tracer/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/mycorrhizal-phosphate-tracer/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0000893
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Fungal transport of phosphorus from soil to tomato
  outcome: supported
  summary: The authors verified root colonization, monitored tracer transfer, measured
    total plant phosphorus and estimated each fungal pathway's contribution accounting
    for unequal hyphal length densities.
  target_ids:
  - BTO:0000893
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: mycorrhizal-phosphate-tracer
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The native mycorrhiza record has no graph for soil-to-plant nutrient transport
  description: A growth-room tracer experiment directly compares tomato root associations
    with different fungi under a common pot design.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - BTO:0000893
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mycorrhiza.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two tomato associations and their measured participation in
    phosphorus uptake.
  finding_ids:
  - F1
  acceptance_checks:
  - Distinguish fungal contribution from any increase in total phosphorus or growth.
  - Report the corrected pathway percentages as estimates for weeks five and six.
  - Keep the host cultivar and fungal isolates tied to the original experiment.
  target_ids:
  - BTO:0000893
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mycorrhiza.yaml
    role: Authoritative study graph
limitations:
- Hyphal density and tracer specific activity enter the estimates of proportional
  transfer.
- The results are specific to arbuscular associations in a low-phosphorus pot experiment.
related_reviews: []
```
