# Field measurements of CO₂ efflux at an exposed boreal forest E horizon

- Review: 20261215T213935Z-hyytiala-boreal-e-horizon-efflux
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:38:04.980744Z
- Finished UTC: 2026-12-15T21:39:35.872714Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing Swedish culture evidence documents isolate provenance and recovered siderophores. The Finnish field trial measured a separate physical outcome at an exposed E horizon of a boreal podzol.

## Scope And Provenance

One southern Finland clear-cut on a haplic podzol, with paired site-preparation positions in eight blocks.

Selection: A boreal Scots pine–Norway spruce stand at 61°48′N, 24°19′E, southern Finland, on a sandy haplic podzol. The investigators removed the overlying O horizon to expose the E horizon after clear-cutting the stand in February 1998.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7bbfe1f8d2 | data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml | generated | boreal forest soil E horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |

## Scientific And Domain Assessments

### Chamber efflux at exposed eluvial and parent-material surfaces in a boreal forest soil

evidence: supported. Targets: habitatmech:GOLD.7bbfe1f8d2.

Table 4, p. 206: mean ± SE 0.19 ± 0.02 at E and 0.13 ± 0.02 g CO₂ m⁻² h⁻¹ at C across the sampled periods. All eight blocks were measured on two occasions in 1998 and three apiece in 1999 and 2000. Adjacent Table 3 compares site preparations individually to uncut forest.

## Findings

### F1: The boreal E-horizon record lacks a measured field comparison at its surface

minor / open / confirmed; issue key: hyytiala-boreal-e-horizon-efflux.

The established culture assays concern selected isolates. The Finland study directly identifies the exposed E surface and reports chamber measurements alongside a different exposure in the same blocks.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Finnish exposed E- and C-surface CO₂ efflux comparison while preserving the existing E-horizon isolate assays.

- Verify boreal haplic podzol, horizon removal and collar positions against the site description and Figures 1–2.
- Read mean, SE and CO₂ flux units from the original Table 4. Confirm the two-versus-three sampling schedule and the separate Table 3 reference.
- Verify preservation of the defined boreal E horizon, old source rows, exclusions, historical graph and event bytes, exact one-record native projection, forced canary and strict validation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml; Definition, GOLD path node 6030, parent, existing graph and events | supports | This reviewed material is the eluvial mineral horizon in a boreal forest. Its strict parent is a soil horizon, and the ecological setting and exact source synonym remain attached. |
| E2 | reviews/structured/20261211T030530Z-boreal-eo-horizons-applied-isolates/review.yaml; Assessment of E- and O-horizon isolate provenance and products | supports | The Swedish E-horizon graph records the recovery of selected products from selected isolate cultures. No whole-soil chemical flux is established by that study. |
| E3 | https://doi.org/10.60910/arqp-rv4t; Site and Methods, pp. 200–203 and Figures 1–2 | supports | A boreal Scots pine–Norway spruce stand at 61°48′N, 24°19′E, southern Finland, on a sandy haplic podzol. The investigators removed the overlying O horizon to expose the E horizon after clear-cutting the stand in February 1998. Eight 10 × 15 m blocks on one clear-cut contained four preparations each, with one collar per preparation per block. The two selected preparations exposed E by removing O and exposed C at the excavated pit. Position and excavation depth accompany the exposure. The paper reports no randomized assignment of these positions. |
| E4 | https://doi.org/10.60910/arqp-rv4t; Tables 3–4 and Results, p. 206 | supports | Table 4, p. 206: mean ± SE 0.19 ± 0.02 at E and 0.13 ± 0.02 g CO₂ m⁻² h⁻¹ at C across the sampled periods. All eight blocks were measured on two occasions in 1998 and three apiece in 1999 and 2000. Adjacent Table 3 compares site preparations individually to uncut forest. Chambers measure CO₂ emerging from the remaining profile, including any root contribution. The result neither partitions respiration by horizon or organism nor estimates a full-year budget. The named E-versus-C comparison has no reported pairwise significance test. |

## Limits And Additional Notes

- Chambers measure CO₂ emerging from the remaining profile, including any root contribution. The result neither partitions respiration by horizon or organism nor estimates a full-year budget. The named E-versus-C comparison has no reported pairwise significance test.
- The three residue-removed long-term collars and the four adjacent-forest collars were separate from the two preparations compared here. Eight blocks belong to one harvested stand.
- No individual microbes or GOLD samples were matched to this site. The two published culture products in the existing graph retain their original assay scope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T213935Z-hyytiala-boreal-e-horizon-efflux
kind: record
repository: CultureBotAI/HabitatMech
title: Field measurements of CO₂ efflux at an exposed boreal forest E horizon
started_at: '2026-12-15T21:38:04.980744Z'
finished_at: '2026-12-15T21:39:35.872714Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study, examined the plot and treatment diagrams,
    and checked Table 4 in the publication facsimile. A second reader independently
    checked treatment units, design, fluxes and inference limits.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The existing Swedish culture evidence documents isolate provenance and recovered
  siderophores. The Finnish field trial measured a separate physical outcome at an
  exposed E horizon of a boreal podzol.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
    sha256: 7980cff0cbea3a9e28a163dc3571647ca95ca0591edbd8e7374cdbb74537e762
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T030530Z-boreal-eo-horizons-applied-isolates/review.yaml
    sha256: a34a22fb99094242326d2fe23aa4c94ccc25e6869ac7976323407d642a6d0e59
    role: context
