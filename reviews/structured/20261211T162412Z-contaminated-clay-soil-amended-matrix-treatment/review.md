# Contaminated clay soil: extractable petroleum response in an amended matrix

- Review: 20261211T162412Z-contaminated-clay-soil-amended-matrix-treatment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T16:23:03.920735Z
- Finished UTC: 2026-12-11T16:24:12Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A bounded graph records greater extractable-petroleum loss under a combined nutrient and surfactant treatment in an inoculated matrix derived from oily clay. The graph distinguishes the collected habitat from the amended assay material and does not equate extraction loss with microbial mineralization.

## Scope And Provenance

Whole target, exact authoritative rows, both proposed edges, original treatment and measurement Methods, Results and Figure 4, and complete projected components.

Selection: One contaminated clay-soil owner outside the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7f389946d7 | data/habitats/terrestrial/contaminated_clay_soil.yaml | generated | contaminated clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.7f389946d7 | Terminal exit 0; log SHA256 6761bcd9cc5ce0d0bc75cb0e280ed3d31ab8995d25d419b79eb7706434b257a9 |
| baseline-strict | passed | True | habitatmech:GOLD.7f389946d7 | Terminal exit 0; log SHA256 2cd66585575722a6498df312fe4e2cfc2220948a0dbd81e43ae6b9dad5f49ba9 |
| Complete native conservation proof | passed | True | habitatmech:GOLD.7f389946d7 | 3218 other complete concepts and all other target fields unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.7f389946d7 | Actual graph event/history, forced canary, regeneration and applied gates remain pending. |

## Scientific And Domain Assessments

### Clay-soil owner and prepared source material

identity: supported. Targets: habitatmech:GOLD.7f389946d7.

The owner remains contaminated clay soil. The studied mixture is explicitly prepared from that source material; it is not relabeled as pure clay soil or a representative field community. All native fields and source observations are conserved. Oily clay is one contaminant-specific example, not evidence for every contaminant. The same experiment is used in the narrower oil-contaminated clay-soil graph and is not independent replication.

### Matched treatment and direct operational endpoint

graph: supported. Targets: habitatmech:GOLD.7f389946d7.

The comparison holds modified-matrix and inoculum quantities constant while replacing water with a nutrient/surfactant package. The measured outcome is fractional extractable-TPH loss at 53 days. Component effects and microbial mediation remain unresolved.

### Measurement, chronology and source inconsistencies

evidence: supported. Targets: habitatmech:GOLD.7f389946d7.

No mineralization, sterile-control attribution or exact pairwise P value is inferred. The abstract/Results uncertainty mismatch is retained. Figure 4b cell-count peaks occur before the final sampling and are not converted into endpoint or mediation claims.

### Originals and historical-review continuity

provenance: supported. Targets: habitatmech:GOLD.7f389946d7.

Original JATS and Figure 4 are validated and locally registered under their explicit CC BY 4.0 license, with publication pending. Two earlier contaminated/creosote-soil reviews were inspected as historical context; this observation changes none of their dispositions.

## Findings

### F1: Contaminated clay soil lacks a bounded amended-matrix treatment graph

minor / open / confirmed; issue key: contaminated-clay-soil-extractable-petroleum-graph-gap.

Add the three-node, two-edge graph with explicit source-material transformation and operational extraction endpoint. Preserve both broader parents, all source observations and the historical exclusion retirement.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the single amended-clay treatment graph against the actual later base.

