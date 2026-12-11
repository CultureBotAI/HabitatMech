# Stem tuber-associated soil: experimental graph on the reconciled material identity

- Review: 20261211T123547Z-stem-tuber-soil-graph-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:35:47Z
- Finished UTC: 2026-12-11T12:35:47Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The qualified material identity and soil superclass are already supported. Add the previously inspected bounded experimental graph while preserving every current non-graph field.

## Scope And Provenance

Whole current material record, retained source semantics and the previously inspected primary experiment.

Selection: One of the eight existing soil-material owners receiving graph-only additions in the thirty-record projection.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.61fa6361ee | data/habitats/host_associated/soil__ecf8b046.yaml | generated | stem tuber-associated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Joint native projection and closed-schema writing | passed | True | habitatmech:GOLD.61fa6361ee | Observed terminal exit 0; this target changes only in causal_graphs and its entire private projection validates. |
| Committed baseline full quality gate | unavailable | True | habitatmech:GOLD.61fa6361ee | Running at the captured commit, without an observed terminal result. Fresh applied gates remain necessary. |

## Scientific And Domain Assessments

### Qualified soil and host organ

identity: supported. Targets: habitatmech:GOLD.61fa6361ee.

Retain the existing qualified soil identity, current native definition, soil superclass, source attribution and category. Only the experimental graph is added.

### Compound treatment and parallel outcomes

graph: supported. Targets: habitatmech:GOLD.61fa6361ee.

The selected combined-treatment contrast supports lower symptom score and soil pH. No component-specific, microbial-mediation or pH-to-disease edge is asserted.

### Original source assertion

provenance: supported. Targets: habitatmech:GOLD.61fa6361ee.

Source node5793, path, host category and the correct omission of zero-count fields remain intact.

## Findings

### F3: Measured pot-treatment responses are unrepresented

minor / open / confirmed; issue key: stem-tuber-soil-compound-amendment-response.

Add the contextual assay edge and two measured responses of the combined amendment. Do not convert pH, community profiles, soil/periderm gene counts or hypotheses about defense and antagonism into an untested mechanistic chain.

## Recommended Actions And Acceptance Checks

### A1

Add the inspected experimental graph to the current material owner.

- Preserve all current non-graph content and complete source observations.
- Record one actual ADD_CAUSAL_GRAPH event and one append-only session history; inspect the entire forced canary.
- Retain every intervention, endpoint and inference limitation from the inspected primary sources.
- Complete strict, causal, ontology, evidence, history, reproduction, site and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/soil__ecf8b046.yaml; Whole current record and frozen source attestation | supports | Upstream has already defined stem tuber-associated soil with soil ENVO:00001998 as its sole broader parent. The bare Soil exact alias is absent, and the source has an ITEM review. No experimental graph is present. Complete original source observations remain [{"source": "GOLD", "source_id": "gold.ecosystem:5793", "source_label": "Soil", "source_path": "Host-associated &gt; Plants &gt; Rhizome &gt; Stem tuber &gt; Soil"}]. |
| E2 | https://www.ebi.ac.uk/ols4/api/search?q=tuberosphere%20soil&amp;ontology=envo&amp;rows=100; Whole bounded ENVO response and pinned soil/host-organ context | supports | The exact query returns zero results, which is not exhaustive ontology absence. The source concept remains minted with soil as genus and the host organ as context. No exact synonym equates every stem-tuber-associated soil with the paper-specific sampled tuberosphere layer. This earlier bounded authority observation is retained as context. The current qualified material definition already supplies the soil genus; no additional definition or parent guard is proposed. |
| E3 | https://doi.org/10.1093/femsec/fiw206; Sarikhani et al. 2017, original publisher Methods, Results and Discussion | supports | Agria potatoes grew in 12 L field-buried pots, with five replicates per treatment. The selected contrast adds peat plus DTPA-chelated iron to conducive soil versus the same unamended soil. Samples were taken at 89 days. The 3 mm tuberosphere soil and approximately 1 mm periderm were sampled separately; no pathogen abundance, expression or mediation result is inferred. |
| E4 | https://doi.org/10.1093/femsec/fiw206; Original Figure 1A-B, visually inspected, and accompanying caption/Results | supports | The combined treatment lowers common-scab severity and soil pH relative to the conducive-soil control, each P &lt; 0.001. Bars summarize five replicates with SD. These are two parallel treatment responses. The naturally suppressive soil is a separate reference group, and neither individual amendment is isolated by the selected combined-treatment contrast. |
| E5 | .temp/soil-causal-20261210/material-eight-rebased-proof.json; Graph-only current-record rebase and complete joint native projection | supports | The current private proof adds only causal_graphs to this record. Every current non-graph field remains exact, including identity, definition, category, source observations and prior history. The complete thirty-record projection also passes. The former five-operation identity-and-graph plan is superseded; this target now requires one graph addition and one session history. |

