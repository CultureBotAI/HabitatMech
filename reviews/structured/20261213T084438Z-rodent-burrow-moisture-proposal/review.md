# Rodent burrow: moisture response and correction of unrelated citations

- Review: 20261213T084438Z-rodent-burrow-moisture-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T08:43:11.538228Z
- Finished UTC: 2026-12-13T08:44:38.039730Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph captures a laboratory response in burrow soil. Two input rows withdraw unrelated biomedical citations, and the native definition loses unsupported compulsory contents. All changes remain unapplied.

## Scope And Provenance

Whole current habitat and exact authoritative inputs; one bounded experimental graph and correction of its definition provenance.

Selection: habitatmech:GOLD.edb9d1fa5c from the frozen expanded terrestrial graphless inventory, with a direct soil-component experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.edb9d1fa5c | data/habitats/terrestrial/rodent_burrow.yaml | generated | rodent burrow |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: overlay | passed | True | habitatmech:GOLD.edb9d1fa5c | Actual exit zero; log SHA256 a0094df0b7c963ddf5e1eade6904d24a9cd2c8b920ed18ed4f7cdc5fcc4810f1. |
| Native focused validation: current-strict | passed | True | habitatmech:GOLD.edb9d1fa5c | Actual exit zero; log SHA256 a8653d06dd98cd6ea939efeeca6921363b35737919cb98f96c7c4643418b9803. |
| Native focused validation: projection-strict | passed | True | habitatmech:GOLD.edb9d1fa5c | Actual exit zero; log SHA256 8ac7c5a0590571376e6c9987367cf287d91d8cc8872e5d282c0d17a4e7774472. |
| Maintained application and full acceptance | unavailable | True | habitatmech:GOLD.edb9d1fa5c | Private projection only. Actual graph event, three native session histories, forced canary, maintained regeneration, product verification and full QC are pending. Current running QC concerns an earlier committed batch. |

## Scientific And Domain Assessments

### Habitation and soil component

identity: supported. Targets: habitatmech:GOLD.edb9d1fa5c.

The GOLD path and native genus identify a rodent habitation. The selected experiment concerns a material component within a representative burrow system, without merging material and habitation identities or claiming historical sample equivalence.

### Wrong citations and excessive definition requirements

provenance: concern. Targets: habitatmech:GOLD.edb9d1fa5c.

The unrelated identifiers cannot support the definition. Its requirement for a nesting chamber, nesting litter, ectoparasites and rodent-associated microorganisms is not established as universal. The proposed definition retains only an underground burrow or burrow system excavated and used by rodents. This is a curator-authored definition, not a source quotation.

### Treatment, endpoint and evidence direction

graph: supported. Targets: habitatmech:GOLD.edb9d1fa5c.

One context edge and one causal edge represent the controlled comparison. There is no microbial taxon or protein assignment, gross-rate inference, isolated waste-deposition effect, or claim that increasing moisture monotonically increases the response.

### Preserved parent and native lifecycle

grounding: supported. Targets: habitatmech:GOLD.edb9d1fa5c.

The animal-habitation parent is strictly broader. No new ontology identity or status promotion is introduced; UNGROUNDED/REVIEWED remains the inherited item decision. This is not a comprehensive current-ontology absence claim.

### Application still required

completeness: concern. Targets: habitatmech:GOLD.edb9d1fa5c.

Private validation is preparation. Neither the supported graph nor the definition/citation correction is maintained; both findings remain open until application and acceptance.

## Findings

### F1: Definition provenance cites unrelated biomedical papers

major / open / confirmed; issue key: gold-edb9d1fa5c-definition-unrelated-citations.

Both authoritative rows cite a mismatched DOI/PMID pair, and the resulting definition treats unverified contents as necessary habitat properties. The private correction replaces those notes and simplifies the definition; it has not been applied.

### F2: Supported burrow-soil moisture response is absent

minor / open / confirmed; issue key: gold-edb9d1fa5c-clark2016-moisture-example-missing.

The maintained record has no graph. A source-bounded experiment is now privately projected but awaits native application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, persist the proposal and apply the graph and exact two row corrections.

