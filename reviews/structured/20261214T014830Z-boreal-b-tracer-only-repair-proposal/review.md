# Boreal B horizon: retain supported tracer effects and retire an unrepresented biomass endpoint

- Review: 20261214T014830Z-boreal-b-tracer-only-repair-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-14T01:46:09Z
- Finished UTC: 2026-12-14T01:48:30Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A narrower four-node, three-edge candidate retains the two observed carbon-13 pool treatment responses and removes the mis-typed mycelial-mass endpoint. One minor finding stays open pending native application and acceptance.

## Scope And Provenance

Current boreal B-horizon graph and all record components for preservation; selective primary-source reappraisal of the retained tracer edges and explicit retirement of the unresolved biomass representation.

Selection: Exact GOLD.fd21f91e1f owner and the existing mycelial-mass node-type finding.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2df8c288b3e8f44b9980a2d033fbfe3a77028c09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fd21f91e1f | data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml | generated | boreal forest soil B horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private overlay validation | passed | True | habitatmech:GOLD.fd21f91e1f | Actual session 34262, exit 0; complete log read and hashed in the proof. |
| Private full-corpus projection | passed | True | habitatmech:GOLD.fd21f91e1f | Actual session 91308, exit 0 at cf64cba; only review additions separate it from this source commit. No maintained record or event was written. |
| Actual application and acceptance | unavailable | True | habitatmech:GOLD.fd21f91e1f | Native event/history, forced canary, full regeneration, site and acceptance of this repair remain pending. |

## Scientific And Domain Assessments

### Retained tracer treatment responses

graph: supported. Targets: habitatmech:GOLD.fd21f91e1f.

HOM versus MOM changes the complete profile, including O and B soil masses. Reported treatment differences support two parallel measured carbon-13 pools after plant labelling. They do not isolate fungal versus root contributions, nutrient-specific effects or a growth rate.

### Retirement of a native representation mismatch

graph: concern. Targets: habitatmech:GOLD.fd21f91e1f.

The current STATE node remains incorrect for reported mg per soil layer. Retiring it avoids inventing a substitute measurement. The existing finding remains open until the candidate is applied and checked.

### Bounded projection and preservation

completeness: supported. Targets: habitatmech:GOLD.fd21f91e1f.

Private generation changes only the target graph, preserving 3,217 other complete concepts and the target identity, parents, source attestation and earlier history. This is not whole-corpus scientific completion.

## Findings

### F1: Reported mycelial biomass does not denote a cellular steady state

minor / open / confirmed; issue key: boreal-b-horizon-mycelial-mass-state-type.

The maintained mycelial-mass endpoint remains typed as cellular STATE. Renewed supplement access did not establish a faithful replacement quantity. A narrower, privately validated candidate retires boreal_b_reported_mycelium and boreal_b_profile_increases_reported_mycelium while preserving the independently supported soil and solution carbon-13 treatment responses. The original reported biomass contrast is not rejected; it is omitted from this native graph because its representation remains unresolved. Application and acceptance have not occurred.

## Recommended Actions And Acceptance Checks

### A1

After completing the separate 68-record batch, recheck integration and apply this exact narrower overlay through native curation.

