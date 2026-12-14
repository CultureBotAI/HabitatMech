# Chemically enriched sediment: bounded aqueous-response proposal

- Review: 20261213T131116Z-chemically-enriched-sediment-aqueous-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T13:10:10.387670Z
- Finished UTC: 2026-12-13T13:11:16.041460Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One private graph supplies a laboratory enrichment example with two measured aqueous responses. The proposal preserves the broader habitat identity and source associations. It is not applied and reuses an existing experiment without adding independent replication.

## Scope And Provenance

Whole chemically-enriched-sediment record, contributing native inputs and one bounded mechanism example.

Selection: ENVO:00002114 from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8793f10dd3a3e1d53f2039c989e20e4657995d59.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002114 | data/habitats/terrestrial/chemically_enriched_sediment.yaml | generated | chemically enriched sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused native validation: current-strict | passed | True | ENVO:00002114 | Actual exit zero; log SHA256 08a0c8458017e8033c1f53ea5d51e16c936a95115af27fd30bf589ceb28418db. |
| Focused native validation: overlay | passed | True | ENVO:00002114 | Actual exit zero; log SHA256 90e3e20019e92f24a040eee87accafc5dcb657458629c96064ee44bf3f1df238. |
| Focused native validation: projection-strict | passed | True | ENVO:00002114 | Actual exit zero; log SHA256 977c91e90b5ab478fb9fc904f9af58cec5ebf84c0cf6e048d7f56d22f03d2188. |
| Maintained application and full acceptance | unavailable | True | ENVO:00002114 | Private proposal only. Actual event/history, forced canary, regeneration, product checks and full QC remain outstanding. Earlier batch checks do not accept this proposal. |

## Scientific And Domain Assessments

### Broad sediment identity and a laboratory example

identity: supported. Targets: ENVO:00002114.

A chemically amended sediment is a defensible example of the native increased-compound class. It does not replace that class with one contaminant, equate enrichment with harmful contamination or establish a polluted collection site. The sediment parent is strictly broader.

### Source count, score and synonym strength

provenance: supported. Targets: ENVO:00002114.

Preserve the four TAXON units, candidate pool, ranks and score values. Related synonyms remain related; no exact synonym or identity merge is introduced. The PREGO source is retained as an attributed association source, with no ITEM decision or scientific completion inferred.

### Two response edges and one context edge

graph: supported. Targets: ENVO:00002114.

Treatment direction is separated from habitat context. The graph uses measured endpoints and explicitly limits the causal interpretation. It contains no named taxon, gene, protein or mediation chain.

### Shared experiment and category limits

scope: supported. Targets: ENVO:00002114.

The broader and narrower owners can carry the same explicitly scoped example without adding independent replication. The native TERRESTRIAL bucket is preserved, but it is not evidence that this sediment class or its examples are restricted to terrestrial settings.

### Source association roles remain unassessed

provenance: unknown. Targets: ENVO:00002114.

All four exported taxa retain their source labels and scores. This review does not establish their original sampling roles, current taxonomy or characteristic residence, and does not assign any to the experimental community.

### Private proposal is not maintained coverage

completeness: concern. Targets: ENVO:00002114.

The current record still lacks the graph. Focused checks and a private projection do not establish accepted application or exhaustive mechanism coverage.

## Findings

### F1: Supported laboratory example is not maintained

minor / open / confirmed; issue key: envo-00002114-gerlach1999-scoped-graph-missing.

The four-node, three-edge candidate is privately validated but the maintained record remains graphless.

## Recommended Actions And Acceptance Checks

### R1

After frozen53 acceptance, refresh inputs and apply the reviewed graph through its native overlay.

