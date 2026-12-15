# Field design of the Drift Creek gravel-bar tracer comparison

- Review: 20261215T111232Z-gravel-bar-field-coinjection
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:08:00Z
- Finished UTC: 2026-12-15T11:12:32.560713Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The measured endpoint can be retained with a more precise field-study label and a title that identifies the combined treatment.

## Scope And Provenance

The treatment and source-type labels on the existing gravel-bar graph.

Selection: Existing gravel-bar experiment selected for reassessment of its treatment wording and study classification. The ignored-inclusive search of maintained overlays found one overlay citing the DOI.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000167 | data/habitats/aquatic/bar.yaml | generated | bar |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Exact graph comparison | passed | True | ENVO:00000167 | The committed generated graph equals its maintained overlay. The proposal changes only its title, description, two study classifications and the obsolete classification sentence. |
| Candidate overlay schema validation | passed | True | ENVO:00000167 | The native scoped command passed on the selected input. |
| Committed habitat strict validation | passed | True | ENVO:00000167 | The native scoped command passed on the selected input. |

## Scientific And Domain Assessments

### Treatment attribution

evidence: concern. Targets: ENVO:00000167.

The measured change occurred during a field co-injection following the reference period. The three wells provide observations within one bar.

### Receiving wells and measured endpoint

scope: supported. Targets: ENVO:00000167.

The axes of Figure 5 and Table 2 identify K2, K3 and J2. Their dissolved nitrogen-gas isotope enrichment rises during the co-injection period. The isotope signal is a field measurement from one bar.

## Findings

### F1: The graph title and study classification obscure the field comparison

minor / open / confirmed; issue key: gravel-bar-field-coinjection-evidence-design.

The summary title attributes the increase to acetate alone although acetate and bromide were added together in a fixed second period. Both evidence items describe an in situ experiment but use OTHER.

## Recommended Actions And Acceptance Checks

### R1

Name the combined field treatment in the graph heading and classify the site and response evidence as FIELD_STUDY.

- Preserve the treatment node, isotope endpoint, graph and edge identifiers, and within-site limits.
- Check the generated record against the reviewed graph and append the native curation event and session history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1029/2011JG001730; Methods 2.1–2.2, Figure 5 and Table 2, Results 3.3 | supports | One instrumented lateral gravel bar received labelled nitrate in both periods, with sodium acetate and potassium bromide added together in the second period. Dissolved nitrogen-gas isotope enrichment increased in the three hydraulically connected receiving wells. |
| E2 | docs/EVIDENCE_ASSESSMENT.md; Study and data-source values | supports | FIELD_STUDY covers measurements in natural systems. Here the injection and observations occurred within the streambed. |
| E3 | curation/causal_graphs/bar.yaml; Graph title, description and both edge evidence items | supports | Both evidence items use OTHER. The title singles out acetate. The treatment node and evidence notes already describe the co-injection and the limits of repeated measurements in one bar. |
| E4 | reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml; Findings F10 and F11 for ENVO:00000167 | context_only | The unequal synonym scopes remain an open family. The earlier field-tracer graph addition was verified and resolved. The proposed treatment wording and study-design classification have a separate issue key. |

## Limits And Additional Notes

- Fixed treatment order limits attribution of the change to any single component. The isotope enrichment is a signal of labelled nitrogen-gas production in the receiving wells.
- The existing synonym-scope finding retains its open status at F10 of the linked prior review. The original graph-addition finding F11 remains resolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T111232Z-gravel-bar-field-coinjection
kind: record
repository: CultureBotAI/HabitatMech
skill: .claude/skills/curate-causal-graphs/SKILL.md
title: Field design of the Drift Creek gravel-bar tracer comparison
started_at: '2026-12-15T11:08:00Z'
finished_at: '2026-12-15T11:12:32.560713Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: A second agent checked the local original article, Figure 5
    and Table 2 against the session’s proposed edit. The scientific review remains
    a self-review by the curation session.
scientific_review: true
completion: completed
verdict: needs_curation
summary: The measured endpoint can be retained with a more precise field-study label
  and a title that identifies the combined treatment.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bar.yaml
    sha256: f71bace5e47bb8e94219e50bbcc45eb794216a2672d3671ce199100603d77a07
    role: context
  - path: data/habitats/aquatic/bar.yaml
    sha256: f34967ba84caa9f6739531f9e76ed8f50d385060e9d87de1c916eb594717f908
    role: target
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00000167
  label: bar
  kind: generated
  path: data/habitats/aquatic/bar.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bar.yaml
    role: Maintained gravel-bar mechanism graph
scope:
  description: The treatment and source-type labels on the existing gravel-bar graph.
  selection: Existing gravel-bar experiment selected for reassessment of its treatment
    wording and study classification. The ignored-inclusive search of maintained overlays
    found one overlay citing the DOI.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000167