- Preserve the stable graph ID, all surviving nodes/edges, their evidence and all unrelated components.
- Document retirement of boreal_b_reported_mycelium and boreal_b_profile_increases_reported_mycelium in an actual update event and session history.
- Inspect a forced canary and the full generated diff; render and run required acceptance gates on the applied result.
- Save a linked evidence-backed applied assessment; retain supplementary-method and mediator limitations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml; Complete record and equal maintained graph | supports | The author-reported mycelial mass is still typed STATE. The two measured carbon-13 pools are already CHEMICAL. Identity, synonym, source path, soil-horizon parent and complete earlier history were read for preservation, not newly adjudicated. |
| E2 | src/habitatmech/schema/habitatmech.yaml; Complete CausalNodeTypeEnum | supports | STATE describes a cellular molecular or bioenergetic state. The reported mixed mycelial mass is a different quantity; no faithful replacement type was established. The proposed repair removes this endpoint and its edge rather than changing its measurement meaning. |
| E3 | .temp/soil-causal-20261210/mahmood-2024-wiley-original.pdf; DOI:10.1111/nph.19260; main Methods, first Results and Figure 3 caption | supports | Fresh selective reading of the retained original supports the combined O/B soil-mass intervention, three labelled microcosms per treatment, three eight-hour 13CO2 pulses and a one-week chase. Organic/mineral soil and filtered solution were assayed for carbon-13. Statistical Methods distinguish treatment ANOVA from cross-response regression. |
| E4 | .temp/soil-causal-20261210/boreal-subsoil-mahmood-figure3.png; Original publisher Figure 3, visually inspected panels b/c and caption | supports | The B-horizon segments have distinct HOM versus MOM letter groups for both soil and soil-solution carbon-13. The caption identifies three replicates and P &lt; 0.05 treatment comparisons. Panels d-g are regressions or ordinations, not separate mediator interventions. No numeric effect size is newly reconstructed. |
| E5 | .temp/soil-causal-20261210/boreal-b-tracer-only-projection-proof.json; Actual native overlay validation and complete 3,218-concept projection | supports | The candidate has four nodes and three edges, retaining the context edge and two tracer response edges without changes. Exactly one owner graph changes; 3,217 other complete concepts and all target non-graph fields remain equal. This private proof predates only review-file additions; it is not an applied canary or acceptance gate. |
| E6 | .temp/soil-causal-20261210/mahmood-supplement-renewed-access-assessment.json; Renewed supplement access and exact reading limits | supports | The web reader exposed author-posted supplement text with corrupted Methods S1. Publisher access, direct downloads and library retrieval did not yield a readable local supplement. No complete method/figure reading or scaling reconstruction is claimed. Failure is not absence evidence. |
| E7 | reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml; A36 and open F20 | supports | The latest selected applied assessment leaves the mycelial STATE issue open after the separate tracer type correction. This proposal carries that same finding forward and does not resolve it before application. |
| E8 | .temp/soil-causal-20261210/boreal-b-tracer-only-private/b_horizon_subsoil__651ed64d.yaml; Complete private overlay and generated projection reading receipt | supports | The reviewed candidate preserves graph ID and all surviving node/edge IDs, removes only the mycelial endpoint and incident edge, and narrows the title and description to tracer pools. Earlier events remain immutable; no actual new event has been appended. |

## Limits And Additional Notes

- The complete supplement remains unreadable/unavailable locally; no harvest-scaling reconstruction or new growth-rate claim.
- The main Methods reports 40 total microcosms but describes eight for each of four treatments; the candidate relies only on the explicitly stated three labelled microcosms per treatment and does not reconcile the total.
- No independently resolved root-versus-fungal contribution, fungal-species mediation, enzyme mechanism, nutrient-specific exposure or long-term carbon storage effect.
- Private candidate only. Scientific review with current finding lineage, native application event/history, forced canary, generated products and actual acceptance remain required.
- Selective original reading is distinct from a new whole-paper appraisal. Removal of the biomass endpoint does not disprove the experimental result.
- This candidate is outside the 68-record application and has not changed maintained inputs or scientific finding status.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T014830Z-boreal-b-tracer-only-repair-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Boreal B horizon: retain supported tracer effects and retire an unrepresented
  biomass endpoint'
started_at: '2026-12-14T01:46:09Z'
finished_at: '2026-12-14T01:48:30Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent complete current-component and candidate reading,
    selective original Methods/Results rereading and visual Figure 3 assessment; no
    independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 2df8c288b3e8f44b9980a2d033fbfe3a77028c09
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    sha256: 90826a27d6ccd07eaa63515b4c2bb238ace23a2d584c5b2032b62b1f2f2af782
    role: context
  - path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
    sha256: adbec1e592584b381d24b45a50b18eb8077be1cd911fc625ce4819a1d8d9de59
    role: target
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml
    sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.fd21f91e1f
  path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
  label: boreal forest soil B horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Authoritative graph overlay
summary: A narrower four-node, three-edge candidate retains the two observed carbon-13
  pool treatment responses and removes the mis-typed mycelial-mass endpoint. One minor
  finding stays open pending native application and acceptance.
scope:
  description: Current boreal B-horizon graph and all record components for preservation;
    selective primary-source reappraisal of the retained tracer edges and explicit
    retirement of the unresolved biomass representation.
  selection: Exact GOLD.fd21f91e1f owner and the existing mycelial-mass node-type
    finding.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fd21f91e1f
  exclusions:
  - target: Whole-paper and supplementary-method review, habitat remapping and causal
      mediator attribution
    reason: Only specified main Methods/Results and original Figure 3 were newly read.
      The supplement remains unverified, and no fungal-specific mediation or new identity
      judgment is claimed.
