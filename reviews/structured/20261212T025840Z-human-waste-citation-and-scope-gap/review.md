# Human waste: unrelated definition citations and unresolved source scope

- Review: 20261212T025840Z-human-waste-citation-and-scope-gap
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T02:36:00Z
- Finished UTC: 2026-12-12T02:58:40Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Both active definition references identify unrelated publications. The current fecal-only definition and exact night-soil synonym lack an established source-level crosswalk in the inspected evidence. Preserve the exact owner and defer a fecal-treatment graph while the definition is adjudicated.

## Scope And Provenance

Whole current owner, exact native rows and parent context, full prior review, verified bibliographic identities and inspected abstracts; bounded issue and local-source searches.

Selection: One graphless owner retained in the frozen soil-related inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0fd615b360 | data/habitats/engineered/human_waste.yaml | generated | human solid excreta waste |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current schema validation | passed | True | habitatmech:GOLD.0fd615b360 | Actual terminal exit 0; structural validity does not establish definition support. |
| Current strict validation | passed | True | habitatmech:GOLD.0fd615b360 | Actual terminal exit 0; structural validity does not establish definition support. |
| Native source provenance | passed | True | habitatmech:GOLD.0fd615b360 | All captured inputs equal the committed 69588b4 snapshot and current bytes. |
| Current complete repository gate | skipped | True | habitatmech:GOLD.0fd615b360 | The separate full-QC run is not yet a terminal result for this assessment. No scientific completion is inferred. |
| Original source-category extension | unavailable | False | habitatmech:GOLD.0fd615b360 | Current exact source rows have zero counters and no exact-path BioSample or triad row. Original assertion-level membership was not reconstructed; this is not a global source-absence claim. |

## Scientific And Domain Assessments

### Bibliographic identity and claim support

evidence: concern. Targets: habitatmech:GOLD.0fd615b360.

The cited publications are unrelated to the native definition and are not a matched PMID/DOI pair.

### Fecal-only scope and exact night-soil synonym

identity: concern. Targets: habitatmech:GOLD.0fd615b360.

Source-qualified solid waste remains the resolved owner. The later narrower extension needs positive source evidence; it cannot be justified by a generic feces experiment.

### Source counts and descendant context

provenance: supported. Targets: habitatmech:GOLD.0fd615b360.

Keep the minted identifier, node 5898 source path and zero-count omission. Descendant node 5900 counts are distinct and are not transferred upward.

### Mechanistic enrichment

graph: unknown. Targets: habitatmech:GOLD.0fd615b360.

Fecal-sanitation experiments exist as research leads, but the owner extension is unresolved. No graph, mediator or completion credit is added.

## Findings

### F1: Active definition evidence cites two unrelated publications

major / open / confirmed; issue key: gold-0fd615b360-unrelated-definition-citations.

Both current curation rows cite shrimp-infection and river-engineering research as support for a human solid-excreta definition. The PMID and DOI refer to different papers; neither supports the asserted source interpretation.

### F2: The source-level basis for fecal-only scope remains unestablished

major / open / confirmed; issue key: gold-0fd615b360-fecal-only-definition-scope.

The later definition and exact night-soil synonym narrow a source whose prior review left its extension unresolved. Current source rows and the two unrelated citations do not supply the missing crosswalk. This finding concerns insufficient support, not proof that the fecal interpretation is false.

## Recommended Actions And Acceptance Checks

### A1

Correct active citation claims through the maintained decision and definition notes after resolving the intended source interpretation.

- Verify replacement publication identities and read the exact supporting source passages.
- Retain original references in immutable review/history provenance; do not rewrite committed history.
- Append actual curation events and session history, regenerate and inspect the complete target, and pass required repository gates.

### A2

Recover authoritative category or original member context to adjudicate the definition and synonym scope before adding an experiment.

