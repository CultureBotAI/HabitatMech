# Riparian tree stand soil and the baseline for post-amendment gas exchange

- Review: 20261215T111814Z-riparian-tree-soil-chamber-baseline
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:16:19Z
- Finished UTC: 2026-12-15T11:18:14.136168Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Nine chamber series showed positive excess nitrous-oxide nitrogen release after nitrate solution was added. Table 5 compares these observations with a projected pretreatment baseline. The current graph assigns a direct increase to a community process.

## Scope And Provenance

Field design, comparator and measured endpoint of the one existing Jordan graph at c384.

Selection: Selected after inspecting three environmentally focused graphed soil records outside the ongoing integration batch.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.aa6bf27e0e | data/habitats/terrestrial/trees_stand.yaml | generated | riparian tree stand soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline strict check | passed | True | habitatmech:GOLD.aa6bf27e0e | The complete generated baseline record passes. |
| Baseline overlay check | passed | True | habitatmech:GOLD.aa6bf27e0e | The current overlay validates at the reviewed commit. |
| Refined overlay check | passed | True | habitatmech:GOLD.aa6bf27e0e | The candidate uses the native measured-parameter node class and preserves all three node identifiers and both edge identifiers. |

## Scientific And Domain Assessments

### Material and field study

identity: supported. Targets: habitatmech:GOLD.aa6bf27e0e.

The forest soil and chamber experiment fit the owner. The site, nine chamber series, eight campaigns and paired acetylene design remain relevant.

### Direction of measured contrast

evidence: supported. Targets: habitatmech:GOLD.aa6bf27e0e.

Positive cumulative excess was observed in every selected series following nitrate solution addition.

### Causal attribution and measurement type

graph: concern. Targets: habitatmech:GOLD.aa6bf27e0e.

The predicate and endpoint type imply a stronger inference than the measured time sequence and gas exchange support.

## Findings

### F1: Causal predicate exceeds the chamber comparison

major / open / confirmed; issue key: riparian-tree-stand-soil-nitrate-treatment-sequence.

The post-addition quantity uses a projected pretreatment rate. An unqualified increases edge assigns the entire excess to the intervention; the design leaves water, time and background variability unresolved.

### F2: Integrated gas exchange is classified as a community process

major / open / confirmed; issue key: riparian-tree-stand-soil-n2o-flux-measurement-type.

The endpoint is cumulative net N₂O-N exchange relative to a projected baseline. Calling it a community process suggests direct identification of microbial production.

## Recommended Actions And Acceptance Checks

### A1

Represent the observed temporal contrast and cumulative measured gas exchange.

- Preserve habitat identity, citation, study design, all node and edge identifiers, and the positive direction of the authors’ reported contrast.
- Canary the target and verify the proposed graph against the entire generated record and the new curation history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/trees_stand.yaml; Complete record and native mechanism overlay at c384 | supports | One GOLD source path denotes wooded riparian soil. The existing response links a field amendment to a community process with an unqualified causal predicate. Its notes already acknowledge the sequential comparison. |
| E2 | https://doi.org/10.1016/S0038-0717(98)00013-3; Jordan, Weller and Correll (1998), pp. 834–836, Methods and Table 1; Smithsonian repository PDF text | supports | Both members of a chamber pair received the same liquid treatment. They differed in acetylene exposure. Water preceded nitrate except in April. The other pair in four 1994 campaigns received sucrose. These arms provide no contemporaneous water-only or untreated contrast for the selected series. |
| E3 | https://repository.si.edu/server/api/core/bitstreams/e1fd51ce-a8c3-492c-b725-72e009f2974e/content; Results, pp. 837–838, Figure 3 caption and Table 5, p. 840, no-acetylene column and footnote; retrieved PDF text | supports | Each of nine entries is positive. Excess release is the integrated post-addition flux minus the amount expected from extending the chamber rate measured before water or nitrate. The quantity is mg N₂O-N per square metre. |
| E4 | https://doi.org/10.1016/S0038-0717(98)00013-3; Methods, pp. 834–835 and Discussion, pp. 840–841 | supports | The instrument measured gas exchange with soil. Some chambers showed uptake at baseline. The authors discuss a probable microbial interpretation, along with ambiguities in the source and transformations of the gas. Net exchange and pathway-specific production are distinct quantities. |
| E5 | reviews/structured/20261211T015457Z-riparian-tree-soil-applied-nitrate-sequence/review.yaml; Prior applied scientific assessment and scope limitations | context_only | The prior scientific reviews preserve the single-forest design, timing and projected baseline. This review checks how those distinctions are represented in the structured predicate and node type. |
| E6 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum.ENVIRONMENTAL_PARAMETER and COMMUNITY_PROCESS | supports | Community process denotes a process carried out at community scale. The graph quantity is an environmental flux calculated from a chamber measurement. |