- Preserve native identity, both parents, nine ORGANISM assertions and append-only history.
- Append one actual ADD_CAUSAL_GRAPH event and one append-only history.
- Inspect both edges in a forced canary, retaining transformed-material and extractable-TPH scope.
- Pass causal, strict, evidence, history, reproduction, rendering and full QC gates, then save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole target and exact native decisions, definition, source rows and input retirement | supports | The current owner denotes contaminated clay soil with independent clay-soil and contaminated-soil parents and nine ORGANISM assertions. The earlier generic-record clay-parent exclusion is retired. Identity, source-label suppression and all historical observations are preserved. |
| E2 | https://doi.org/10.1038/s41598-021-88033-w; Original JATS Materials and methods and Tables 1-3 | supports | The selected M4/M5 comparison uses equal amounts of a 45% oily-clay, 45% sandy-soil and 10% cow-dung matrix plus bacterial solution. M5 substitutes the combined nutrient/surfactant solution for water. The initial reduction from 8.61% to 3.87% oil follows matrix dilution and is not degradation. |
| E3 | https://doi.org/10.1038/s41598-021-88033-w; Original Figure 4a and caption, visually inspected | supports | At the final 53-day point the reported extractable-TPH loss mean in M5 exceeds M4. Three parallel experiments and SD bars are reported. No separate pairwise significance or field-site replication is inferred. |
| E4 | https://doi.org/10.1038/s41598-021-88033-w; Original measurement Methods and Results, The change of soil components during bioremediation | supports | The response is derived from CCl4 extraction and FTIR. No sterile control or isotope carbon balance establishes mineralization or the microbial-only fraction. Soil temperature is not specified; 308 K is the inoculum culture condition. Abstract and Results differ in M5 uncertainty; other treatment arms have inconsistent bacterial-addition prose. The selected comparison remains explicitly specified in Table 1. |
| E5 | src/habitatmech/seed.py; Complete one-owner conservation proof | supports | Only causal_graphs changes. All 3218 other complete concepts and all other target fields are identical. Candidate causal and baseline strict checks plus the closed-schema projected write pass. |
| E6 | reviews/structured; Ignored-inclusive search using full and shortened identifier, slug, label and exact source path | supports | The exhaustive review-file search found two historical contaminated/creosote-soil reviews, each in YAML and Markdown. Their complete findings, targets and assessments were read. They concern ENVO:00002116 and former merged texture parents; this new graph for the separate clay owner does not supersede or resolve those observations. |

## Limits And Additional Notes

- Private preparation outside the frozen thirty-owner/twenty-eight-review application plans; no maintained changes, actual events/history or scientific-completion credit.
- Same-agent assessment, not independent peer review; original measurements were not reanalyzed.
- A sandy-soil/cow-dung mixture derived from oily clay does not establish the same treatment effect in unamended clay soil.
- The package includes multiple nutrients and surfactants; individual component and microbial-versus-abiotic contributions are not isolated.
- No separate pairwise significance, soil-incubation temperature, independent-site replication or carbon mass balance is invented.
- Original JATS and figure imports are hash-verified locally; Drive publication remains pending.
- Full clean-baseline QC remains active; actual application gates remain pending.
- This graph reuses the Li2021 M4/M5 experiment for the broader contaminated clay-soil owner. It does not constitute another experiment or support effects on all contaminants.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T162412Z-contaminated-clay-soil-amended-matrix-treatment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Contaminated clay soil: extractable petroleum response in an amended matrix'
started_at: '2026-12-11T16:23:03.920735Z'
finished_at: '2026-12-11T16:24:12Z'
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
summary: A bounded graph records greater extractable-petroleum loss under a combined
  nutrient and surfactant treatment in an inoculated matrix derived from oily clay.
  The graph distinguishes the collected habitat from the amended assay material and
  does not equate extraction loss with microbial mineralization.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/b_horizon_subsoil.yaml
    sha256: b0f78e33392da6a84a30cd6ae0f03ace7ec93e452a84be55f17dea755236483e
    role: context
  - path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    sha256: 3d258c419b8d78b1c70c0d3061b87543daca1c6f0b29e8aea7ec7c9a37a8652f
    role: context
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
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/contaminated_clay_soil.yaml
    sha256: 07c1e0fe1f2fc4ba0830e23d9764af47d31ab6added0a6d2d41b3b5ffb536b6a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.7f389946d7
  path: data/habitats/terrestrial/contaminated_clay_soil.yaml
  label: contaminated clay soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Native causal overlay to create
