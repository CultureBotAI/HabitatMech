# Add measured soil-water profiles from a South African community garden

- Review: 20261216T041414Z-ntembeni-community-garden-soil-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T04:10:10.706316Z
- Finished UTC: 2026-12-16T04:14:14.748027Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The Ntembeni investigators report higher water content in mulched cabbage soil at a named depth in 2005, and greater upper-metre storage under straw in the flat beds of a separate 2006 experiment.

## Scope And Provenance

These two field comparisons add a directly measured water endpoint to the garden soil record. Their scope is the specified Ntembeni treatments and the stated calibration.

Selection: Soil in two year-specific mulch comparisons at one South African community garden.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002263 | data/habitats/terrestrial/garden_soil.yaml | generated | garden soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Closed baseline | passed | True | ENVO:00002263 | The existing garden soil record passed closed validation. |
| Strict baseline | passed | True | ENVO:00002263 | The existing record passed strict validation. |
| Causal overlay | passed | True | ENVO:00002263 | The complete candidate containing the original Wisley graph and the added Ntembeni graph passed native validation. |
| Projected record | passed | True | ENVO:00002263 | Strict validation passed on the proposed record. The full-corpus projection changed only garden soil. |

## Scientific And Domain Assessments

### Community garden soil in place

identity: supported. Targets: ENVO:00002263.

The original report measures soil in growing beds at Ntembeni, matching the exact ENVO record.

### Site-specific readings after two different mulches

graph: supported. Targets: ENVO:00002263.

The 2005 case concerns two individually identified cabbage-soil profiles. The 2006 trial compares total profile water storage in flat beds with and without straw.

### Units and calibration

quantity: supported. Targets: ENVO:00002263.

The named 2005 points are percentages read at a particular depth and date. The 2006 result is equivalent water depth in millimetres over the upper metre. Relative instrumentation and repeated points limit interpretation.

### Separate from the Wisley study

scope: supported. Targets: ENVO:00002263.

Wisley measured soil phosphorus and bulk density after repeated compost amendment. The original Wisley nodes, edges, source and histories are retained in the projection.

## Findings

### F1: Add measured soil-water profiles from a South African community garden

minor / open / confirmed; issue key: envo-00002263-ntembeni-garden-soil-mulch-water.

These two field comparisons add a directly measured water endpoint to the garden soil record. Their scope is the specified Ntembeni treatments and the stated calibration.

## Recommended Actions And Acceptance Checks

### A1

Append the Ntembeni soil-water comparison and retain all Wisley study evidence, historical record fields and source assertions.

- Verify the named tube, depth, date, mulch material and distinction between point readings and the profile-storage series.
- Check the regenerated owner and forced canary against the projected record, preserve the old graph bytes and validate strict schema, history and citations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/garden_soil.yaml; Habitat identity and original evidence | supports | ENVO defines garden soil as a portion of soil in a garden. The complete native record carries a Wisley garden-compost field trial measuring extractable phosphorus and bulk density. |
| E2 | https://www.wrc.org.za/wp-content/uploads/mdocs/1465-1-111.pdf; §4.2.3.3 and Table 4.3, pp. 57–58 | supports | The 2005 field study compared a bean-residue mulched cabbage block against a separate unmulched cabbage block at Ntembeni community garden. Each block contained 24 plot positions. |
| E3 | https://www.wrc.org.za/wp-content/uploads/mdocs/1465-1-111.pdf; §4.3.2.2 and Figure 4.22, pp. 70–72 | supports | At 0.30 m on 4 October 2005 the plotted orange symbols are about 6% on the unmulched T5 profile and 27% on the mulched T8 profile. These are single-tube estimates with standard instrument calibration. |
| E4 | https://www.wrc.org.za/wp-content/uploads/mdocs/1465-1-111.pdf; §4.2.3.5 and Fig. 4.12, pp. 62–64 | supports | The 2006 field trial used straw on subplots within replicated land modifications. Flat, ridged and runoff treatments were distinct. Cabbage and Chinese cabbage were in adjacent crop blocks. |
| E5 | https://www.wrc.org.za/wp-content/uploads/mdocs/1465-1-111.pdf; §4.3.2.4 and Fig. 4.28, p. 79 | supports | The mulched flat-bed series lay above the flat unmulched series. The authors report roughly 50 mm higher storage versus control. The ordinate gives equivalent water depth in the upper metre of garden soil. |
| E6 | reviews/structured/20261214T055717Z-historical-garden-greenhouse-soil-followup/review.yaml; Historic garden and greenhouse follow-up | supports | The previous studies and their source-qualified findings concern other sites and outcomes. All three direct earlier garden reviews contain no finding IDs. |

## Limits And Additional Notes

