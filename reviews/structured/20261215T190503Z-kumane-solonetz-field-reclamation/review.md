# Exchangeable sodium in the Kumane solonetz field trial

- Review: 20261215T190503Z-kumane-solonetz-field-reclamation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T19:03:03.076321Z
- Finished UTC: 2026-12-15T19:05:03.617329Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Natural pasture and the two reclamation variants differed in measured exchangeable sodium percentage at 0–10 and 20–30 cm. The three variants shared a significance group at 40–50 cm.

## Scope And Provenance

Exchangeable sodium percentage after 15 years of combined field reclamation on typical solonetz at Kumane.

Selection: The current ENVO solonetz owner carries a separate soil-microcosm graph. This field trial specifies the exact soil classification.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002255 | data/habitats/terrestrial/solonetz.yaml | generated | solonetz |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline closed-schema validation | passed | True | ENVO:00002255 | The original generated record passed. |
| Strict source validation | passed | True | ENVO:00002255 | The current solonetz record passed. |
| Native field graph | passed | True | ENVO:00002255 | The old and proposed graphs passed native overlay validation. |
| Scoped native projection | passed | True | ENVO:00002255 | Only this owner changed in a 3,218-owner projection. The projected record passed and all original graph and event bytes survive. |

## Scientific And Domain Assessments

### Explicit solonetz classification

identity: supported. Targets: ENVO:00002255.

The national soil classification and described profile identify the sampled soil as solonetz. The paper identifies the site, which is independent of the existing GOLD counts.

### Measured depth-specific field endpoint

evidence: supported. Targets: ENVO:00002255.

The combined field treatments had smaller mean ESP at 0–10 and 20–30 cm than did natural pasture. The comparison preserves the reported significance grouping and avoids assigning an isolated phosphogypsum effect.

### Prior laboratory evidence and finding lineage

graph: supported. Targets: ENVO:00002255.

A second graph can represent the Kumane field comparison while retaining the Da’an nitrogen response and the resolved joint F43 finding.

## Findings

### F1: A classified solonetz field trial supports a depth-specific exchangeable sodium comparison

minor / open / confirmed; issue key: solonetz-kumane-field-reclamation-exchangeable-sodium.

The existing solonetz laboratory graph concerns net oxidized nitrogen. At Kumane the authors measured exchangeable sodium percentage in natural pasture and two reclaimed field variants after 15 years.

## Recommended Actions And Acceptance Checks

### A1

Append the Kumane field treatment and the measured ESP comparison as an independent graph.

- Verify soil classification, treatment package and sampled depths in Methods and the means and significance groups in Table 7.
- Preserve the laboratory graph and its existing event history, then force the owner canary and validate the result.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/solonetz.yaml; Complete generated record, GOLD attestations, ENVO definition, Sun graph and events | supports | The original soil parent and four GOLD organism assertions are retained. The existing Da’an laboratory study evaluates net oxidized nitrogen accumulation. |
| E2 | https://www.cropj.com/belic_6_10_2012_1471_1480.pdf; Belić et al. (2012), p. 1477, Site location and sampling, Soil treatment and Laboratory analyses | supports | The authors classify the Kumane soil as typical, non-saline, medium-deep solonetz. Under natural rainfall the two reclaimed variants combined phosphogypsum, drains and loosening. The control was natural pasture. They sampled soil by 10 cm depth intervals. |
| E3 | https://www.cropj.com/belic_6_10_2012_1471_1480.pdf; Belić et al. (2012), p. 1478, Table 7, legend and ESP calculation | supports | Control and the two reclaimed variants had mean ESP of 17.56, 9.53 and 6.22% at 0–10 cm and 22.75, 10.64 and 7.20% at 20–30 cm. Control and treatments fall into different within-depth significance groups at those depths. All three share a group at 40–50 cm. |
| E4 | reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml; Joint soil-class controlled-assay finding F43 and its F2 predecessors | supports | The completed three-owner application review resolved the earlier laboratory-assay finding. The field comparison has its own source and scope. |
| E5 | data/raw/gold_ecosystem_paths.tsv; Environmental &gt; Terrestrial &gt; Soil &gt; Solonetz | supports | Two frozen GOLD IDs contribute to the path represented by the existing native solonetz record. |