- Refresh current input hashes and finding lineage; persist the native proposal before maintained edits.
- Reapply exact reviewed row changes to current tables while preserving all intervening rows; never replace them with historical private table copies.
- Append one actual ADD_CAUSAL_GRAPH event and three native session histories. Preserve old committed histories and document the superseded citations.
- Force and read a complete target canary; regenerate without pruning and inspect the complete record, term-request and site differences.
- Run required causal, record, evidence, ontology, corpus, product and full-QC checks; commit and save an applied scientific follow-up before resolving either finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/rodent_burrow.yaml; Complete maintained YAML | supports | One GOLD attestation with one ORGANISM assertion; animal-habitation parent; native definition and exact synonym; no parameter, taxon or graph. Existing UNGROUNDED/REVIEWED statuses are retained. |
| E2 | .temp/soil-causal-20261210/rodent-burrow-native-rows.json; All six exact source, curation, path and ontology rows | supports | Two GOLD vocabulary nodes share the exact source path. The source count is not a mechanism observation. The native parent denotes an animal dwelling, not the host organism. |
| E3 | https://doi.org/10.1016/j.soilbio.2016.08.027; Methods 2.1-2.7, Results 3.3, Discussion and original Figure 5b | supports | A controlled moisture comparison supports the selected burrow-soil response. Its organism is a habitat-forming rodent, not a microbial causal agent. Field-zone contrasts do not isolate the effect of burrowing. |
| E4 | .temp/soil-causal-20261210/rodent-burrow-clark2016-source-reading.json; Primary reading and visual inspection limits | supports | The original figure, replication unit, net endpoint and nonmonotonic response were inspected. Supplemental Table S4 and raw data were not inspected. No exact pairwise significance is asserted. |
| E5 | .temp/soil-causal-20261210/rodent-burrow-citation-screening.json; Verified DOI and PMID identities | supports | The current notes cite two distinct biomedical papers: hepatitis B and CFTR chaperones. Neither supplies evidence for this habitat or its obligatory contents. Their full scientific methods were not reviewed. |
| E6 | .temp/soil-causal-20261210/rodent-burrow-clark2016-projection-proof.json; Private full-corpus comparison and exact two input-row changes | supports | Only this owner changes, in graph, definition and derived history. The other 3217 complete concepts and surrounding input bytes are preserved. No actual curation event or maintained application is claimed. |

## Limits And Additional Notes

- Same-agent partial scientific review, not independent peer review or exhaustive mechanism coverage.
- Complete current record, candidate, projection, generated diff, both changed native rows and all six captured rows were read before this assessment was prepared.
- Hidden/ignored-inclusive overlay search and native recursive loading found no current target graph. Recursive canonical review.yaml traversal found no exact target mention. No scientific absence claim follows.
- Primary reading covered selected Methods, Results and Discussion plus original pages 1 and 7 visually; supplemental tables, raw data and all reference claims were not audited.
- Figure 5b supports the selected direction without implying monotonicity or providing an exact pairwise test. Field flux and microbial mediation remain unestablished.
- The study illustrates a habitat component but does not identify the historical GOLD organism assertion. Count, source path, identifier, synonym and existing statuses are preserved.
- Incorrect citations are withdrawn only for this target. Their occurrence in other records is not a completed review or authorization to change them in this proposal.
- The original PDF is retained in private staging. Shared-library publication state is recorded separately and is not inferred from a running ingestion.
- No canonical review save, maintained scientific input mutation, actual event/history, commit or full applied acceptance occurred. Fixed53 remains unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T084438Z-rodent-burrow-moisture-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Rodent burrow: moisture response and correction of unrelated citations'
started_at: '2026-12-13T08:43:11.538228Z'
finished_at: '2026-12-13T08:44:38.039730Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate scientific assessment of the complete current
    record, private overlay, generated projection, exact native rows and changes,
    primary source sections and original Figure 5. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 5536409ae824f2227103baaea1b50b56f1b974e0
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: e038c64f8393d20834b79ef1240b2f275d70b78cd8beec3168e4945be49b1a35
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/rodent_burrow.yaml
    sha256: 090086f6fd0b967d86e16cef7be4f4779424727127d7901476f8594b93d7d7d6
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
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
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.edb9d1fa5c
  path: data/habitats/terrestrial/rodent_burrow.yaml
  label: rodent burrow
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rodent_burrow.yaml
    role: Future authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item decision and citation provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition and evidence notes
summary: A private three-node, two-edge graph captures a laboratory response in burrow
  soil. Two input rows withdraw unrelated biomedical citations, and the native definition
  loses unsupported compulsory contents. All changes remain unapplied.
scope:
  description: Whole current habitat and exact authoritative inputs; one bounded experimental
    graph and correction of its definition provenance.
  selection: habitatmech:GOLD.edb9d1fa5c from the frozen expanded terrestrial graphless
    inventory, with a direct soil-component experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  exclusions:
  - target: Other records sharing the unrelated citations and universal rodent-burrow
      mechanisms
    reason: Neither a cross-record citation replacement nor a universal mechanism
      is established by this local source assessment.