## Limits And Additional Notes

- The selected endpoint cannot partition the net exchange among microbial pathways or isolate nitrate chemistry from amendment water and timing.
- The Smithsonian text of Tables 1 and 5 was available. A direct download returned HTTP 403 and figure pixels were not relied on.
- Shared rendered products and full repository QC belong to integration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T111814Z-riparian-tree-soil-chamber-baseline
kind: record
repository: CultureBotAI/HabitatMech
title: Riparian tree stand soil and the baseline for post-amendment gas exchange
started_at: '2026-12-15T11:16:19Z'
finished_at: '2026-12-15T11:18:14.136168Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the complete baseline record, earlier
    reviews and original paper and prepared the candidate graph.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/trees_stand.yaml
    sha256: 4e5a58415cb70a5242dbacae021f8f79e9cfece430c87bc6b974dd59df669f22
    role: context
  - path: data/habitats/terrestrial/trees_stand.yaml
    sha256: 54662568a2b55b893bb6340a5251f06bc3c1ece821708abbf12cbfdb4809ef6b
    role: target
  - path: reviews/structured/20261211T013956Z-riparian-tree-soil-nitrate-sequence-audit/review.yaml
    sha256: 5f80470d4a773917be370ec3dca11b03083200565c8227973253f8a0ff8c6d2f
    role: context
  - path: reviews/structured/20261211T015457Z-riparian-tree-soil-applied-nitrate-sequence/review.yaml
    sha256: 4f51459c11b67a76827e3a080fcd6cde6ade0aafc9d64bf6ba362b57a7a77b2f
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.aa6bf27e0e
  path: data/habitats/terrestrial/trees_stand.yaml
  kind: generated
  label: riparian tree stand soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative mechanism overlay
summary: Nine chamber series showed positive excess nitrous-oxide nitrogen release
  after nitrate solution was added. Table 5 compares these observations with a projected
  pretreatment baseline. The current graph assigns a direct increase to a community
  process.
scope:
  description: Field design, comparator and measured endpoint of the one existing
    Jordan graph at c384.
  selection: Selected after inspecting three environmentally focused graphed soil
    records outside the ongoing integration batch.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.aa6bf27e0e
checks:
- check_id: C1
  name: Baseline strict check
  command: just validate-strict data/habitats/terrestrial/trees_stand.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: The complete generated baseline record passes.
- check_id: C2
  name: Baseline overlay check
  command: just validate-causal curation/causal_graphs/trees_stand.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: The current overlay validates at the reviewed commit.
- check_id: C3
  name: Refined overlay check
  command: just validate-causal .temp/riparian-observation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: The candidate uses the native measured-parameter node class and preserves
    all three node identifiers and both edge identifiers.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/trees_stand.yaml
  locator: Complete record and native mechanism overlay at c384
  summary: One GOLD source path denotes wooded riparian soil. The existing response
    links a field amendment to a community process with an unqualified causal predicate.
    Its notes already acknowledge the sequential comparison.
  support: supports
  accessed_at: '2026-12-15T11:18:14.133902Z'
  snapshot_sha256: 54662568a2b55b893bb6340a5251f06bc3c1ece821708abbf12cbfdb4809ef6b
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/S0038-0717(98)00013-3
  locator: Jordan, Weller and Correll (1998), pp. 834–836, Methods and Table 1; Smithsonian
    repository PDF text
  summary: Both members of a chamber pair received the same liquid treatment. They
    differed in acetylene exposure. Water preceded nitrate except in April. The other
    pair in four 1994 campaigns received sucrose. These arms provide no contemporaneous
    water-only or untreated contrast for the selected series.
  support: supports
  accessed_at: '2026-12-15T11:18:14.133902Z'
  snapshot_sha256: ee2d4eb78549bd9da8dac2a7df00a498221ff421aba66b17e3505394a8aadcb5
