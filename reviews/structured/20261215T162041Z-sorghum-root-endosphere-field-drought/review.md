# Root endosphere bacterial diversity and composition in field-grown sorghum under drought and rewatering

- Review: 20261215T162041Z-sorghum-root-endosphere-field-drought
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T16:15:31Z
- Finished UTC: 2026-12-15T16:20:41.219047Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Early and late field drought lowered root bacterial Shannon diversity by approximately 20% relative to normally irrigated roots. Within one week of rewatering after early drought, the root community shifted toward the compositional progression seen in younger controls.

## Scope And Provenance

A field irrigation manipulation and its measured bacterial community responses in the root endosphere of sorghum.

Selection: Two cultivars of field-grown sorghum in one irrigation study at Parlier, California.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.af0c4ac629 | data/habitats/host_associated/endosphere__005f8afe.yaml | generated | root endosphere |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline native record validation | passed | True | habitatmech:GOLD.af0c4ac629 | The existing record passed closed validation. |
| Baseline strict validation | passed | True | habitatmech:GOLD.af0c4ac629 | The existing record passed strict validation. |
| Proposed causal overlay validation | passed | True | habitatmech:GOLD.af0c4ac629 | The new field-study graph passed native overlay validation alongside the existing graph. |
| Complete native projection and strict validation | passed | True | habitatmech:GOLD.af0c4ac629 | One of 3,218 owners changed in projection. The root endosphere record retained its previous fields, graph and history. |

## Scientific And Domain Assessments

### Sorghum root interior in field soil

identity: supported. Targets: habitatmech:GOLD.af0c4ac629.

Field-grown sorghum provided an example of the root endosphere. Only the separately designated root compartment contributes to this graph.

### Irrigation treatment and root bacterial diversity

evidence: supported. Targets: habitatmech:GOLD.af0c4ac629.

The study manipulated irrigation and compared early or late drought with normally irrigated roots. The approximately 20% Shannon diversity reduction is the authors’ summary of the drought treatments.

### Observed community shift following rewatering

graph: supported. Targets: habitatmech:GOLD.af0c4ac629.

In the preflowering drought group, the first week of resumed watering returned the root community toward a progression observed in younger controls. The data support a change in composition.

## Findings

### F1: Field drought and rewatering produced measured changes in the sorghum root bacterial community

minor / open / confirmed; issue key: sorghum-root-endosphere-field-drought-and-rewatering.

The existing root endosphere record can add a distinct field comparison of bacterial diversity during drought and community composition after rewatering.

## Recommended Actions And Acceptance Checks

### A1

Add the field irrigation comparison with its root-specific diversity and composition outcomes.

- Check each field comparison against the quantitative Results and original root panels in Figures 1 and 2.
- Force a validated canary and verify that the complete prior graph, historical events and root-specific source record are retained.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/endosphere__005f8afe.yaml; Native root endosphere record and its source attestation | supports | The root-specific GOLD path contributes 69 ORGANISM assertions. The native owner refers to the root interior. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Host-associated &gt; Plants &gt; Roots &gt; Endosphere | supports | The two frozen GOLD nodes 5303 and 5304 share the root endosphere path. General and leaf endosphere categories have different source paths. |
| E3 | https://doi.org/10.1073/pnas.1717308115; Materials and Methods and opening field Results | supports | Xu et al. sampled two field-grown sorghum cultivars at Parlier, California. They followed the root endosphere, rhizosphere and bulk soil separately through early and late drought treatments and normal irrigation. |
| E4 | https://doi.org/10.1073/pnas.1717308115; Figure 1C and accompanying Results | supports | The paper reports approximately 20% lower root bacterial Shannon diversity for the drought treatments relative to normally irrigated roots. Figure 1C shows means across the sampling dates. |
| E5 | https://doi.org/10.1073/pnas.1717308115; Results after rewatering, Figures 1E and 1G and Figures 2E and 2F | supports | In the first week after the preflowering drought ended, the root bacterial community shifted toward the compositional pattern observed earlier in younger irrigated roots. |
| E6 | reviews/structured/20261101T061223Z-endosphere__005f8afe-record/review.yaml; November root endosphere scientific review | supports | The existing review passed with limitations and raised no finding against this root-specific owner. |