- The 2005 selected readings are from one named tube per treatment and are approximate values from the original graph. Block location covaries with the mulch treatment.
- The probe used its standard calibration. These readings describe relative water-content differences and do not establish absolute site-specific calibration, evaporation loss or water savings.
- The 2006 report describes randomized blocks but does not document separate random allocation of mulch sides. Its upper-metre contrast gives no crop-specific uncertainty, plot-level effect distribution or pairwise significance.
- The 2006 flat-bed comparison excludes separate ridged and runoff beds. The 2005 depth readings and 2006 profile storage have different denominators.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T041414Z-ntembeni-community-garden-soil-water
kind: record
repository: CultureBotAI/HabitatMech
title: Add measured soil-water profiles from a South African community garden
started_at: '2026-12-16T04:10:10.706316Z'
finished_at: '2026-12-16T04:14:14.748027Z'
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
  - path: curation/causal_graphs/garden_soil.yaml
    sha256: 32cdcdeaba33224882c28199973ab52bdf2f6b3ea33781b99156b502c165e07a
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
  - path: data/habitats/terrestrial/garden_soil.yaml
    sha256: e9ab12c5c6a7011e79b7777edc5bddbd616bc492419f0e2f8fb21dd571685c2e
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261210T183848Z-garden-greenhouse-soil-treatment-audit/review.yaml
    sha256: 9075681cd964a00a9ec0af865217efd2fe8d826aa4c7df7f60947601b8688054
    role: context
  - path: reviews/structured/20261210T184552Z-garden-greenhouse-applied-soil-graphs/review.yaml
    sha256: 6a63fe64a80aa81eb284282a005ac92fee295173d43cfedcb95fefbd391ff70e
    role: context
  - path: reviews/structured/20261214T055717Z-historical-garden-greenhouse-soil-followup/review.yaml
    sha256: a0fd2b0e3b17c3049fcb76769a7caed53db0caa25bfc9d3a1f6835f388d23237
    role: context
targets:
- target_id: ENVO:00002263
  path: data/habitats/terrestrial/garden_soil.yaml
  kind: generated
  label: garden soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Native garden-soil causal overlay
scope:
  description: These two field comparisons add a directly measured water endpoint
    to the garden soil record. Their scope is the specified Ntembeni treatments and
    the stated calibration.
  selection: Soil in two year-specific mulch comparisons at one South African community
    garden.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002263
summary: The Ntembeni investigators report higher water content in mulched cabbage
  soil at a named depth in 2005, and greater upper-metre storage under straw in the
  flat beds of a separate 2006 experiment.
checks:
- check_id: C1
  name: Closed baseline
  command: just validate data/habitats/terrestrial/garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The existing garden soil record passed closed validation.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The existing record passed strict validation.
- check_id: C3
  name: Causal overlay
  command: just validate-causal .temp/ntembeni-community-garden-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: The complete candidate containing the original Wisley graph and the added
    Ntembeni graph passed native validation.
- check_id: C4
  name: Projected record
  command: just validate-strict .temp/ntembeni-community-garden-soil/garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002263
  summary: Strict validation passed on the proposed record. The full-corpus projection
    changed only garden soil.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/garden_soil.yaml
  locator: Habitat identity and original evidence
  summary: ENVO defines garden soil as a portion of soil in a garden. The complete
    native record carries a Wisley garden-compost field trial measuring extractable
    phosphorus and bulk density.
  support: supports
  accessed_at: '2026-12-16T04:14:14.119981Z'
  snapshot_sha256: e9ab12c5c6a7011e79b7777edc5bddbd616bc492419f0e2f8fb21dd571685c2e
- evidence_id: E2
  kind: primary_source
  reference: https://www.wrc.org.za/wp-content/uploads/mdocs/1465-1-111.pdf
  locator: §4.2.3.3 and Table 4.3, pp. 57–58
  summary: The 2005 field study compared a bean-residue mulched cabbage block against
    a separate unmulched cabbage block at Ntembeni community garden. Each block contained
    24 plot positions.
  support: supports
  accessed_at: '2026-12-16T04:14:14.119981Z'
  snapshot_sha256: 9fb443d0dc479bd571ef9b6ef1e7217c1f183732c033d9f8fc075571cbc0f6bc
- evidence_id: E3
  kind: primary_source
  reference: https://www.wrc.org.za/wp-content/uploads/mdocs/1465-1-111.pdf
  locator: §4.3.2.2 and Figure 4.22, pp. 70–72
  summary: At 0.30 m on 4 October 2005 the plotted orange symbols are about 6% on
    the unmulched T5 profile and 27% on the mulched T8 profile. These are single-tube
    estimates with standard instrument calibration.
  support: supports
  accessed_at: '2026-12-16T04:14:14.119981Z'
  snapshot_sha256: 9fb443d0dc479bd571ef9b6ef1e7217c1f183732c033d9f8fc075571cbc0f6bc