- evidence_id: E3
  kind: primary_source
  reference: https://repository.si.edu/server/api/core/bitstreams/e1fd51ce-a8c3-492c-b725-72e009f2974e/content
  locator: Results, pp. 837–838, Figure 3 caption and Table 5, p. 840, no-acetylene
    column and footnote; retrieved PDF text
  summary: Each of nine entries is positive. Excess release is the integrated post-addition
    flux minus the amount expected from extending the chamber rate measured before
    water or nitrate. The quantity is mg N₂O-N per square metre.
  support: supports
  accessed_at: '2026-12-15T11:18:14.133902Z'
  snapshot_sha256: 5650e65efac1663520ac007d2414cf9d1b92401305612cda45afd712d27e92fb
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/S0038-0717(98)00013-3
  locator: Methods, pp. 834–835 and Discussion, pp. 840–841
  summary: The instrument measured gas exchange with soil. Some chambers showed uptake
    at baseline. The authors discuss a probable microbial interpretation, along with
    ambiguities in the source and transformations of the gas. Net exchange and pathway-specific
    production are distinct quantities.
  support: supports
  accessed_at: '2026-12-15T11:18:14.133902Z'
  snapshot_sha256: 36ce7f5204af4a440569afc3f87f441e46597464f93a9d3ad425bc7009a79a95
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261211T015457Z-riparian-tree-soil-applied-nitrate-sequence/review.yaml
  locator: Prior applied scientific assessment and scope limitations
  summary: The prior scientific reviews preserve the single-forest design, timing
    and projected baseline. This review checks how those distinctions are represented
    in the structured predicate and node type.
  support: context_only
  accessed_at: '2026-12-15T11:18:14.133902Z'
  snapshot_sha256: 4f51459c11b67a76827e3a080fcd6cde6ade0aafc9d64bf6ba362b57a7a77b2f
- evidence_id: E6
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum.ENVIRONMENTAL_PARAMETER and COMMUNITY_PROCESS
  summary: Community process denotes a process carried out at community scale. The
    graph quantity is an environmental flux calculated from a chamber measurement.
  support: supports
  accessed_at: '2026-12-15T11:18:14.133902Z'
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
assessments:
- assessment_id: A1
  area: identity
  topic: Material and field study
  outcome: supported
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  evidence_ids:
  - E1
  - E2
  summary: The forest soil and chamber experiment fit the owner. The site, nine chamber
    series, eight campaigns and paired acetylene design remain relevant.
- assessment_id: A2
  area: evidence
  topic: Direction of measured contrast
  outcome: supported
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  evidence_ids:
  - E2
  - E3
  summary: Positive cumulative excess was observed in every selected series following
    nitrate solution addition.
- assessment_id: A3
  area: graph
  topic: Causal attribution and measurement type
  outcome: concern
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  summary: The predicate and endpoint type imply a stronger inference than the measured
    time sequence and gas exchange support.
findings:
- finding_id: F1
  issue_key: riparian-tree-stand-soil-nitrate-treatment-sequence
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Causal predicate exceeds the chamber comparison
  description: The post-addition quantity uses a projected pretreatment rate. An unqualified
    increases edge assigns the entire excess to the intervention; the design leaves
    water, time and background variability unresolved.
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  field_paths:
  - causal_graphs[0].description
  - causal_graphs[0].edges[1].predicate
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative mechanism overlay
- finding_id: F2
  issue_key: riparian-tree-stand-soil-n2o-flux-measurement-type
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Integrated gas exchange is classified as a community process
  description: The endpoint is cumulative net N₂O-N exchange relative to a projected
    baseline. Calling it a community process suggests direct identification of microbial
    production.
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  field_paths:
  - causal_graphs[0].nodes[2].node_type
  - causal_graphs[0].nodes[2].label
  - causal_graphs[0].nodes[2].description
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative mechanism overlay
actions:
- action_id: A1
  description: Represent the observed temporal contrast and cumulative measured gas
    exchange.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve habitat identity, citation, study design, all node and edge identifiers,
    and the positive direction of the authors’ reported contrast.
  - Canary the target and verify the proposed graph against the entire generated record
    and the new curation history.
limitations:
- The selected endpoint cannot partition the net exchange among microbial pathways
  or isolate nitrate chemistry from amendment water and timing.
- The Smithsonian text of Tables 1 and 5 was available. A direct download returned
  HTTP 403 and figure pixels were not relied on.
- Shared rendered products and full repository QC belong to integration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T013956Z-riparian-tree-soil-nitrate-sequence-audit
  relationship: Prior assessment of the same study; its existing finding dispositions
    are preserved.
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T015457Z-riparian-tree-soil-applied-nitrate-sequence
  relationship: Prior assessment of the same study; its existing finding dispositions
    are preserved.
```