- Distinguish fecal excreta, broader human-generated refuse, processing environment and compost product using source-level evidence.
- Preserve source identity and zero-count semantics; do not inherit descendant assertions.
- If scope remains unresolved, retain the evidence gap and defer the causal graph.
- Review any supported definition/parent change through forced canaries, complete regeneration, products, ontology correspondence and QC.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/human_waste.yaml; Whole current record and exact maintained decision, definition, source, parent and PATHS rows | supports | The October 17 ITEM definition requires human fecal excreta, night soil or latrine solids, and treats night soil as exact. Its active evidence notes cite the unrelated PMID and DOI. The original GOLD path and minted identity are preserved. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/29127029/; Verified Europe PMC MED 29127029 bibliographic record and abstract | supports | The PMID identifies a fermented-soybean extract, Vibrio biofilm and shrimp-infection study, DOI 10.1016/j.fsi.2017.11.008. This is not evidence for the asserted human-excreta definition. |
| E3 | https://doi.org/10.1016/j.scitotenv.2017.10.299; Verified Europe PMC DOI search and MED 29734597 abstract | supports | The DOI identifies a river-training-dam, shipping and fish-density study in the Rhine. It does not identify PMID 29127029 and does not support the human-excreta definition. |
| E4 | reviews/structured/20261011T120208Z-human_waste/review.yaml; Complete earlier review, especially identity assessment, source-context evidence and limitations | supports | The October 11 observation retained the qualified solid-waste source and explicitly left excreta versus broader human-generated refuse unresolved. Its older source-availability checks are historical, not newly executed. |
| E5 | data/raw/gold_ecosystem_paths.tsv; Exact node 5898 and descendant rows; current exact-path BioSample and triad searches | supports | Node 5898 has zero frozen counts, correctly omitted from the generated attestation. The mature-compost descendant has 24 ORGANISM assertions at node 5900; those do not establish the parent extension or transfer upward. Current exact-path BioSample/triad rows are absent within the inspected complete tables. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2478; Verified newly filed issue 2478 body and open state | supports | The issue records the citation mismatch and source-extension gap without asserting a replacement identity. Related issue 1680 concerns the child Composting owner and is not closed. |

## Limits And Additional Notes

- Read-only/private assessment: no authoritative table, generated record, graph, history event or native status was changed.
- Same-agent assessment, not independent peer review. The older passing observation concerns its historical record and does not certify the later October 17 definition.
- Verified Europe PMC bibliographic records and abstracts were inspected. The two unrelated full publications were not acquired or read, and no detailed mechanistic finding about them is made.
- The exact current source inventories and full owner were read. Original assertion-level membership was not reconstructed. The earlier review describes its own October source searches; those checks were not rerun or relabeled as current.
- The source-scope finding records insufficient support, not a proven false excreta interpretation. No alternative broad definition, feces merge or automatic NOT_APPLICABLE decision is invented.
- The Magri (2013) fecal-desiccation/urea paper, DOI 10.1128/AEM.03920-12, was a web discovery lead only. No full-study or original-figure assessment, local acquisition or graph support is claimed.
- The selected library artifact contains only bibliographic identity fields, with raw-response hashes and dates; abstracts and full text were not published. Its publication succeeded.
- All-state issue searches covered the exact owner, label, PMID and DOI. Related issue 1680 addresses the child Composting record. Comments and other repositories were not exhaustively searched.
- Current schema and strict validation passed, but the separate full-QC run has no terminal result in this assessment. Neither format validation nor native REVIEWED status supplies the missing scientific identity evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T025840Z-human-waste-citation-and-scope-gap
kind: record
repository: CultureBotAI/HabitatMech
title: 'Human waste: unrelated definition citations and unresolved source scope'
started_at: '2026-12-12T02:36:00Z'
finished_at: '2026-12-12T02:58:40Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole owner, exact source
    rows, historical review, bibliographic identities and abstracts; not independent
    peer review or a full-text mechanistic assessment.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Both active definition references identify unrelated publications. The current
  fecal-only definition and exact night-soil synonym lack an established source-level
  crosswalk in the inspected evidence. Preserve the exact owner and defer a fecal-treatment
  graph while the definition is adjudicated.
source:
  git_revision: 69588b4c70e4057a9840cc457cb20dd74a5bdc48
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/engineered/human_waste.yaml
    sha256: 278638571dab575ac03147e18507595fd51c544f72ef90465da222c024f33c0f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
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
  - path: reviews/structured/20261011T120208Z-human_waste/review.yaml
    sha256: f00f956a1b6dde7a8b1bbe1fbc1615359fe13f82515e68d5f734077790385968
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.0fd615b360
  path: data/habitats/engineered/human_waste.yaml
  label: human solid excreta waste
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: reviews/structured/20261011T120208Z-human_waste/review.yaml
    role: Native curation, source context or historical observation