checks:
- check_id: C1
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/rodent-burrow-clark2016-private/rodent_burrow.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  summary: Actual exit zero; log SHA256 a0094df0b7c963ddf5e1eade6904d24a9cd2c8b920ed18ed4f7cdc5fcc4810f1.
- check_id: C2
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/rodent_burrow.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  summary: Actual exit zero; log SHA256 a8653d06dd98cd6ea939efeeca6921363b35737919cb98f96c7c4643418b9803.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/rodent-burrow-clark2016-private/projection-rodent-burrow.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  summary: Actual exit zero; log SHA256 8ac7c5a0590571376e6c9987367cf287d91d8cc8872e5d282c0d17a4e7774472.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  summary: Private projection only. Actual graph event, three native session histories,
    forced canary, maintained regeneration, product verification and full QC are pending.
    Current running QC concerns an earlier committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/rodent_burrow.yaml
  locator: Complete maintained YAML
  summary: One GOLD attestation with one ORGANISM assertion; animal-habitation parent;
    native definition and exact synonym; no parameter, taxon or graph. Existing UNGROUNDED/REVIEWED
    statuses are retained.
  accessed_at: '2026-12-13T08:44:38.039730Z'
  support: supports
  snapshot_sha256: 090086f6fd0b967d86e16cef7be4f4779424727127d7901476f8594b93d7d7d6
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/rodent-burrow-native-rows.json
  locator: All six exact source, curation, path and ontology rows
  summary: Two GOLD vocabulary nodes share the exact source path. The source count
    is not a mechanism observation. The native parent denotes an animal dwelling,
    not the host organism.
  accessed_at: '2026-12-13T08:44:38.039730Z'
  support: supports
  snapshot_sha256: d960ef3012e32f4302517204c8b055edf0a631457d518d4ca2e8218e556ecd44
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2016.08.027
  locator: Methods 2.1-2.7, Results 3.3, Discussion and original Figure 5b
  summary: A controlled moisture comparison supports the selected burrow-soil response.
    Its organism is a habitat-forming rodent, not a microbial causal agent. Field-zone
    contrasts do not isolate the effect of burrowing.
  accessed_at: '2026-12-13T08:44:38.039730Z'
  support: supports
  snapshot_sha256: 209a0fe109d904368662cfe986c619cd7f852c8aeaf9b9d60789f76de68fce6e
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/rodent-burrow-clark2016-source-reading.json
  locator: Primary reading and visual inspection limits
  summary: The original figure, replication unit, net endpoint and nonmonotonic response
    were inspected. Supplemental Table S4 and raw data were not inspected. No exact
    pairwise significance is asserted.
  accessed_at: '2026-12-13T08:44:38.039730Z'
  support: supports
  snapshot_sha256: 254474946f08bd4145969c10bf10e9b9a503dd6e93cd1a10c213d644d50f4f48
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/rodent-burrow-citation-screening.json
  locator: Verified DOI and PMID identities
  summary: 'The current notes cite two distinct biomedical papers: hepatitis B and
    CFTR chaperones. Neither supplies evidence for this habitat or its obligatory
    contents. Their full scientific methods were not reviewed.'
  accessed_at: '2026-12-13T08:44:38.039730Z'
  support: supports
  snapshot_sha256: e0f61eed8e7fb4f385bb6ccb7dfd0e5dd9a46cd47b25c09482c11cd6ebddaee3
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/rodent-burrow-clark2016-projection-proof.json
  locator: Private full-corpus comparison and exact two input-row changes
  summary: Only this owner changes, in graph, definition and derived history. The
    other 3217 complete concepts and surrounding input bytes are preserved. No actual
    curation event or maintained application is claimed.
  accessed_at: '2026-12-13T08:44:38.039730Z'
  support: supports
  snapshot_sha256: 1350586517727870939f8dd317c98e5c98b0933e837bf0ed2277514072ca47cf
assessments:
- assessment_id: A1
  area: identity
  topic: Habitation and soil component
  outcome: supported
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The GOLD path and native genus identify a rodent habitation. The selected
    experiment concerns a material component within a representative burrow system,
    without merging material and habitation identities or claiming historical sample
    equivalence.
- assessment_id: A2
  area: provenance
  topic: Wrong citations and excessive definition requirements
  outcome: concern
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: The unrelated identifiers cannot support the definition. Its requirement
    for a nesting chamber, nesting litter, ectoparasites and rodent-associated microorganisms
    is not established as universal. The proposed definition retains only an underground
    burrow or burrow system excavated and used by rodents. This is a curator-authored
    definition, not a source quotation.