checks:
- check_id: C1
  name: Private overlay validation
  command: just validate-causal .temp/soil-causal-20261210/boreal-b-tracer-only-private/b_horizon_subsoil__651ed64d.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  evidence_ids:
  - E5
  summary: Actual session 34262, exit 0; complete log read and hashed in the proof.
- check_id: C2
  name: Private full-corpus projection
  command: uv run python .temp/soil-causal-20261210/project_boreal_b_tracer_only.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  evidence_ids:
  - E5
  summary: Actual session 91308, exit 0 at cf64cba; only review additions separate
    it from this source commit. No maintained record or event was written.
- check_id: C3
  name: Actual application and acceptance
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  summary: Native event/history, forced canary, full regeneration, site and acceptance
    of this repair remain pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
  locator: Complete record and equal maintained graph
  summary: The author-reported mycelial mass is still typed STATE. The two measured
    carbon-13 pools are already CHEMICAL. Identity, synonym, source path, soil-horizon
    parent and complete earlier history were read for preservation, not newly adjudicated.
  accessed_at: '2026-12-14T01:46:54Z'
  support: supports
  snapshot_sha256: adbec1e592584b381d24b45a50b18eb8077be1cd911fc625ce4819a1d8d9de59
- evidence_id: E2
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: Complete CausalNodeTypeEnum
  summary: STATE describes a cellular molecular or bioenergetic state. The reported
    mixed mycelial mass is a different quantity; no faithful replacement type was
    established. The proposed repair removes this endpoint and its edge rather than
    changing its measurement meaning.
  accessed_at: '2026-12-14T01:46:54Z'
  support: supports
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/mahmood-2024-wiley-original.pdf
  locator: DOI:10.1111/nph.19260; main Methods, first Results and Figure 3 caption
  summary: Fresh selective reading of the retained original supports the combined
    O/B soil-mass intervention, three labelled microcosms per treatment, three eight-hour
    13CO2 pulses and a one-week chase. Organic/mineral soil and filtered solution
    were assayed for carbon-13. Statistical Methods distinguish treatment ANOVA from
    cross-response regression.
  accessed_at: '2026-12-14T01:46:54Z'
  support: supports
  snapshot_sha256: 78f0d56b9a020577c0a85a0ed169ff4c0d7baf961f4f8ea18680041a5002c5f7
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/boreal-subsoil-mahmood-figure3.png
  locator: Original publisher Figure 3, visually inspected panels b/c and caption
  summary: The B-horizon segments have distinct HOM versus MOM letter groups for both
    soil and soil-solution carbon-13. The caption identifies three replicates and
    P < 0.05 treatment comparisons. Panels d-g are regressions or ordinations, not
    separate mediator interventions. No numeric effect size is newly reconstructed.
  accessed_at: '2026-12-14T01:46:54Z'
  support: supports
  snapshot_sha256: 0f3df4758c23ba463bceba89c626901095b3e80818f64323e501cc451dca5177
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/boreal-b-tracer-only-projection-proof.json
  locator: Actual native overlay validation and complete 3,218-concept projection
  summary: The candidate has four nodes and three edges, retaining the context edge
    and two tracer response edges without changes. Exactly one owner graph changes;
    3,217 other complete concepts and all target non-graph fields remain equal. This
    private proof predates only review-file additions; it is not an applied canary
    or acceptance gate.
  accessed_at: '2026-12-14T01:46:54Z'
  support: supports
  snapshot_sha256: bc06e87b4bc0e86614da993299fdc93f9a248fe0eda4b1d28fb6b5f17826d14c
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/mahmood-supplement-renewed-access-assessment.json
  locator: Renewed supplement access and exact reading limits
  summary: The web reader exposed author-posted supplement text with corrupted Methods
    S1. Publisher access, direct downloads and library retrieval did not yield a readable
    local supplement. No complete method/figure reading or scaling reconstruction
    is claimed. Failure is not absence evidence.
  accessed_at: '2026-12-14T01:46:54Z'
  support: supports
  snapshot_sha256: e1a5468564079f9e2bc4622e4e3189f9acbde4d7929dc240de8a7e14bdcce48a
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml
  locator: A36 and open F20
  summary: The latest selected applied assessment leaves the mycelial STATE issue
    open after the separate tracer type correction. This proposal carries that same
    finding forward and does not resolve it before application.
  accessed_at: '2026-12-14T01:46:54Z'
  support: supports
  snapshot_sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/boreal-b-tracer-only-private/b_horizon_subsoil__651ed64d.yaml
  locator: Complete private overlay and generated projection reading receipt
  summary: The reviewed candidate preserves graph ID and all surviving node/edge IDs,
    removes only the mycelial endpoint and incident edge, and narrows the title and
    description to tracer pools. Earlier events remain immutable; no actual new event
    has been appended.
  accessed_at: '2026-12-14T01:46:54Z'
  support: supports
  snapshot_sha256: 3d0e983e7d69982969ae145b7731897d876bdc97561a83ec1de9dea0abbb825b