## Limits And Additional Notes

- The study compares managed field variants with a natural pasture endpoint after fifteen years. Individual contributions of phosphogypsum, drainage, soil loosening and land management are unresolved.
- The depth intervals are geometric layers within the site profile. No treated interval is equated with a single genetic horizon. The field design does not establish the number of independent replicate plots or within-plot before/after observations.
- ESP is calculated from exchangeable Na and CEC measured in the sampled soil. The graph does not substitute sodium adsorption ratio or a sodium mass flux.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T190503Z-kumane-solonetz-field-reclamation
kind: record
repository: CultureBotAI/HabitatMech
title: Exchangeable sodium in the Kumane solonetz field trial
started_at: '2026-12-15T19:03:03.076321Z'
finished_at: '2026-12-15T19:05:03.617329Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the journal PDF and checked the printed Table
    7 against its legend and Methods. A second reader independently verified the location,
    treatment combinations, depths, values and significance-group labels.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/solonetz.yaml
    sha256: 7e1a6c732d94c71a93e5183c5e0ee85c5416fd8014155edb53b1da375237e94c
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/terrestrial/solonetz.yaml
    sha256: 587e9e492b463602fedc287bd041c85d95c5be951072600d869b9d870b9b2a52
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
  - path: reviews/structured/20261211T113302Z-leptosol-eutric-solonetz-assays/review.yaml
    sha256: 02be5a2ecafa5f5d4191a53bc5e9190c7504c41e7e1983c682af0f7694b48ef3
    role: context
  - path: reviews/structured/20261211T124329Z-leptosol-eutric-solonetz-rebased/review.yaml
    sha256: 97312dc19fe3fc99cac9f0b1db368ecb73f6fa33ad96caf14740931053a3099f
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
targets:
- target_id: ENVO:00002255
  path: data/habitats/terrestrial/solonetz.yaml
  kind: generated
  label: solonetz
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative solonetz graph overlay
scope:
  description: Exchangeable sodium percentage after 15 years of combined field reclamation
    on typical solonetz at Kumane.
  selection: The current ENVO solonetz owner carries a separate soil-microcosm graph.
    This field trial specifies the exact soil classification.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002255
summary: Natural pasture and the two reclamation variants differed in measured exchangeable
  sodium percentage at 0–10 and 20–30 cm. The three variants shared a significance
  group at 40–50 cm.
checks:
- check_id: C1
  name: Baseline closed-schema validation
  command: just validate data/habitats/terrestrial/solonetz.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The original generated record passed.
- check_id: C2
  name: Strict source validation
  command: just validate-strict data/habitats/terrestrial/solonetz.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The current solonetz record passed.
- check_id: C3
  name: Native field graph
  command: just validate-causal .temp/kumane-solonetz/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The old and proposed graphs passed native overlay validation.
- check_id: C4
  name: Scoped native projection
  command: just validate-strict .temp/kumane-solonetz/solonetz.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: Only this owner changed in a 3,218-owner projection. The projected record
    passed and all original graph and event bytes survive.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/solonetz.yaml
  locator: Complete generated record, GOLD attestations, ENVO definition, Sun graph
    and events
  summary: The original soil parent and four GOLD organism assertions are retained.
    The existing Da’an laboratory study evaluates net oxidized nitrogen accumulation.
  support: supports
  accessed_at: '2026-12-15T19:05:03.609742Z'
  snapshot_sha256: 587e9e492b463602fedc287bd041c85d95c5be951072600d869b9d870b9b2a52
- evidence_id: E2
  kind: primary_source
  reference: https://www.cropj.com/belic_6_10_2012_1471_1480.pdf
  locator: Belić et al. (2012), p. 1477, Site location and sampling, Soil treatment
    and Laboratory analyses
  summary: The authors classify the Kumane soil as typical, non-saline, medium-deep
    solonetz. Under natural rainfall the two reclaimed variants combined phosphogypsum,
    drains and loosening. The control was natural pasture. They sampled soil by 10
    cm depth intervals.
  support: supports
  accessed_at: '2026-12-15T19:05:03.609742Z'
  snapshot_sha256: b133f13579b206394d36c17f0d9f90d6224b4ffcb4f0090b0848f8ec6245f351