scope:
  description: Whole target, exact authoritative rows, both proposed edges, original
    treatment and measurement Methods, Results and Figure 4, and complete projected
    components.
  selection: One contaminated clay-soil owner outside the frozen thirty-owner application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7f389946d7
  exclusions:
  - target: Other treatment arms, specific taxa or enzymes, toxicity and field remediation
    reason: They are distinct comparisons or require additional causal and material
      support. The selected M4/M5 response does not establish these claims.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole target and exact native decisions, definition, source rows and input
    retirement
  summary: The current owner denotes contaminated clay soil with independent clay-soil
    and contaminated-soil parents and nine ORGANISM assertions. The earlier generic-record
    clay-parent exclusion is retired. Identity, source-label suppression and all historical
    observations are preserved.
  accessed_at: '2026-12-11T16:24:12Z'
  support: supports
  snapshot_sha256: 4f1dcc567a18b74bf24732ce61bad3ff091822dd3c6d4d1d1b7f423d2fe8edc9
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-021-88033-w
  locator: Original JATS Materials and methods and Tables 1-3
  summary: The selected M4/M5 comparison uses equal amounts of a 45% oily-clay, 45%
    sandy-soil and 10% cow-dung matrix plus bacterial solution. M5 substitutes the
    combined nutrient/surfactant solution for water. The initial reduction from 8.61%
    to 3.87% oil follows matrix dilution and is not degradation.
  accessed_at: '2026-12-11T16:24:12Z'
  support: supports
  snapshot_sha256: bc562a7d6d01658635eec54868a687ccdd5c3b82492f1e2655aa828aaabbd35c
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-021-88033-w
  locator: Original Figure 4a and caption, visually inspected
  summary: At the final 53-day point the reported extractable-TPH loss mean in M5
    exceeds M4. Three parallel experiments and SD bars are reported. No separate pairwise
    significance or field-site replication is inferred.
  accessed_at: '2026-12-11T16:24:12Z'
  support: supports
  snapshot_sha256: cd49772dda7819d1d937e9d1c5b5bf5431b13b5eaa0d857c92b86aba03216f15
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-021-88033-w
  locator: Original measurement Methods and Results, The change of soil components
    during bioremediation
  summary: The response is derived from CCl4 extraction and FTIR. No sterile control
    or isotope carbon balance establishes mineralization or the microbial-only fraction.
    Soil temperature is not specified; 308 K is the inoculum culture condition. Abstract
    and Results differ in M5 uncertainty; other treatment arms have inconsistent bacterial-addition
    prose. The selected comparison remains explicitly specified in Table 1.
  accessed_at: '2026-12-11T16:24:12Z'
  support: supports
  snapshot_sha256: bc562a7d6d01658635eec54868a687ccdd5c3b82492f1e2655aa828aaabbd35c
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete one-owner conservation proof
  summary: Only causal_graphs changes. All 3218 other complete concepts and all other
    target fields are identical. Candidate causal and baseline strict checks plus
    the closed-schema projected write pass.
  accessed_at: '2026-12-11T16:24:12Z'
  support: supports
  snapshot_sha256: ea7f6f427e9e902004c3dcebbeb82bb451d379c2e15200406b480c73577e96bb
- evidence_id: E6
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive search using full and shortened identifier, slug, label
    and exact source path
  summary: The exhaustive review-file search found two historical contaminated/creosote-soil
    reviews, each in YAML and Markdown. Their complete findings, targets and assessments
    were read. They concern ENVO:00002116 and former merged texture parents; this
    new graph for the separate clay owner does not supersede or resolve those observations.
  accessed_at: '2026-12-11T16:24:12Z'
  support: supports
  snapshot_sha256: 5469b2ec86b95454a9c8c48f04d27c3423f3667ab2806444c3a17c7c11656cec