- Refresh all owner hashes and finding heads; save the native scientific assessment with its verified Git base before application.
- Append one actual ADD_CAUSAL_GRAPH event and one native other/CREATE session history using exact slug chemically_enriched_sediment.
- Preserve identity, parent, synonym strength, four TAXON units, associations and SEEDED lifecycle; retain the shared-experiment and endpoint limits.
- Validate the overlay, force and read the whole canary, regenerate without pruning and inspect complete record/site differences.
- Run required strict, causal, evidence, ontology, corpus, product and full QC checks, commit accepted work and save an applied follow-up before resolving F1.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/chemically_enriched_sediment.yaml; Complete maintained YAML | supports | EXACT/SEEDED sediment subclass with an ENVO definition, two PREGO related synonyms, four TAXON units and four ranked source associations. No causal graph or measured environmental parameters are present. |
| E2 | .temp/soil-causal-20261210/chemically-enriched-gerlach1999-private/native-rows.json; All 13 selected rows across ten native input tables | supports | Minted source concept habitatmech:PREGO.ac35195d86 resolves to ENVO:00002114. The ontology supplies sediment as the broader class. The source exports four associations with scores 4, 4, 4 and 3; no item-level curator decision is present for this source. |
| E3 | https://doi.org/10.1016/S0169-7722(98)00139-9; Original Methods 2.2-2.6, Results 3.3 and Conclusions | supports | The selected original text supports the scoped treatment and aqueous endpoints encoded in the proposal. It does not establish organism-specific mediation or broad habitat prevalence. |
| E4 | .temp/soil-causal-20261210/chemically-enriched-gerlach1999-private/source-reading.json; Primary reading scope and retained acquisition receipts | supports | The receipt distinguishes web reading from source-file acquisition and retains earlier failed access outcomes. The source is the same experiment used by the nitrobenzene-enriched-sediment proposal. |
| E5 | .temp/soil-causal-20261210/chemically-enriched-gerlach1999-projection-proof.json; Whole candidate, projection and generated diff | supports | Three focused validators passed. Only causal_graphs changes and 3217 other complete concepts match. No actual graph event, session history or maintained mutation occurred. |
| E6 | .temp/soil-causal-20261210/nitrobenzene-gerlach-candidate/nitrobenzene_enriched_sediment.yaml; Complete prior narrower-habitat candidate | supports | The prior candidate supplies the shared experiment and its declared limits. This broader-owner proposal does not create another independent study. |

## Limits And Additional Notes

- Same-agent partial review; no independent peer review, exhaustive literature coverage or complete ecological assessment of the four source taxa.
- Whole maintained record, candidate, projection, generated diff, native capture and all 13 selected native rows were read.
- Original web-extracted text was read across title/abstract, Methods, Results, figure captions and Conclusions. Original figure pixels, supplements and raw data were not inspected; no digitization, exact effect size or inferential significance is adopted.
- The original nitrobenzene candidate and its source-reading receipt were read. The present graph reuses that experiment and adds zero independent replication.
- The selected source was not downloaded in this continuation. Earlier exact library get ended with exit1 and the direct institutional acquisition returned429; neither proves remote absence or a license diagnosis. No retry, upload or shared-file claim is made.
- Hidden/ignored-inclusive searches for the owner identifier, source key and slug found no maintained overlay or exact archive target review. This bounded result is not a global evidence-absence claim.
- The four source associations and their names are preserved, not taxonomically or ecologically revalidated. Their source score is not a prevalence estimate or causal effect.
- The native category is preserved without claiming all chemical enrichment is terrestrial. No new definition, grounding, source count or measured habitat parameter is authored.
- No canonical save, actual event/history, maintained mutation, commit or applied acceptance has occurred. The frozen53 and later22 queue remain unchanged until this proposal is fully reviewed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T131116Z-chemically-enriched-sediment-aqueous-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Chemically enriched sediment: bounded aqueous-response proposal'
started_at: '2026-12-13T13:10:10.387670Z'
finished_at: '2026-12-13T13:11:16.041460Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole current record,
    all 13 selected native rows, original primary text and complete private candidate/projection/diff.
    No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 8793f10dd3a3e1d53f2039c989e20e4657995d59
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
  - path: curation/record_annotation_corrections.tsv
    sha256: d35322a7e81205a0a6322999fde0f29ef97f5cf5e74e96e7844e2737f8b462a5
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/chemically_enriched_sediment.yaml
    sha256: 12e87e01c2181bf320f4ef97b74aa0a9043b94e81abba3f595dd7ad7b984b152
    role: target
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
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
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
- target_id: ENVO:00002114
  path: data/habitats/terrestrial/chemically_enriched_sediment.yaml
  label: chemically enriched sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chemically_enriched_sediment.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen source attestation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen source taxon associations
summary: One private graph supplies a laboratory enrichment example with two measured
  aqueous responses. The proposal preserves the broader habitat identity and source
  associations. It is not applied and reuses an existing experiment without adding
  independent replication.
scope:
  description: Whole chemically-enriched-sediment record, contributing native inputs
    and one bounded mechanism example.
  selection: ENVO:00002114 from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002114
  exclusions:
  - target: All chemical enrichments and source-taxon ecological roles
    reason: The selected experiment and frozen source rows do not establish these
      broader claims.