- evidence_id: E4
  kind: primary_source
  reference: https://www.wrc.org.za/wp-content/uploads/mdocs/1465-1-111.pdf
  locator: §4.2.3.5 and Fig. 4.12, pp. 62–64
  summary: The 2006 field trial used straw on subplots within replicated land modifications.
    Flat, ridged and runoff treatments were distinct. Cabbage and Chinese cabbage
    were in adjacent crop blocks.
  support: supports
  accessed_at: '2026-12-16T04:14:14.119981Z'
  snapshot_sha256: 9fb443d0dc479bd571ef9b6ef1e7217c1f183732c033d9f8fc075571cbc0f6bc
- evidence_id: E5
  kind: primary_source
  reference: https://www.wrc.org.za/wp-content/uploads/mdocs/1465-1-111.pdf
  locator: §4.3.2.4 and Fig. 4.28, p. 79
  summary: The mulched flat-bed series lay above the flat unmulched series. The authors
    report roughly 50 mm higher storage versus control. The ordinate gives equivalent
    water depth in the upper metre of garden soil.
  support: supports
  accessed_at: '2026-12-16T04:14:14.119981Z'
  snapshot_sha256: 9fb443d0dc479bd571ef9b6ef1e7217c1f183732c033d9f8fc075571cbc0f6bc
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261214T055717Z-historical-garden-greenhouse-soil-followup/review.yaml
  locator: Historic garden and greenhouse follow-up
  summary: The previous studies and their source-qualified findings concern other
    sites and outcomes. All three direct earlier garden reviews contain no finding
    IDs.
  support: supports
  accessed_at: '2026-12-16T04:14:14.119981Z'
  snapshot_sha256: a0fd2b0e3b17c3049fcb76769a7caed53db0caa25bfc9d3a1f6835f388d23237
assessments:
- assessment_id: A1
  area: identity
  topic: Community garden soil in place
  outcome: supported
  target_ids:
  - ENVO:00002263
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The original report measures soil in growing beds at Ntembeni, matching
    the exact ENVO record.
- assessment_id: A2
  area: graph
  topic: Site-specific readings after two different mulches
  outcome: supported
  target_ids:
  - ENVO:00002263
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  summary: The 2005 case concerns two individually identified cabbage-soil profiles.
    The 2006 trial compares total profile water storage in flat beds with and without
    straw.
- assessment_id: A3
  area: quantity
  topic: Units and calibration
  outcome: supported
  target_ids:
  - ENVO:00002263
  evidence_ids:
  - E3
  - E5
  summary: The named 2005 points are percentages read at a particular depth and date.
    The 2006 result is equivalent water depth in millimetres over the upper metre.
    Relative instrumentation and repeated points limit interpretation.
- assessment_id: A4
  area: scope
  topic: Separate from the Wisley study
  outcome: supported
  target_ids:
  - ENVO:00002263
  evidence_ids:
  - E1
  - E6
  summary: Wisley measured soil phosphorus and bulk density after repeated compost
    amendment. The original Wisley nodes, edges, source and histories are retained
    in the projection.
findings:
- finding_id: F1
  issue_key: envo-00002263-ntembeni-garden-soil-mulch-water
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Add measured soil-water profiles from a South African community garden
  description: These two field comparisons add a directly measured water endpoint
    to the garden soil record. Their scope is the specified Ntembeni treatments and
    the stated calibration.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - ENVO:00002263
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Native garden-soil causal overlay
actions:
- action_id: A1
  description: Append the Ntembeni soil-water comparison and retain all Wisley study
    evidence, historical record fields and source assertions.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002263
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Native garden-soil causal overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the named tube, depth, date, mulch material and distinction between point
    readings and the profile-storage series.
  - Check the regenerated owner and forced canary against the projected record, preserve
    the old graph bytes and validate strict schema, history and citations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T183848Z-garden-greenhouse-soil-treatment-audit
  relationship: Original Wisley treatment assessment.
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T184552Z-garden-greenhouse-applied-soil-graphs
  relationship: Prior applied Wisley and greenhouse treatment review.
- repository: CultureBotAI/HabitatMech
  review_id: 20261214T055717Z-historical-garden-greenhouse-soil-followup
  relationship: Historic follow-up on the earlier field and greenhouse studies.
limitations:
- The 2005 selected readings are from one named tube per treatment and are approximate
  values from the original graph. Block location covaries with the mulch treatment.
- The probe used its standard calibration. These readings describe relative water-content
  differences and do not establish absolute site-specific calibration, evaporation
  loss or water savings.
- The 2006 report describes randomized blocks but does not document separate random
  allocation of mulch sides. Its upper-metre contrast gives no crop-specific uncertainty,
  plot-level effect distribution or pairwise significance.
- The 2006 flat-bed comparison excludes separate ridged and runoff beds. The 2005
  depth readings and 2006 profile storage have different denominators.
```