## Limits And Additional Notes

- The approximately 20% reduction summarizes the drought comparisons across the field study. A date-specific numerical reduction would require a separate estimate.
- The post-drought result describes a compositional change relative to the progression in younger irrigated controls. Recovery of diversity and complete convergence to age-matched controls were not established by this comparison.
- These field results concern the root bacterial community of two sorghum cultivars. The rhizosphere, bulk soil and existing graph have separate evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T162041Z-sorghum-root-endosphere-field-drought
kind: record
repository: CultureBotAI/HabitatMech
title: Root endosphere bacterial diversity and composition in field-grown sorghum
  under drought and rewatering
started_at: '2026-12-15T16:15:31Z'
finished_at: '2026-12-15T16:20:41.219047Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the published Results, methods and original
    figure panels. An independent reader verified the reported diversity comparison
    and the timing and age reference of the compositional shift.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/endosphere__005f8afe.yaml
    sha256: 547e7202ee80c006748d4dbf943379e36fda6c9a7a096ba1f297ba4969dac2ca
    role: context
  - path: data/habitats/host_associated/endosphere__005f8afe.yaml
    sha256: 8958ecb8345f86f8b99b7950ef97d55b26125769e199e3b8e94d26c1f2d90e7e
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261101T061223Z-endosphere__005f8afe-record/review.yaml
    sha256: 56da00108e3ed7c8a763e731b98ae1f832bc25ff7739087082082918cac8747a
    role: context
targets:
- target_id: habitatmech:GOLD.af0c4ac629
  path: data/habitats/host_associated/endosphere__005f8afe.yaml
  kind: generated
  label: root endosphere
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endosphere__005f8afe.yaml
    role: Root endosphere causal overlay
scope:
  description: A field irrigation manipulation and its measured bacterial community
    responses in the root endosphere of sorghum.
  selection: Two cultivars of field-grown sorghum in one irrigation study at Parlier,
    California.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.af0c4ac629
summary: Early and late field drought lowered root bacterial Shannon diversity by
  approximately 20% relative to normally irrigated roots. Within one week of rewatering
  after early drought, the root community shifted toward the compositional progression
  seen in younger controls.
checks:
- check_id: C1
  name: Baseline native record validation
  command: just validate data/habitats/host_associated/endosphere__005f8afe.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  summary: The existing record passed closed validation.
- check_id: C2
  name: Baseline strict validation
  command: just validate-strict data/habitats/host_associated/endosphere__005f8afe.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  summary: The existing record passed strict validation.
- check_id: C3
  name: Proposed causal overlay validation
  command: just validate-causal .temp/sorghum-endosphere/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  summary: The new field-study graph passed native overlay validation alongside the
    existing graph.