findings:
- finding_id: F1
  issue_key: contaminated-clay-soil-extractable-petroleum-graph-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Contaminated clay soil lacks a bounded amended-matrix treatment graph
  description: Add the three-node, two-edge graph with explicit source-material transformation
    and operational extraction endpoint. Preserve both broader parents, all source
    observations and the historical exclusion retirement.
  target_ids:
  - habitatmech:GOLD.7f389946d7
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; no structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/contaminated-clay-soil-drafts/contaminated_clay_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: Terminal exit 0; log SHA256 6761bcd9cc5ce0d0bc75cb0e280ed3d31ab8995d25d419b79eb7706434b257a9
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/contaminated_clay_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: Terminal exit 0; log SHA256 2cd66585575722a6498df312fe4e2cfc2220948a0dbd81e43ae6b9dad5f49ba9
- check_id: C3
  name: Complete native conservation proof
  command: uv run python .temp/soil-causal-20261210/prove_contaminated_clay_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: 3218 other complete concepts and all other target fields unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: Actual graph event/history, forced canary, regeneration and applied gates
    remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Clay-soil owner and prepared source material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7f389946d7
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The owner remains contaminated clay soil. The studied mixture is explicitly
    prepared from that source material; it is not relabeled as pure clay soil or a
    representative field community. All native fields and source observations are
    conserved. Oily clay is one contaminant-specific example, not evidence for every
    contaminant. The same experiment is used in the narrower oil-contaminated clay-soil
    graph and is not independent replication.
- assessment_id: A2
  area: graph
  topic: Matched treatment and direct operational endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7f389946d7
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The comparison holds modified-matrix and inoculum quantities constant while
    replacing water with a nutrient/surfactant package. The measured outcome is fractional
    extractable-TPH loss at 53 days. Component effects and microbial mediation remain
    unresolved.
- assessment_id: A3
  area: evidence
  topic: Measurement, chronology and source inconsistencies
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7f389946d7
  evidence_ids:
  - E3
  - E4
  summary: No mineralization, sterile-control attribution or exact pairwise P value
    is inferred. The abstract/Results uncertainty mismatch is retained. Figure 4b
    cell-count peaks occur before the final sampling and are not converted into endpoint
    or mediation claims.
- assessment_id: A4
  area: provenance
  topic: Originals and historical-review continuity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7f389946d7
  evidence_ids:
  - E2
  - E3
  - E4
  - E6
  summary: Original JATS and Figure 4 are validated and locally registered under their
    explicit CC BY 4.0 license, with publication pending. Two earlier contaminated/creosote-soil
    reviews were inspected as historical context; this observation changes none of
    their dispositions.
actions:
- action_id: A1
  description: Re-prove and apply the single amended-clay treatment graph against
    the actual later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.7f389946d7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve native identity, both parents, nine ORGANISM assertions and append-only
    history.
  - Append one actual ADD_CAUSAL_GRAPH event and one append-only history.
  - Inspect both edges in a forced canary, retaining transformed-material and extractable-TPH
    scope.
  - Pass causal, strict, evidence, history, reproduction, rendering and full QC gates,
    then save a linked applied assessment.
limitations:
- Private preparation outside the frozen thirty-owner/twenty-eight-review application
  plans; no maintained changes, actual events/history or scientific-completion credit.
- Same-agent assessment, not independent peer review; original measurements were not
  reanalyzed.
- A sandy-soil/cow-dung mixture derived from oily clay does not establish the same
  treatment effect in unamended clay soil.
- The package includes multiple nutrients and surfactants; individual component and
  microbial-versus-abiotic contributions are not isolated.
- No separate pairwise significance, soil-incubation temperature, independent-site
  replication or carbon mass balance is invented.
- Original JATS and figure imports are hash-verified locally; Drive publication remains
  pending.
- Full clean-baseline QC remains active; actual application gates remain pending.
- This graph reuses the Li2021 M4/M5 experiment for the broader contaminated clay-soil
  owner. It does not constitute another experiment or support effects on all contaminants.
links:
- https://doi.org/10.1038/s41598-021-88033-w
- https://pubmed.ncbi.nlm.nih.gov/33958612/
- reviews/structured/20261210T181311Z-contaminated-creosote-soil-causal-assessment/review.yaml
- reviews/structured/20261210T182215Z-contaminated-creosote-applied-graph-assessment/review.yaml
```