scope:
  description: Whole current owner, exact native rows and parent context, full prior
    review, verified bibliographic identities and inspected abstracts; bounded issue
    and local-source searches.
  selection: One graphless owner retained in the frozen soil-related inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0fd615b360
  exclusions:
  - target: Original assertion-level membership reconstruction and full-text mechanistic
      assessment
    reason: Neither was completed in this assessment; no new graph is proposed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/human_waste.yaml
  locator: Whole current record and exact maintained decision, definition, source,
    parent and PATHS rows
  summary: The October 17 ITEM definition requires human fecal excreta, night soil
    or latrine solids, and treats night soil as exact. Its active evidence notes cite
    the unrelated PMID and DOI. The original GOLD path and minted identity are preserved.
  accessed_at: '2026-12-12T02:58:40Z'
  support: supports
  snapshot_sha256: 415bd3ad820da6511797f80c2201654cb5daf333ea4ec615cd736507042163e7
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/29127029/
  locator: Verified Europe PMC MED 29127029 bibliographic record and abstract
  summary: The PMID identifies a fermented-soybean extract, Vibrio biofilm and shrimp-infection
    study, DOI 10.1016/j.fsi.2017.11.008. This is not evidence for the asserted human-excreta
    definition.
  accessed_at: '2026-12-12T02:58:40Z'
  support: supports
  snapshot_sha256: 6ab7ab6f783a01d403471436c91624023b1ad4749049e06429a115dc4b104b1d
- evidence_id: E3
  kind: database
  reference: https://doi.org/10.1016/j.scitotenv.2017.10.299
  locator: Verified Europe PMC DOI search and MED 29734597 abstract
  summary: The DOI identifies a river-training-dam, shipping and fish-density study
    in the Rhine. It does not identify PMID 29127029 and does not support the human-excreta
    definition.
  accessed_at: '2026-12-12T02:58:40Z'
  support: supports
  snapshot_sha256: 9ee59820c6d6a226bd67b3d4d88ec08b5477ca55273f28a010ae7ca5aac439e1
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261011T120208Z-human_waste/review.yaml
  locator: Complete earlier review, especially identity assessment, source-context
    evidence and limitations
  summary: The October 11 observation retained the qualified solid-waste source and
    explicitly left excreta versus broader human-generated refuse unresolved. Its
    older source-availability checks are historical, not newly executed.
  accessed_at: '2026-12-12T02:58:40Z'
  support: supports
  snapshot_sha256: f00f956a1b6dde7a8b1bbe1fbc1615359fe13f82515e68d5f734077790385968
- evidence_id: E5
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Exact node 5898 and descendant rows; current exact-path BioSample and triad
    searches
  summary: Node 5898 has zero frozen counts, correctly omitted from the generated
    attestation. The mature-compost descendant has 24 ORGANISM assertions at node
    5900; those do not establish the parent extension or transfer upward. Current
    exact-path BioSample/triad rows are absent within the inspected complete tables.
  accessed_at: '2026-12-12T02:58:40Z'
  support: supports
  snapshot_sha256: 415bd3ad820da6511797f80c2201654cb5daf333ea4ec615cd736507042163e7
- evidence_id: E6
  kind: database
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2478
  locator: Verified newly filed issue 2478 body and open state
  summary: The issue records the citation mismatch and source-extension gap without
    asserting a replacement identity. Related issue 1680 concerns the child Composting
    owner and is not closed.
  accessed_at: '2026-12-12T02:58:40Z'
  support: supports
  snapshot_sha256: d5914c6d6d7cc5c2f6e8de650f31dd88b90d94b09f5dc0d2d687c5788aced701
checks:
- check_id: C1
  name: Current schema validation
  command: just validate data/habitats/engineered/human_waste.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0fd615b360
  summary: Actual terminal exit 0; structural validity does not establish definition
    support.
- check_id: C2
  name: Current strict validation
  command: just validate-strict data/habitats/engineered/human_waste.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0fd615b360
  summary: Actual terminal exit 0; structural validity does not establish definition
    support.
- check_id: C3
  name: Native source provenance
  command: Native inspect_source and assert_current_source, plus complete captured-input
    SHA256 comparison
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0fd615b360
  summary: All captured inputs equal the committed 69588b4 snapshot and current bytes.
- check_id: C4
  name: Current complete repository gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.0fd615b360
  summary: The separate full-QC run is not yet a terminal result for this assessment.
    No scientific completion is inferred.
- check_id: C5
  name: Original source-category extension
  status: unavailable
  required: false
  target_ids:
  - habitatmech:GOLD.0fd615b360
  summary: Current exact source rows have zero counters and no exact-path BioSample
    or triad row. Original assertion-level membership was not reconstructed; this
    is not a global source-absence claim.
findings:
- finding_id: F1
  issue_key: gold-0fd615b360-unrelated-definition-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Active definition evidence cites two unrelated publications
  description: Both current curation rows cite shrimp-infection and river-engineering
    research as support for a human solid-excreta definition. The PMID and DOI refer
    to different papers; neither supports the asserted source interpretation.
  target_ids:
  - habitatmech:GOLD.0fd615b360
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision and native definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source decision and native definition
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2478
  rule_id: 'docs/CURATION.md: evidence must support the curated source interpretation'
  normalization_reason: Materially unrelated active evidence is a major curation defect;
    historical event text must remain immutable.