## Limits And Additional Notes

- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Earlier private identity changes are obsolete after compatible upstream curation. No maintained mutation or completion credit is claimed.
- Same-agent scientific assessment, not independent peer review.
- The complete original publisher Methods, Results and Discussion and original Figure1 were inspected. Supplementary tables were not acquired; the graph uses only directly inspected comparisons and statistics.
- Five replicate pots are reported; treatment randomization is not described in the inspected Methods.
- Peat and the chelated-iron formulation change together in the selected contrast. No elemental-iron dose or one-component effect is inferred.
- The nine-degree symptom score is an organism phenotype; pH is a separate soil parameter. Their parallel responses do not prove mediation.
- Soil and periderm DNA results differ, and some Discussion language is inconsistent with the specific Results. Neither pathogen killing nor a soil gene-count decline is asserted.
- The 3 mm tuberosphere layer is an experimental sampling definition, not a universal boundary of the broader source concept.
- The bounded OLS query and ignored-inclusive exact-phrase search of pinned terms, curation definitions and structured-review YAML do not establish exhaustive ontology or literature absence.
- All-rights-reserved original HTML and figure remain local. OLS registration receipts report durable local objects with Drive publication pending.
- Previously inspected primary-source science and its original acquisition times and hashes are retained. Upstream publication notes were not freshly re-reviewed. The committed baseline quality gate remains running; actual application, one graph event, one session history and fresh applied gates remain required.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T123547Z-stem-tuber-soil-graph-rebased
kind: record
repository: CultureBotAI/HabitatMech
title: 'Stem tuber-associated soil: experimental graph on the reconciled material
  identity'
started_at: '2026-12-11T12:35:47Z'
finished_at: '2026-12-11T12:35:47Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The qualified material identity and soil superclass are already supported.
  Add the previously inspected bounded experimental graph while preserving every current
  non-graph field.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/host_associated/soil__ecf8b046.yaml
    sha256: 8bc04dd9fcb8bf9b43dd734db79607e1d22c873d19139adc88432f8f7f354e22
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.61fa6361ee
  path: data/habitats/host_associated/soil__ecf8b046.yaml
  label: stem tuber-associated soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Proposed bounded experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Current qualified material definition
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Reviewed source identity
scope:
  description: Whole current material record, retained source semantics and the previously
    inspected primary experiment.
  selection: One of the eight existing soil-material owners receiving graph-only additions
    in the thirty-record projection.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.61fa6361ee
  exclusions:
  - target: Other records and upstream publication notes
    reason: The structural joint proof is not a fresh scientific review of their full
      content.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/soil__ecf8b046.yaml
  locator: Whole current record and frozen source attestation
  summary: 'Upstream has already defined stem tuber-associated soil with soil ENVO:00001998
    as its sole broader parent. The bare Soil exact alias is absent, and the source
    has an ITEM review. No experimental graph is present. Complete original source
    observations remain [{"source": "GOLD", "source_id": "gold.ecosystem:5793", "source_label":
    "Soil", "source_path": "Host-associated > Plants > Rhizome > Stem tuber > Soil"}].'
  accessed_at: '2026-12-11T12:35:47Z'
  support: supports
  snapshot_sha256: 8bc04dd9fcb8bf9b43dd734db79607e1d22c873d19139adc88432f8f7f354e22
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/search?q=tuberosphere%20soil&ontology=envo&rows=100
  locator: Whole bounded ENVO response and pinned soil/host-organ context
  summary: The exact query returns zero results, which is not exhaustive ontology
    absence. The source concept remains minted with soil as genus and the host organ
    as context. No exact synonym equates every stem-tuber-associated soil with the
    paper-specific sampled tuberosphere layer. This earlier bounded authority observation
    is retained as context. The current qualified material definition already supplies
    the soil genus; no additional definition or parent guard is proposed.
  accessed_at: '2026-12-11T10:34:54Z'
  support: supports
  snapshot_sha256: 8d33fdeb26a2d16294a3c5f4a7f444578bb462aa6036d45a15e9bfadfe47fbd2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiw206
  locator: Sarikhani et al. 2017, original publisher Methods, Results and Discussion
  summary: Agria potatoes grew in 12 L field-buried pots, with five replicates per
    treatment. The selected contrast adds peat plus DTPA-chelated iron to conducive
    soil versus the same unamended soil. Samples were taken at 89 days. The 3 mm tuberosphere
    soil and approximately 1 mm periderm were sampled separately; no pathogen abundance,
    expression or mediation result is inferred.
  accessed_at: '2026-12-11T10:34:54Z'
  support: supports
  snapshot_sha256: c1f346df9928520f4ed3d4356f490fb7b22d0ef052f47f94cf107798fda47723
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiw206
  locator: Original Figure 1A-B, visually inspected, and accompanying caption/Results
  summary: The combined treatment lowers common-scab severity and soil pH relative
    to the conducive-soil control, each P < 0.001. Bars summarize five replicates
    with SD. These are two parallel treatment responses. The naturally suppressive
    soil is a separate reference group, and neither individual amendment is isolated
    by the selected combined-treatment contrast.
  accessed_at: '2026-12-11T10:34:54Z'
  support: supports
  snapshot_sha256: a6cad9d3040e62733f8e7a9bcdfc525cbb047b6cbe954b87012c1ef953d5abd4
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/material-eight-rebased-proof.json
  locator: Graph-only current-record rebase and complete joint native projection
  summary: The current private proof adds only causal_graphs to this record. Every
    current non-graph field remains exact, including identity, definition, category,
    source observations and prior history. The complete thirty-record projection also
    passes. The former five-operation identity-and-graph plan is superseded; this
    target now requires one graph addition and one session history.
  accessed_at: '2026-12-11T12:35:47Z'
  support: supports
  snapshot_sha256: f37611ba6614da548ef53fa7e133886c642b3297e8ec1e01cb12f40d23921cbc