- check_id: C4
  name: Complete native projection and strict validation
  command: just validate-strict .temp/sorghum-endosphere/endosphere__005f8afe.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  summary: One of 3,218 owners changed in projection. The root endosphere record retained
    its previous fields, graph and history.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/endosphere__005f8afe.yaml
  locator: Native root endosphere record and its source attestation
  summary: The root-specific GOLD path contributes 69 ORGANISM assertions. The native
    owner refers to the root interior.
  support: supports
  accessed_at: '2026-12-15T16:20:41.200207Z'
  snapshot_sha256: 8958ecb8345f86f8b99b7950ef97d55b26125769e199e3b8e94d26c1f2d90e7e
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Host-associated > Plants > Roots > Endosphere
  summary: The two frozen GOLD nodes 5303 and 5304 share the root endosphere path.
    General and leaf endosphere categories have different source paths.
  support: supports
  accessed_at: '2026-12-15T16:20:41.200207Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1717308115
  locator: Materials and Methods and opening field Results
  summary: Xu et al. sampled two field-grown sorghum cultivars at Parlier, California.
    They followed the root endosphere, rhizosphere and bulk soil separately through
    early and late drought treatments and normal irrigation.
  support: supports
  accessed_at: '2026-12-15T16:20:41.200207Z'
  snapshot_sha256: 2b91834a14c6561325c1a40e5a8f93593ac39e2f3c2884c8524b418383707030
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1717308115
  locator: Figure 1C and accompanying Results
  summary: The paper reports approximately 20% lower root bacterial Shannon diversity
    for the drought treatments relative to normally irrigated roots. Figure 1C shows
    means across the sampling dates.
  support: supports
  accessed_at: '2026-12-15T16:20:41.200207Z'
  snapshot_sha256: 46cf9595e1e383c050ddb425ddc24bba50abd0327146a78129ccf347ec58ee59
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1717308115
  locator: Results after rewatering, Figures 1E and 1G and Figures 2E and 2F
  summary: In the first week after the preflowering drought ended, the root bacterial
    community shifted toward the compositional pattern observed earlier in younger
    irrigated roots.
  support: supports
  accessed_at: '2026-12-15T16:20:41.200207Z'
  snapshot_sha256: f4059d90f38120890a248083a00023746f565ceb47874ad813026dd60ef1c4d9
- evidence_id: E6
  kind: record_content
  reference: reviews/structured/20261101T061223Z-endosphere__005f8afe-record/review.yaml
  locator: November root endosphere scientific review
  summary: The existing review passed with limitations and raised no finding against
    this root-specific owner.
  support: supports
  accessed_at: '2026-12-15T16:20:41.200207Z'
  snapshot_sha256: 56da00108e3ed7c8a763e731b98ae1f832bc25ff7739087082082918cac8747a
assessments:
- assessment_id: A1
  area: identity
  topic: Sorghum root interior in field soil
  outcome: supported
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Field-grown sorghum provided an example of the root endosphere. Only the
    separately designated root compartment contributes to this graph.
- assessment_id: A2
  area: evidence
  topic: Irrigation treatment and root bacterial diversity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  evidence_ids:
  - E3
  - E4
  summary: The study manipulated irrigation and compared early or late drought with
    normally irrigated roots. The approximately 20% Shannon diversity reduction is
    the authors’ summary of the drought treatments.
- assessment_id: A3
  area: graph
  topic: Observed community shift following rewatering
  outcome: supported
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  evidence_ids:
  - E3
  - E5
  summary: In the preflowering drought group, the first week of resumed watering returned
    the root community toward a progression observed in younger controls. The data
    support a change in composition.
findings:
- finding_id: F1
  issue_key: sorghum-root-endosphere-field-drought-and-rewatering
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Field drought and rewatering produced measured changes in the sorghum root
    bacterial community
  description: The existing root endosphere record can add a distinct field comparison
    of bacterial diversity during drought and community composition after rewatering.
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endosphere__005f8afe.yaml
    role: Root endosphere causal overlay
actions:
- action_id: A1
  description: Add the field irrigation comparison with its root-specific diversity
    and composition outcomes.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endosphere__005f8afe.yaml
    role: Root endosphere causal overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check each field comparison against the quantitative Results and original root
    panels in Figures 1 and 2.
  - Force a validated canary and verify that the complete prior graph, historical
    events and root-specific source record are retained.
limitations:
- The approximately 20% reduction summarizes the drought comparisons across the field
  study. A date-specific numerical reduction would require a separate estimate.
- The post-drought result describes a compositional change relative to the progression
  in younger irrigated controls. Recovery of diversity and complete convergence to
  age-matched controls were not established by this comparison.
- These field results concern the root bacterial community of two sorghum cultivars.
  The rhizosphere, bulk soil and existing graph have separate evidence.
```
