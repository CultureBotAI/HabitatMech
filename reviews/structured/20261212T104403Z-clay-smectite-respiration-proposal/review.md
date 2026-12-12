# Clay: bounded smectite respiration proposal

- Review: 20261212T104403Z-clay-smectite-respiration-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T10:41:00.692251Z
- Finished UTC: 2026-12-12T10:44:03.922858Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The current clay identity and source-derived annotations are supported. A private two-edge proposal passes native validation and preserves every other owner. Application, actual curation history and final gates remain pending.

## Scope And Provenance

Whole ENVO clay owner, its PREGO.ec80f4f104 source concept and a selected primary experiment.

Selection: Graphless material owner in the complementary corpus, selected for direct relevance to soil mineral processes.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002982 | data/habitats/other/clay.yaml | generated | clay |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict schema | passed | True | ENVO:00002982 | Observed terminal session 86497 exit 0. Log SHA256 3fa47f93ba4f3458b3087c5aeaf13f4be14c31d254bf2a19ccf039de49572b9b. |
| Candidate overlay schema | passed | True | ENVO:00002982 | Observed terminal session 25658 exit 0. Log SHA256 29e4fb947af467fc77ab707cdd23120aa2c346b6f1c853f1f7cbe4c571b68904. |
| Complete native projection | passed | True | ENVO:00002982 | Observed terminal session 38919 exit 0. |
| Projected strict schema | passed | True | ENVO:00002982 | Observed terminal session 41661 exit 0. Log SHA256 3297820d694e20207940f7fb07330f4ddbb5872b39c93e2e40f5c525475facb6. |
| Native input and annotation fidelity | passed | True | ENVO:00002982 | Observed terminal session 55452 exit 0. |
| Full quality and applied-product gates | unavailable | True | ENVO:00002982 | Session 32292 remains live at the frozen base. Maintained application, actual events, final products and applied review remain pending. |

## Scientific And Domain Assessments

### Material identity and broader parent

identity: supported. Targets: ENVO:00002982.

ENVO:00002982 clay is a particulate material under ENVO:01000060. The laboratory example concerns a constituent clay type; it does not redefine the owner as a taxon, culture medium or qualified soil.

### Source annotations and lifecycle

provenance: supported. Targets: ENVO:00002982.

Preserve source units, scores, channels, related synonym scopes, all 25 ranked associations and SEEDED status. None of the PREGO taxon associations is used as causal evidence.

### Experiment scope and supported direction

graph: supported. Targets: ENVO:00002982.

The candidate retains measured endpoints and tested controls. Its scope is deliberately limited; no unmeasured mediation chain is inserted.

### Application status

completeness: unknown. Targets: ENVO:00002982.

The whole private candidate and generated projection were read. This separate proposal is outside the exact eighteen-owner batch and the earlier three-owner composition proof. Native application and final assessment are outstanding.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Apply the reviewed clay proposal when the frozen validation and prepared application sequence permits maintained edits.

- Recheck source, candidate and current-owner hashes before application; retain the experimental scope.
- Append actual native graph and session histories, validate the overlay and inspect a complete forced canary.
- Preserve identity, source annotations and mapping status; regenerate products and run required full quality gates.
- Save an applied native scientific assessment and retain the earlier partial review as immutable evidence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/clay.yaml; Whole current record | supports | Clay retains its exact ENVO identity, particulate-material parent, two related synonyms, source associations and seed history. No current graph or measured environmental parameter is present. |
| E2 | data/raw/prego_habitats.tsv; ENVO:00002982; native PREGO.ec80f4f104 source key and all 25 displayed taxon rows | supports | The 2,194 TAXON pool, score maximum 3 and source channels agree with native input. All displayed ranks, scores and labels match the source. No decision exists for the source key, so SEEDED is retained. |
| E3 | https://doi.org/10.1128/AEM.68.12.6256-6262.2002; Methods, Results, Discussion, Figure 1 caption and Table 1 | supports | The inspected primary text supports the two proposed laboratory contrasts and their bounded endpoints. No molecular mediator is identified by this assessment. |
| E4 | Private native clay projection; Complete target and corpus comparison | supports | Only causal_graphs changes; all 3,217 other complete concepts are unchanged. Candidate and projection hashes are retained in the proof. |
| E5 | Current native clay source projection; Complete native document and source annotations | supports | The entire current record matches native generation, including all 25 source-associated taxa. |