assessments:
- assessment_id: A1
  area: graph
  topic: Retained tracer treatment responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  evidence_ids:
  - E3
  - E4
  - E8
  summary: HOM versus MOM changes the complete profile, including O and B soil masses.
    Reported treatment differences support two parallel measured carbon-13 pools after
    plant labelling. They do not isolate fungal versus root contributions, nutrient-specific
    effects or a growth rate.
- assessment_id: A2
  area: graph
  topic: Retirement of a native representation mismatch
  outcome: concern
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  - E8
  summary: The current STATE node remains incorrect for reported mg per soil layer.
    Retiring it avoids inventing a substitute measurement. The existing finding remains
    open until the candidate is applied and checked.
- assessment_id: A3
  area: completeness
  topic: Bounded projection and preservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  evidence_ids:
  - E5
  - E8
  summary: Private generation changes only the target graph, preserving 3,217 other
    complete concepts and the target identity, parents, source attestation and earlier
    history. This is not whole-corpus scientific completion.
findings:
- finding_id: F1
  issue_key: boreal-b-horizon-mycelial-mass-state-type
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Reported mycelial biomass does not denote a cellular steady state
  description: The maintained mycelial-mass endpoint remains typed as cellular STATE.
    Renewed supplement access did not establish a faithful replacement quantity. A
    narrower, privately validated candidate retires boreal_b_reported_mycelium and
    boreal_b_profile_increases_reported_mycelium while preserving the independently
    supported soil and solution carbon-13 treatment responses. The original reported
    biomass contrast is not rejected; it is omitted from this native graph because
    its representation remains unresolved. Application and acceptance have not occurred.
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  field_paths:
  - causal_graphs.nodes.boreal_b_reported_mycelium.node_type
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Authoritative graph overlay
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Bounded representation mismatch; the existing experimental
    direction is not rejected and no unsupported replacement endpoint is introduced.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T121918Z-twenty-four-owners-applied-followup
    finding_id: F20
actions:
- action_id: A1
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Authoritative graph overlay
  description: After completing the separate 68-record batch, recheck integration
    and apply this exact narrower overlay through native curation.
  acceptance_checks:
  - Preserve the stable graph ID, all surviving nodes/edges, their evidence and all
    unrelated components.
  - Document retirement of boreal_b_reported_mycelium and boreal_b_profile_increases_reported_mycelium
    in an actual update event and session history.
  - Inspect a forced canary and the full generated diff; render and run required acceptance
    gates on the applied result.
  - Save a linked evidence-backed applied assessment; retain supplementary-method
    and mediator limitations.
limitations:
- The complete supplement remains unreadable/unavailable locally; no harvest-scaling
  reconstruction or new growth-rate claim.
- The main Methods reports 40 total microcosms but describes eight for each of four
  treatments; the candidate relies only on the explicitly stated three labelled microcosms
  per treatment and does not reconcile the total.
- No independently resolved root-versus-fungal contribution, fungal-species mediation,
  enzyme mechanism, nutrient-specific exposure or long-term carbon storage effect.
- Private candidate only. Scientific review with current finding lineage, native application
  event/history, forced canary, generated products and actual acceptance remain required.
- Selective original reading is distinct from a new whole-paper appraisal. Removal
  of the biomass endpoint does not disprove the experimental result.
- This candidate is outside the 68-record application and has not changed maintained
  inputs or scientific finding status.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T121918Z-twenty-four-owners-applied-followup
  relationship: follow_up
```