targets:
- target_id: habitatmech:GOLD.7bbfe1f8d2
  label: boreal forest soil E horizon
  path: data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
scope:
  description: One southern Finland clear-cut on a haplic podzol, with paired site-preparation
    positions in eight blocks.
  selection: A boreal Scots pine–Norway spruce stand at 61°48′N, 24°19′E, southern
    Finland, on a sandy haplic podzol. The investigators removed the overlying O horizon
    to expose the E horizon after clear-cutting the stand in February 1998.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
  locator: Definition, GOLD path node 6030, parent, existing graph and events
  summary: This reviewed material is the eluvial mineral horizon in a boreal forest.
    Its strict parent is a soil horizon, and the ecological setting and exact source
    synonym remain attached.
  snapshot_sha256: 7980cff0cbea3a9e28a163dc3571647ca95ca0591edbd8e7374cdbb74537e762
  accessed_at: '2026-12-15T21:39:35.872714Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261211T030530Z-boreal-eo-horizons-applied-isolates/review.yaml
  locator: Assessment of E- and O-horizon isolate provenance and products
  summary: The Swedish E-horizon graph records the recovery of selected products from
    selected isolate cultures. No whole-soil chemical flux is established by that
    study.
  snapshot_sha256: a34a22fb99094242326d2fe23aa4c94ccc25e6869ac7976323407d642a6d0e59
  accessed_at: '2026-12-15T21:39:35.872714Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.60910/arqp-rv4t
  locator: Site and Methods, pp. 200–203 and Figures 1–2
  summary: A boreal Scots pine–Norway spruce stand at 61°48′N, 24°19′E, southern Finland,
    on a sandy haplic podzol. The investigators removed the overlying O horizon to
    expose the E horizon after clear-cutting the stand in February 1998. Eight 10
    × 15 m blocks on one clear-cut contained four preparations each, with one collar
    per preparation per block. The two selected preparations exposed E by removing
    O and exposed C at the excavated pit. Position and excavation depth accompany
    the exposure. The paper reports no randomized assignment of these positions.
  snapshot_sha256: 59cb42a0af916bd1f086c8ce49027a84a03c168f1ac38ef85161075888dc3d57
  accessed_at: '2026-12-15T21:39:35.872714Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.60910/arqp-rv4t
  locator: Tables 3–4 and Results, p. 206
  summary: 'Table 4, p. 206: mean ± SE 0.19 ± 0.02 at E and 0.13 ± 0.02 g CO₂ m⁻²
    h⁻¹ at C across the sampled periods. All eight blocks were measured on two occasions
    in 1998 and three apiece in 1999 and 2000. Adjacent Table 3 compares site preparations
    individually to uncut forest. Chambers measure CO₂ emerging from the remaining
    profile, including any root contribution. The result neither partitions respiration
    by horizon or organism nor estimates a full-year budget. The named E-versus-C
    comparison has no reported pairwise significance test.'
  snapshot_sha256: 59cb42a0af916bd1f086c8ce49027a84a03c168f1ac38ef85161075888dc3d57
  accessed_at: '2026-12-15T21:39:35.872714Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/hyytiala-boreal-e-horizon-efflux/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/hyytiala-boreal-e-horizon-efflux/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/hyytiala-boreal-e-horizon-efflux/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Chamber efflux at exposed eluvial and parent-material surfaces in a boreal
    forest soil
  outcome: supported
  summary: 'Table 4, p. 206: mean ± SE 0.19 ± 0.02 at E and 0.13 ± 0.02 g CO₂ m⁻²
    h⁻¹ at C across the sampled periods. All eight blocks were measured on two occasions
    in 1998 and three apiece in 1999 and 2000. Adjacent Table 3 compares site preparations
    individually to uncut forest.'
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: hyytiala-boreal-e-horizon-efflux
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The boreal E-horizon record lacks a measured field comparison at its surface
  description: The established culture assays concern selected isolates. The Finland
    study directly identifies the exposed E surface and reports chamber measurements
    alongside a different exposure in the same blocks.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Finnish exposed E- and C-surface CO₂ efflux comparison while
    preserving the existing E-horizon isolate assays.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify boreal haplic podzol, horizon removal and collar positions against the
    site description and Figures 1–2.
  - Read mean, SE and CO₂ flux units from the original Table 4. Confirm the two-versus-three
    sampling schedule and the separate Table 3 reference.
  - Verify preservation of the defined boreal E horizon, old source rows, exclusions,
    historical graph and event bytes, exact one-record native projection, forced canary
    and strict validation.
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
limitations:
- Chambers measure CO₂ emerging from the remaining profile, including any root contribution.
  The result neither partitions respiration by horizon or organism nor estimates a
  full-year budget. The named E-versus-C comparison has no reported pairwise significance
  test.
- The three residue-removed long-term collars and the four adjacent-forest collars
  were separate from the two preparations compared here. Eight blocks belong to one
  harvested stand.
- No individual microbes or GOLD samples were matched to this site. The two published
  culture products in the existing graph retain their original assay scope.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T030530Z-boreal-eo-horizons-applied-isolates
  relationship: The earlier review checked the Swedish origin of the selected isolates
    and distinguished culture products from in-situ soil processes. The Finnish field
    measurements add a separate environmental comparison.
```