checks:
- check_id: C1
  name: Exact graph comparison
  status: passed
  required: true
  target_ids:
  - ENVO:00000167
  summary: The committed generated graph equals its maintained overlay. The proposal
    changes only its title, description, two study classifications and the obsolete
    classification sentence.
- check_id: C2
  name: Candidate overlay schema validation
  required: true
  status: passed
  target_ids:
  - ENVO:00000167
  command: just validate-causal .temp/bar-field/candidate.yaml
  exit_code: 0
  summary: The native scoped command passed on the selected input.
- check_id: C3
  name: Committed habitat strict validation
  required: true
  status: passed
  target_ids:
  - ENVO:00000167
  command: just validate-strict data/habitats/aquatic/bar.yaml --out .temp/bar-field/baseline-strict.tsv
  exit_code: 0
  summary: The native scoped command passed on the selected input.
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1029/2011JG001730
  locator: Methods 2.1–2.2, Figure 5 and Table 2, Results 3.3
  accessed_at: '2026-12-15T11:10:40Z'
  support: supports
  snapshot_sha256: 725f7b6440d509657790a7720fd6cf677dcba02c8bc1b98d70ef33d1ad60b026
  summary: One instrumented lateral gravel bar received labelled nitrate in both periods,
    with sodium acetate and potassium bromide added together in the second period.
    Dissolved nitrogen-gas isotope enrichment increased in the three hydraulically
    connected receiving wells.
- evidence_id: E2
  kind: authority
  reference: docs/EVIDENCE_ASSESSMENT.md
  locator: Study and data-source values
  accessed_at: '2026-12-15T11:10:40Z'
  support: supports
  snapshot_sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
  summary: FIELD_STUDY covers measurements in natural systems. Here the injection
    and observations occurred within the streambed.
- evidence_id: E3
  kind: record_content
  reference: curation/causal_graphs/bar.yaml
  locator: Graph title, description and both edge evidence items
  accessed_at: '2026-12-15T11:10:40Z'
  support: supports
  snapshot_sha256: f71bace5e47bb8e94219e50bbcc45eb794216a2672d3671ce199100603d77a07
  summary: Both evidence items use OTHER. The title singles out acetate. The treatment
    node and evidence notes already describe the co-injection and the limits of repeated
    measurements in one bar.
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
  locator: Findings F10 and F11 for ENVO:00000167
  accessed_at: '2026-12-15T11:12:32.560713Z'
  support: context_only
  snapshot_sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
  summary: The unequal synonym scopes remain an open family. The earlier field-tracer
    graph addition was verified and resolved. The proposed treatment wording and study-design
    classification have a separate issue key.
assessments:
- assessment_id: A1
  area: evidence
  topic: Treatment attribution
  outcome: concern
  target_ids:
  - ENVO:00000167
  evidence_ids:
  - E1
  - E3
  summary: The measured change occurred during a field co-injection following the
    reference period. The three wells provide observations within one bar.
- assessment_id: A2
  area: scope
  topic: Receiving wells and measured endpoint
  outcome: supported
  target_ids:
  - ENVO:00000167
  evidence_ids:
  - E1
  - E2
  summary: The axes of Figure 5 and Table 2 identify K2, K3 and J2. Their dissolved
    nitrogen-gas isotope enrichment rises during the co-injection period. The isotope
    signal is a field measurement from one bar.
findings:
- finding_id: F1
  issue_key: gravel-bar-field-coinjection-evidence-design
  title: The graph title and study classification obscure the field comparison
  description: The summary title attributes the increase to acetate alone although
    acetate and bromide were added together in a fixed second period. Both evidence
    items describe an in situ experiment but use OTHER.
  category: evidence
  severity: minor
  certainty: confirmed
  status: open
  target_ids:
  - ENVO:00000167
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bar.yaml
    role: Maintained gravel-bar mechanism graph
  evidence_ids:
  - E1
  - E2
  - E3
  field_paths:
  - causal_graphs.title
  - causal_graphs.description
  - causal_graphs.edges.evidence.evidence_source
  rule_id: docs/EVIDENCE_ASSESSMENT.md; docs/CURATION.md
  native_severity: minor
  normalization_reason: The change qualifies a measured response and its study classification.
    The cited intervention and observed endpoint already appear in the graph.
actions:
- action_id: R1
  description: Name the combined field treatment in the graph heading and classify
    the site and response evidence as FIELD_STUDY.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000167
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bar.yaml
    role: Maintained gravel-bar mechanism graph
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve the treatment node, isotope endpoint, graph and edge identifiers, and
    within-site limits.
  - Check the generated record against the reviewed graph and append the native curation
    event and session history.
limitations:
- Fixed treatment order limits attribution of the change to any single component.
  The isotope enrichment is a signal of labelled nitrogen-gas production in the receiving
  wells.
- The existing synonym-scope finding retains its open status at F10 of the linked
  prior review. The original graph-addition finding F11 remains resolved.
links:
- reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
- https://doi.org/10.1029/2011JG001730
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: Earlier disposition of the graph-addition and synonym-scope families
    on this owner.
```