checks:
- check_id: C1
  name: 'Focused native validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/chemically_enriched_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002114
  summary: Actual exit zero; log SHA256 08a0c8458017e8033c1f53ea5d51e16c936a95115af27fd30bf589ceb28418db.
- check_id: C2
  name: 'Focused native validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/chemically-enriched-gerlach1999-private/chemically_enriched_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002114
  summary: Actual exit zero; log SHA256 90e3e20019e92f24a040eee87accafc5dcb657458629c96064ee44bf3f1df238.
- check_id: C3
  name: 'Focused native validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/chemically-enriched-gerlach1999-private/projection-chemically-enriched-sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002114
  summary: Actual exit zero; log SHA256 977c91e90b5ab478fb9fc904f9af58cec5ebf84c0cf6e048d7f56d22f03d2188.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002114
  summary: Private proposal only. Actual event/history, forced canary, regeneration,
    product checks and full QC remain outstanding. Earlier batch checks do not accept
    this proposal.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/chemically_enriched_sediment.yaml
  locator: Complete maintained YAML
  summary: EXACT/SEEDED sediment subclass with an ENVO definition, two PREGO related
    synonyms, four TAXON units and four ranked source associations. No causal graph
    or measured environmental parameters are present.
  accessed_at: '2026-12-13T13:11:16.041460Z'
  support: supports
  snapshot_sha256: 12e87e01c2181bf320f4ef97b74aa0a9043b94e81abba3f595dd7ad7b984b152
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/chemically-enriched-gerlach1999-private/native-rows.json
  locator: All 13 selected rows across ten native input tables
  summary: Minted source concept habitatmech:PREGO.ac35195d86 resolves to ENVO:00002114.
    The ontology supplies sediment as the broader class. The source exports four associations
    with scores 4, 4, 4 and 3; no item-level curator decision is present for this
    source.
  accessed_at: '2026-12-13T13:11:16.041460Z'
  support: supports
  snapshot_sha256: 688fd2317490e94c35dc47e909b4ea96fd135a9cf308103bfcd6cbdbc6828349
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/S0169-7722(98)00139-9
  locator: Original Methods 2.2-2.6, Results 3.3 and Conclusions
  summary: The selected original text supports the scoped treatment and aqueous endpoints
    encoded in the proposal. It does not establish organism-specific mediation or
    broad habitat prevalence.
  accessed_at: '2026-12-13T13:11:16.041460Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/chemically-enriched-gerlach1999-private/source-reading.json
  locator: Primary reading scope and retained acquisition receipts
  summary: The receipt distinguishes web reading from source-file acquisition and
    retains earlier failed access outcomes. The source is the same experiment used
    by the nitrobenzene-enriched-sediment proposal.
  accessed_at: '2026-12-13T13:11:16.041460Z'
  support: supports
  snapshot_sha256: 88de76131b6b0941bfd56817e8f292d5889c427e375ae8dd0bcc9867525dde61
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/chemically-enriched-gerlach1999-projection-proof.json
  locator: Whole candidate, projection and generated diff
  summary: Three focused validators passed. Only causal_graphs changes and 3217 other
    complete concepts match. No actual graph event, session history or maintained
    mutation occurred.
  accessed_at: '2026-12-13T13:11:16.041460Z'
  support: supports
  snapshot_sha256: 7a95f73695a8c18e2b534a22f818c3d2236dc7a4040f76eace67d5a36e28ffe8
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/nitrobenzene-gerlach-candidate/nitrobenzene_enriched_sediment.yaml
  locator: Complete prior narrower-habitat candidate
  summary: The prior candidate supplies the shared experiment and its declared limits.
    This broader-owner proposal does not create another independent study.
  accessed_at: '2026-12-13T13:11:16.041460Z'
  support: supports
  snapshot_sha256: eab915807bd048dec81002e8bb29dc0c250fc959ebc0a51fc850b98c4c1b4bf4
assessments:
- assessment_id: A1
  area: identity
  topic: Broad sediment identity and a laboratory example
  outcome: supported
  target_ids:
  - ENVO:00002114
  evidence_ids:
  - E1
  - E2
  - E3
  summary: A chemically amended sediment is a defensible example of the native increased-compound
    class. It does not replace that class with one contaminant, equate enrichment
    with harmful contamination or establish a polluted collection site. The sediment
    parent is strictly broader.
- assessment_id: A2
  area: provenance
  topic: Source count, score and synonym strength
  outcome: supported
  target_ids:
  - ENVO:00002114
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Preserve the four TAXON units, candidate pool, ranks and score values.
    Related synonyms remain related; no exact synonym or identity merge is introduced.
    The PREGO source is retained as an attributed association source, with no ITEM
    decision or scientific completion inferred.