## Limits And Additional Notes

- Private proposal; no maintained input, actual curation event, generated habitat or saved review bundle was changed.
- Original publisher Methods, Results, Discussion, tables and figure captions were read. Figure images and underlying raw data were not visually inspected or reanalyzed.
- The full-text acquisition ladder encountered HTTP 403; accessible primary web text supports the assessment. No local full text or successful shared-library publication is claimed.
- This is a bounded laboratory example; it does not assert universal clay-community membership, an identified protein mediator or environmental flux.
- Native source annotations were checked against the frozen inventories, not rederived from every original PREGO assertion or updated taxonomy.
- Exact local reuse searches included hidden and ignored files within the recorded roots. An empty result is not a claim of literature absence.
- The baseline quality gate remains live. The proposed graph has no completed-enrichment credit until application and required follow-up are complete.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T104403Z-clay-smectite-respiration-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Clay: bounded smectite respiration proposal'
started_at: '2026-12-12T10:41:00.692251Z'
finished_at: '2026-12-12T10:44:03.922858Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent assessment of the entire current owner, native inputs,
    primary text and complete private projection; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
native_verdict: supported laboratory proposal; maintained application pending
scientific_review: true
summary: The current clay identity and source-derived annotations are supported. A
  private two-edge proposal passes native validation and preserves every other owner.
  Application, actual curation history and final gates remain pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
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
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/other/clay.yaml
    sha256: c7dce4657d232da4c8fbef22259b470336f7c25eb09e3b490d4e7cf20cc6f624
    role: target
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
    role: context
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
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00002982
  path: data/habitats/other/clay.yaml
  label: clay
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/gold_parent_exclusions.py
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native input and curation context
scope:
  description: Whole ENVO clay owner, its PREGO.ec80f4f104 source concept and a selected
    primary experiment.
  selection: Graphless material owner in the complementary corpus, selected for direct
    relevance to soil mineral processes.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002982
  exclusions:
  - target: Distinct clay-rich soils, subsurface clay-rich material and current taxonomic
      revision
    reason: Those targets and a new taxonomy audit are outside this single-owner assessment.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/clay.yaml
  locator: Whole current record
  summary: Clay retains its exact ENVO identity, particulate-material parent, two
    related synonyms, source associations and seed history. No current graph or measured
    environmental parameter is present.
  accessed_at: '2026-12-12T10:44:03.922858Z'
  support: supports
  snapshot_sha256: c7dce4657d232da4c8fbef22259b470336f7c25eb09e3b490d4e7cf20cc6f624
- evidence_id: E2
  kind: record_content
  reference: data/raw/prego_habitats.tsv
  locator: ENVO:00002982; native PREGO.ec80f4f104 source key and all 25 displayed
    taxon rows
  summary: The 2,194 TAXON pool, score maximum 3 and source channels agree with native
    input. All displayed ranks, scores and labels match the source. No decision exists
    for the source key, so SEEDED is retained.
  accessed_at: '2026-12-12T10:44:03.922858Z'
  support: supports
  snapshot_sha256: 31a8881dc3e9fb374f51fa985b47257bc6a91c112538113ae892a9c6ee3ed54e
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.68.12.6256-6262.2002
  locator: Methods, Results, Discussion, Figure 1 caption and Table 1
  summary: The inspected primary text supports the two proposed laboratory contrasts
    and their bounded endpoints. No molecular mediator is identified by this assessment.
  accessed_at: '2026-12-12T10:44:03.922858Z'
  support: supports
- evidence_id: E4
  kind: validation
  reference: Private native clay projection
  locator: Complete target and corpus comparison
  summary: Only causal_graphs changes; all 3,217 other complete concepts are unchanged.
    Candidate and projection hashes are retained in the proof.
  accessed_at: '2026-12-12T10:44:03.922858Z'
  support: supports
  snapshot_sha256: 41319e7529c59a41c38bffb0e1d613d1007c20ceb838adf8034e97f9da3c102f
- evidence_id: E5
  kind: validation
  reference: Current native clay source projection
  locator: Complete native document and source annotations
  summary: The entire current record matches native generation, including all 25 source-associated
    taxa.
  accessed_at: '2026-12-12T10:44:03.922858Z'
  support: supports
  snapshot_sha256: 7c71ae2459124b1a09302979383197574e7f1a4db549533e251ee0415820e480