- finding_id: F2
  issue_key: gold-0fd615b360-fecal-only-definition-scope
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: The source-level basis for fecal-only scope remains unestablished
  description: The later definition and exact night-soil synonym narrow a source whose
    prior review left its extension unresolved. Current source rows and the two unrelated
    citations do not supply the missing crosswalk. This finding concerns insufficient
    support, not proof that the fecal interpretation is false.
  target_ids:
  - habitatmech:GOLD.0fd615b360
  field_paths:
  - definition
  - synonyms
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision and native definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source decision and native definition
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2478
  rule_id: 'docs/CURATION.md: identity must follow exact source scope'
  normalization_reason: A source-extension gap affects which experiments can be attached.
    Do not infer a replacement scope from a similar material label.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bibliographic identity and claim support
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0fd615b360
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The cited publications are unrelated to the native definition and are not
    a matched PMID/DOI pair.
- assessment_id: A2
  area: identity
  topic: Fecal-only scope and exact night-soil synonym
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0fd615b360
  evidence_ids:
  - E1
  - E4
  - E5
  summary: Source-qualified solid waste remains the resolved owner. The later narrower
    extension needs positive source evidence; it cannot be justified by a generic
    feces experiment.
- assessment_id: A3
  area: provenance
  topic: Source counts and descendant context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0fd615b360
  evidence_ids:
  - E1
  - E5
  summary: Keep the minted identifier, node 5898 source path and zero-count omission.
    Descendant node 5900 counts are distinct and are not transferred upward.
- assessment_id: A4
  area: graph
  topic: Mechanistic enrichment
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.0fd615b360
  evidence_ids:
  - E1
  - E4
  - E5
  summary: Fecal-sanitation experiments exist as research leads, but the owner extension
    is unresolved. No graph, mediator or completion credit is added.
actions:
- action_id: A1
  description: Correct active citation claims through the maintained decision and
    definition notes after resolving the intended source interpretation.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.0fd615b360
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision and native definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source decision and native definition
  acceptance_checks:
  - Verify replacement publication identities and read the exact supporting source
    passages.
  - Retain original references in immutable review/history provenance; do not rewrite
    committed history.
  - Append actual curation events and session history, regenerate and inspect the
    complete target, and pass required repository gates.
- action_id: A2
  description: Recover authoritative category or original member context to adjudicate
    the definition and synonym scope before adding an experiment.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.0fd615b360
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision and native definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source decision and native definition
  acceptance_checks:
  - Distinguish fecal excreta, broader human-generated refuse, processing environment
    and compost product using source-level evidence.
  - Preserve source identity and zero-count semantics; do not inherit descendant assertions.
  - If scope remains unresolved, retain the evidence gap and defer the causal graph.
  - Review any supported definition/parent change through forced canaries, complete
    regeneration, products, ontology correspondence and QC.
limitations:
- 'Read-only/private assessment: no authoritative table, generated record, graph,
  history event or native status was changed.'
- Same-agent assessment, not independent peer review. The older passing observation
  concerns its historical record and does not certify the later October 17 definition.
- Verified Europe PMC bibliographic records and abstracts were inspected. The two
  unrelated full publications were not acquired or read, and no detailed mechanistic
  finding about them is made.
- The exact current source inventories and full owner were read. Original assertion-level
  membership was not reconstructed. The earlier review describes its own October source
  searches; those checks were not rerun or relabeled as current.
- The source-scope finding records insufficient support, not a proven false excreta
  interpretation. No alternative broad definition, feces merge or automatic NOT_APPLICABLE
  decision is invented.
- The Magri (2013) fecal-desiccation/urea paper, DOI 10.1128/AEM.03920-12, was a web
  discovery lead only. No full-study or original-figure assessment, local acquisition
  or graph support is claimed.
- The selected library artifact contains only bibliographic identity fields, with
  raw-response hashes and dates; abstracts and full text were not published. Its publication
  succeeded.
- All-state issue searches covered the exact owner, label, PMID and DOI. Related issue
  1680 addresses the child Composting record. Comments and other repositories were
  not exhaustively searched.
- Current schema and strict validation passed, but the separate full-QC run has no
  terminal result in this assessment. Neither format validation nor native REVIEWED
  status supplies the missing scientific identity evidence.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2478
- https://pubmed.ncbi.nlm.nih.gov/29127029/
- https://doi.org/10.1016/j.scitotenv.2017.10.299
- https://github.com/CultureBotAI/HabitatMech/issues/1680
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T120208Z-human_waste
  relationship: Reassesses the later definition against the historical source-scope
    limitation; prior review has no findings to retire
```