- assessment_id: A3
  area: graph
  topic: Two response edges and one context edge
  outcome: supported
  target_ids:
  - ENVO:00002114
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Treatment direction is separated from habitat context. The graph uses measured
    endpoints and explicitly limits the causal interpretation. It contains no named
    taxon, gene, protein or mediation chain.
- assessment_id: A4
  area: scope
  topic: Shared experiment and category limits
  outcome: supported
  target_ids:
  - ENVO:00002114
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  summary: The broader and narrower owners can carry the same explicitly scoped example
    without adding independent replication. The native TERRESTRIAL bucket is preserved,
    but it is not evidence that this sediment class or its examples are restricted
    to terrestrial settings.
- assessment_id: A5
  area: provenance
  topic: Source association roles remain unassessed
  outcome: unknown
  target_ids:
  - ENVO:00002114
  evidence_ids:
  - E1
  - E2
  summary: All four exported taxa retain their source labels and scores. This review
    does not establish their original sampling roles, current taxonomy or characteristic
    residence, and does not assign any to the experimental community.
- assessment_id: A6
  area: completeness
  topic: Private proposal is not maintained coverage
  outcome: concern
  target_ids:
  - ENVO:00002114
  evidence_ids:
  - E5
  summary: The current record still lacks the graph. Focused checks and a private
    projection do not establish accepted application or exhaustive mechanism coverage.
findings:
- finding_id: F1
  issue_key: envo-00002114-gerlach1999-scoped-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported laboratory example is not maintained
  description: The four-node, three-edge candidate is privately validated but the
    maintained record remains graphless.
  target_ids:
  - ENVO:00002114
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chemically_enriched_sediment.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A goal-specific scoped example remains unapplied; no general
    or exhaustive causal claim is made.
actions:
- action_id: R1
  description: After frozen53 acceptance, refresh inputs and apply the reviewed graph
    through its native overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002114
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chemically_enriched_sediment.yaml
    role: Proposed native causal overlay
  generator: Native causal loader, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh all owner hashes and finding heads; save the native scientific assessment
    with its verified Git base before application.
  - Append one actual ADD_CAUSAL_GRAPH event and one native other/CREATE session history
    using exact slug chemically_enriched_sediment.
  - Preserve identity, parent, synonym strength, four TAXON units, associations and
    SEEDED lifecycle; retain the shared-experiment and endpoint limits.
  - Validate the overlay, force and read the whole canary, regenerate without pruning
    and inspect complete record/site differences.
  - Run required strict, causal, evidence, ontology, corpus, product and full QC checks,
    commit accepted work and save an applied follow-up before resolving F1.
limitations:
- Same-agent partial review; no independent peer review, exhaustive literature coverage
  or complete ecological assessment of the four source taxa.
- Whole maintained record, candidate, projection, generated diff, native capture and
  all 13 selected native rows were read.
- Original web-extracted text was read across title/abstract, Methods, Results, figure
  captions and Conclusions. Original figure pixels, supplements and raw data were
  not inspected; no digitization, exact effect size or inferential significance is
  adopted.
- The original nitrobenzene candidate and its source-reading receipt were read. The
  present graph reuses that experiment and adds zero independent replication.
- The selected source was not downloaded in this continuation. Earlier exact library
  get ended with exit1 and the direct institutional acquisition returned429; neither
  proves remote absence or a license diagnosis. No retry, upload or shared-file claim
  is made.
- Hidden/ignored-inclusive searches for the owner identifier, source key and slug
  found no maintained overlay or exact archive target review. This bounded result
  is not a global evidence-absence claim.
- The four source associations and their names are preserved, not taxonomically or
  ecologically revalidated. Their source score is not a prevalence estimate or causal
  effect.
- The native category is preserved without claiming all chemical enrichment is terrestrial.
  No new definition, grounding, source count or measured habitat parameter is authored.
- No canonical save, actual event/history, maintained mutation, commit or applied
  acceptance has occurred. The frozen53 and later22 queue remain unchanged until this
  proposal is fully reviewed.
links:
- https://doi.org/10.1016/S0169-7722(98)00139-9
- .temp/soil-causal-20261210/chemically-enriched-gerlach1999-projection-proof.json
- .temp/soil-causal-20261210/chemically-enriched-gerlach1999-proposal-reading.json
- reviews/structured/20261213T014302Z-nitrobenzene-sediment-starch-assay-proposal/review.yaml
```