findings:
- finding_id: F3
  issue_key: stem-tuber-soil-compound-amendment-response
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Measured pot-treatment responses are unrepresented
  description: Add the contextual assay edge and two measured responses of the combined
    amendment. Do not convert pH, community profiles, soil/periderm gene counts or
    hypotheses about defense and antagonism into an untested mechanistic chain.
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative correction owner
  evidence_ids:
  - E3
  - E4
  - E5
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: The bounded experimental graph is enrichment under the active
    goal, not a universal schema requirement. Current identity and parent relationships
    are already supplied by compatible upstream curation.
checks:
- check_id: C1
  name: Joint native projection and closed-schema writing
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: Observed terminal exit 0; this target changes only in causal_graphs and
    its entire private projection validates.
- check_id: C2
  name: Committed baseline full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: Running at the captured commit, without an observed terminal result. Fresh
    applied gates remain necessary.
assessments:
- assessment_id: A1
  area: identity
  topic: Qualified soil and host organ
  outcome: supported
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain the existing qualified soil identity, current native definition,
    soil superclass, source attribution and category. Only the experimental graph
    is added.
- assessment_id: A2
  area: graph
  topic: Compound treatment and parallel outcomes
  outcome: supported
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The selected combined-treatment contrast supports lower symptom score and
    soil pH. No component-specific, microbial-mediation or pH-to-disease edge is asserted.
- assessment_id: A3
  area: provenance
  topic: Original source assertion
  outcome: supported
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  evidence_ids:
  - E1
  - E5
  summary: Source node5793, path, host category and the correct omission of zero-count
    fields remain intact.
actions:
- action_id: A1
  description: Add the inspected experimental graph to the current material owner.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Bounded experimental graph
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all current non-graph content and complete source observations.
  - Record one actual ADD_CAUSAL_GRAPH event and one append-only session history;
    inspect the entire forced canary.
  - Retain every intervention, endpoint and inference limitation from the inspected
    primary sources.
  - Complete strict, causal, ontology, evidence, history, reproduction, site and full
    quality gates; save a linked applied assessment.
limitations:
- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Earlier
  private identity changes are obsolete after compatible upstream curation. No maintained
  mutation or completion credit is claimed.
- Same-agent scientific assessment, not independent peer review.
- The complete original publisher Methods, Results and Discussion and original Figure1
  were inspected. Supplementary tables were not acquired; the graph uses only directly
  inspected comparisons and statistics.
- Five replicate pots are reported; treatment randomization is not described in the
  inspected Methods.
- Peat and the chelated-iron formulation change together in the selected contrast.
  No elemental-iron dose or one-component effect is inferred.
- The nine-degree symptom score is an organism phenotype; pH is a separate soil parameter.
  Their parallel responses do not prove mediation.
- Soil and periderm DNA results differ, and some Discussion language is inconsistent
  with the specific Results. Neither pathogen killing nor a soil gene-count decline
  is asserted.
- The 3 mm tuberosphere layer is an experimental sampling definition, not a universal
  boundary of the broader source concept.
- The bounded OLS query and ignored-inclusive exact-phrase search of pinned terms,
  curation definitions and structured-review YAML do not establish exhaustive ontology
  or literature absence.
- All-rights-reserved original HTML and figure remain local. OLS registration receipts
  report durable local objects with Drive publication pending.
- Previously inspected primary-source science and its original acquisition times and
  hashes are retained. Upstream publication notes were not freshly re-reviewed. The
  committed baseline quality gate remains running; actual application, one graph event,
  one session history and fresh applied gates remain required.
links:
- https://doi.org/10.1093/femsec/fiw206
```