- assessment_id: A3
  area: graph
  topic: Treatment, endpoint and evidence direction
  outcome: supported
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  evidence_ids:
  - E3
  - E4
  - E6
  summary: One context edge and one causal edge represent the controlled comparison.
    There is no microbial taxon or protein assignment, gross-rate inference, isolated
    waste-deposition effect, or claim that increasing moisture monotonically increases
    the response.
- assessment_id: A4
  area: grounding
  topic: Preserved parent and native lifecycle
  outcome: supported
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The animal-habitation parent is strictly broader. No new ontology identity
    or status promotion is introduced; UNGROUNDED/REVIEWED remains the inherited item
    decision. This is not a comprehensive current-ontology absence claim.
- assessment_id: A5
  area: completeness
  topic: Application still required
  outcome: concern
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  evidence_ids:
  - E1
  - E6
  summary: Private validation is preparation. Neither the supported graph nor the
    definition/citation correction is maintained; both findings remain open until
    application and acceptance.
findings:
- finding_id: F1
  issue_key: gold-edb9d1fa5c-definition-unrelated-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Definition provenance cites unrelated biomedical papers
  description: Both authoritative rows cite a mismatched DOI/PMID pair, and the resulting
    definition treats unverified contents as necessary habitat properties. The private
    correction replaces those notes and simplifies the definition; it has not been
    applied.
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item decision and citation provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition and evidence notes
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/SKILL.md
  normalization_reason: Primary bibliographic identities contradict the claimed evidence
    role. Historical committed history remains immutable; current input-derived history
    is regenerated from corrected rows.
- finding_id: F2
  issue_key: gold-edb9d1fa5c-clark2016-moisture-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported burrow-soil moisture response is absent
  description: The maintained record has no graph. A source-bounded experiment is
    now privately projected but awaits native application and acceptance.
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rodent_burrow.yaml
    role: Future authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific completeness for one experimental example, not
    exhaustive habitat mechanism coverage.
actions:
- action_id: R1
  description: After fixed53 acceptance, persist the proposal and apply the graph
    and exact two row corrections.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.edb9d1fa5c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rodent_burrow.yaml
    role: Future authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item decision and citation provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition and evidence notes
  generator: Native curation loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current input hashes and finding lineage; persist the native proposal
    before maintained edits.
  - Reapply exact reviewed row changes to current tables while preserving all intervening
    rows; never replace them with historical private table copies.
  - Append one actual ADD_CAUSAL_GRAPH event and three native session histories. Preserve
    old committed histories and document the superseded citations.
  - Force and read a complete target canary; regenerate without pruning and inspect
    the complete record, term-request and site differences.
  - Run required causal, record, evidence, ontology, corpus, product and full-QC checks;
    commit and save an applied scientific follow-up before resolving either finding.
limitations:
- Same-agent partial scientific review, not independent peer review or exhaustive
  mechanism coverage.
- Complete current record, candidate, projection, generated diff, both changed native
  rows and all six captured rows were read before this assessment was prepared.
- Hidden/ignored-inclusive overlay search and native recursive loading found no current
  target graph. Recursive canonical review.yaml traversal found no exact target mention.
  No scientific absence claim follows.
- Primary reading covered selected Methods, Results and Discussion plus original pages
  1 and 7 visually; supplemental tables, raw data and all reference claims were not
  audited.
- Figure 5b supports the selected direction without implying monotonicity or providing
  an exact pairwise test. Field flux and microbial mediation remain unestablished.
- The study illustrates a habitat component but does not identify the historical GOLD
  organism assertion. Count, source path, identifier, synonym and existing statuses
  are preserved.
- Incorrect citations are withdrawn only for this target. Their occurrence in other
  records is not a completed review or authorization to change them in this proposal.
- The original PDF is retained in private staging. Shared-library publication state
  is recorded separately and is not inferred from a running ingestion.
- No canonical review save, maintained scientific input mutation, actual event/history,
  commit or full applied acceptance occurred. Fixed53 remains unchanged.
links:
- https://doi.org/10.1016/j.soilbio.2016.08.027
- https://www.nature.com/articles/s41598-017-09965-w
- https://pubmed.ncbi.nlm.nih.gov/28855508/
- .temp/soil-causal-20261210/rodent-burrow-clark2016-projection-proof.json
- .temp/soil-causal-20261210/rodent-burrow-clark2016-source-reading.json
```