findings: []
checks:
- check_id: C1
  name: Current strict schema
  command: just validate-strict data/habitats/other/clay.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002982
  summary: Observed terminal session 86497 exit 0. Log SHA256 3fa47f93ba4f3458b3087c5aeaf13f4be14c31d254bf2a19ccf039de49572b9b.
- check_id: C2
  name: Candidate overlay schema
  command: just validate-causal .temp/soil-causal-20261210/clay-candidate/clay.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002982
  summary: Observed terminal session 25658 exit 0. Log SHA256 29e4fb947af467fc77ab707cdd23120aa2c346b6f1c853f1f7cbe4c571b68904.
- check_id: C3
  name: Complete native projection
  command: uv run python .temp/soil-causal-20261210/prove_clay_candidate.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002982
  summary: Observed terminal session 38919 exit 0.
- check_id: C4
  name: Projected strict schema
  command: just validate-strict .temp/soil-causal-20261210/clay-projection/clay.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002982
  summary: Observed terminal session 41661 exit 0. Log SHA256 3297820d694e20207940f7fb07330f4ddbb5872b39c93e2e40f5c525475facb6.
- check_id: C5
  name: Native input and annotation fidelity
  command: uv run python .temp/soil-causal-20261210/inspect_clay_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002982
  summary: Observed terminal session 55452 exit 0.
- check_id: C6
  name: Full quality and applied-product gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002982
  summary: Session 32292 remains live at the frozen base. Maintained application,
    actual events, final products and applied review remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Material identity and broader parent
  outcome: supported
  target_ids:
  - ENVO:00002982
  evidence_ids:
  - E1
  - E2
  summary: ENVO:00002982 clay is a particulate material under ENVO:01000060. The laboratory
    example concerns a constituent clay type; it does not redefine the owner as a
    taxon, culture medium or qualified soil.
- assessment_id: A2
  area: provenance
  topic: Source annotations and lifecycle
  outcome: supported
  target_ids:
  - ENVO:00002982
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Preserve source units, scores, channels, related synonym scopes, all 25
    ranked associations and SEEDED status. None of the PREGO taxon associations is
    used as causal evidence.
- assessment_id: A3
  area: graph
  topic: Experiment scope and supported direction
  outcome: supported
  target_ids:
  - ENVO:00002982
  evidence_ids:
  - E3
  summary: The candidate retains measured endpoints and tested controls. Its scope
    is deliberately limited; no unmeasured mediation chain is inserted.
- assessment_id: A4
  area: completeness
  topic: Application status
  outcome: unknown
  target_ids:
  - ENVO:00002982
  evidence_ids:
  - E4
  summary: The whole private candidate and generated projection were read. This separate
    proposal is outside the exact eighteen-owner batch and the earlier three-owner
    composition proof. Native application and final assessment are outstanding.
actions:
- action_id: A1
  description: Apply the reviewed clay proposal when the frozen validation and prepared
    application sequence permits maintained edits.
  finding_ids: []
  target_ids:
  - ENVO:00002982
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay.yaml
    role: Prospective authoritative graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck source, candidate and current-owner hashes before application; retain
    the experimental scope.
  - Append actual native graph and session histories, validate the overlay and inspect
    a complete forced canary.
  - Preserve identity, source annotations and mapping status; regenerate products
    and run required full quality gates.
  - Save an applied native scientific assessment and retain the earlier partial review
    as immutable evidence.
limitations:
- Private proposal; no maintained input, actual curation event, generated habitat
  or saved review bundle was changed.
- Original publisher Methods, Results, Discussion, tables and figure captions were
  read. Figure images and underlying raw data were not visually inspected or reanalyzed.
- The full-text acquisition ladder encountered HTTP 403; accessible primary web text
  supports the assessment. No local full text or successful shared-library publication
  is claimed.
- This is a bounded laboratory example; it does not assert universal clay-community
  membership, an identified protein mediator or environmental flux.
- Native source annotations were checked against the frozen inventories, not rederived
  from every original PREGO assertion or updated taxonomy.
- Exact local reuse searches included hidden and ignored files within the recorded
  roots. An empty result is not a claim of literature absence.
- The baseline quality gate remains live. The proposed graph has no completed-enrichment
  credit until application and required follow-up are complete.
links:
- https://doi.org/10.1128/AEM.68.12.6256-6262.2002
- https://pubmed.ncbi.nlm.nih.gov/12450850/
```