- evidence_id: E3
  kind: primary_source
  reference: https://www.cropj.com/belic_6_10_2012_1471_1480.pdf
  locator: Belić et al. (2012), p. 1478, Table 7, legend and ESP calculation
  summary: Control and the two reclaimed variants had mean ESP of 17.56, 9.53 and
    6.22% at 0–10 cm and 22.75, 10.64 and 7.20% at 20–30 cm. Control and treatments
    fall into different within-depth significance groups at those depths. All three
    share a group at 40–50 cm.
  support: supports
  accessed_at: '2026-12-15T19:05:03.609742Z'
  snapshot_sha256: b133f13579b206394d36c17f0d9f90d6224b4ffcb4f0090b0848f8ec6245f351
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
  locator: Joint soil-class controlled-assay finding F43 and its F2 predecessors
  summary: The completed three-owner application review resolved the earlier laboratory-assay
    finding. The field comparison has its own source and scope.
  support: supports
  accessed_at: '2026-12-15T19:05:03.609742Z'
  snapshot_sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
- evidence_id: E5
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Environmental > Terrestrial > Soil > Solonetz
  summary: Two frozen GOLD IDs contribute to the path represented by the existing
    native solonetz record.
  support: supports
  accessed_at: '2026-12-15T19:05:03.609742Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
assessments:
- assessment_id: A1
  area: identity
  topic: Explicit solonetz classification
  outcome: supported
  evidence_ids:
  - E1
  - E2
  - E5
  target_ids:
  - ENVO:00002255
  summary: The national soil classification and described profile identify the sampled
    soil as solonetz. The paper identifies the site, which is independent of the existing
    GOLD counts.
- assessment_id: A2
  area: evidence
  topic: Measured depth-specific field endpoint
  outcome: supported
  evidence_ids:
  - E2
  - E3
  target_ids:
  - ENVO:00002255
  summary: The combined field treatments had smaller mean ESP at 0–10 and 20–30 cm
    than did natural pasture. The comparison preserves the reported significance grouping
    and avoids assigning an isolated phosphogypsum effect.
- assessment_id: A3
  area: graph
  topic: Prior laboratory evidence and finding lineage
  outcome: supported
  evidence_ids:
  - E1
  - E4
  target_ids:
  - ENVO:00002255
  summary: A second graph can represent the Kumane field comparison while retaining
    the Da’an nitrogen response and the resolved joint F43 finding.
findings:
- finding_id: F1
  issue_key: solonetz-kumane-field-reclamation-exchangeable-sodium
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: A classified solonetz field trial supports a depth-specific exchangeable
    sodium comparison
  description: The existing solonetz laboratory graph concerns net oxidized nitrogen.
    At Kumane the authors measured exchangeable sodium percentage in natural pasture
    and two reclaimed field variants after 15 years.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002255
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative solonetz graph overlay
actions:
- action_id: A1
  description: Append the Kumane field treatment and the measured ESP comparison as
    an independent graph.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002255
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative solonetz graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify soil classification, treatment package and sampled depths in Methods and
    the means and significance groups in Table 7.
  - Preserve the laboratory graph and its existing event history, then force the owner
    canary and validate the result.
limitations:
- The study compares managed field variants with a natural pasture endpoint after
  fifteen years. Individual contributions of phosphogypsum, drainage, soil loosening
  and land management are unresolved.
- The depth intervals are geometric layers within the site profile. No treated interval
  is equated with a single genetic horizon. The field design does not establish the
  number of independent replicate plots or within-plot before/after observations.
- ESP is calculated from exchangeable Na and CEC measured in the sampled soil. The
  graph does not substitute sodium adsorption ratio or a sodium mass flux.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: Preserves the distinct resolved joint laboratory-assay finding F43
    and its predecessors.
```
