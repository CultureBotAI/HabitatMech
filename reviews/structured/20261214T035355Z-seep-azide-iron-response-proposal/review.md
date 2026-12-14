# Seep: iron-mat enrichment response proposal

- Review: 20261214T035355Z-seep-azide-iron-response-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-14T03:47:01Z
- Finished UTC: 2026-12-14T03:53:55Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The primary text supports a bounded enrichment treatment-response graph. The validated private proposal remains unapplied; inherited taxon residency is not newly endorsed.

## Scope And Provenance

Whole current seep record and private graph projection, with exact source rows and selected primary evidence.

Selection: ENVO:01000262 from the remaining terrestrial graphless inventory; outside the frozen 68-owner batch.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2df8c288b3e8f44b9980a2d033fbfe3a77028c09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000262 | data/habitats/terrestrial/seep.yaml | generated | seep |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate | passed | True | ENVO:01000262 | Actual command passed; complete private projection and logs were read. |
| just validate-strict | passed | True | ENVO:01000262 | Actual command passed; complete private projection and logs were read. |
| just validate-causal | passed | True | ENVO:01000262 | Actual command passed; complete private projection and logs were read. |
| just validate-strict | passed | True | ENVO:01000262 | Actual command passed; complete private projection and logs were read. |
| Applied curation acceptance | unavailable | True | ENVO:01000262 | Native events/history, forced canary, regeneration, full QC and applied scientific follow-up remain pending. |

## Scientific And Domain Assessments

### Habitat and sample context

identity: supported. Targets: ENVO:01000262.

The owner denotes the seep feature. The experimental material is sampled iron mat, not a replacement habitat identity; the contextual edge records this distinction.

### Intervention, direction and endpoint

graph: supported. Targets: ENVO:01000262.

The azide comparison supports the reported direction for assayed Fe(III) accumulation in the mixed enrichment. It does not isolate a microbial species, gene or particular biochemical mediator. Replicate allocation remains unclear.

### Preservation of unrelated fields

consistency: supported. Targets: ENVO:01000262.

Only causal_graphs differs in the private projection. Definition, parent, source count and unit, 18 taxon annotations, native status and prior history remain unchanged.

### Taxon residency and culture identity

scope: unknown. Targets: ENVO:01000262.

The experimental enrichment is not an isolated L12 culture. The single amplified genome and broader PREGO associations do not establish the mechanism or independent characteristic residency of every listed taxon.

## Findings

### F1: Supported enrichment-response graph remains unapplied

minor / open / confirmed; issue key: seep-supported-azide-iron-response-graph-not-applied.

The maintained record lacks the scoped graph represented by the private proposal. Actual event/history, forced canary, generation and applied acceptance remain outstanding.

## Recommended Actions And Acceptance Checks

### A1

After the frozen 68-owner batch, reconcile current findings and inputs, then apply the reviewed graph through its authoritative overlay.

- Recheck current source hashes and native finding heads.
- Preserve the three nodes, two edges and experimental limits; append real graph and session history.
- Inspect a forced canary and complete generated diff; regenerate corpus and site and pass required applied checks.
- Save a linked applied scientific assessment without resolving unknown source-association scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/seep.yaml; Whole current record | supports | Graphless EXACT/SEEDED seep record, with one spring parent, 18 PREGO TAXON assertions and 18 ranked taxon associations. Its historical seed event remains intact. |
| E2 | data/raw/ontology_terms.tsv; Row 7766; ontology_subclass_edges.tsv rows 5479 and 5973-5975; PATHS.tsv row 818 | supports | The frozen definition describes water filtering through permeable earth to the surface. The owner is a spring subtype; the source slice also places cold seep beneath it. |
| E3 | data/raw/prego_habitats.tsv; Row 301; prego_habitat_taxa.tsv rows 8497-8514 | supports | The source annotations and count unit are preserved. A Leptothrix ochracea L12 annotation is not identity evidence for the mixed experimental culture. |
| E4 | DOI:10.1128/AEM.02239-17; Energy fueling Results; Collection, In vitro enrichment assembly, and Growth curves Methods | supports | The inspected primary text supports the azide-versus-untreated enrichment response. Original figure pixels and supplemental material were not inspected. |
| E5 | DOI:10.1371/journal.pone.0017769; Methods, Characterization of a freshwater iron seep; site Results | supports | The Lakeside Drive site is explicitly described as a freshwater iron seep and intermittent stream. This supports the sample context only. |
| E6 | .temp/soil-causal-20261210/seep-fleming-private/seep.yaml; Whole private overlay and generated projection | supports | Three nodes separate habitat context, intervention and measured endpoint. One contextual and one experimental edge preserve their different evidential roles. |
| E7 | .temp/soil-causal-20261210/seep-fleming-projection-proof.json; Actual four validation checks and full concept comparison | supports | The checks passed and 3,217 other complete concepts are unchanged. The target projection adds only the graph; no actual event or maintained write has occurred. |
| E8 | .temp/soil-causal-20261210/seep-fleming2018-source-screening.json; Source-reading scope and access limitations | supports | The complete 2018 main scientific text and selected 2011 context were read. The later library get receipt records exit 1, superseding the pending process state in this earlier screening note. No original file was imported or shared. |

## Limits And Additional Notes

- Private unapplied proposal; canonical persistence is deferred while the existing archive check runs.
- This graph records only the reported response direction. Replication and randomization are not established; multiple growth curves under different conditions are not independent replicate treatment pairs.
- A nonspecific inhibitor and xenic culture do not establish a species-exclusive or molecular mechanism. No field rate, significance claim or quantitative effect is represented.
- The reported sheath ANOVA gives p=0.0668. Sheath statistics and inferred gene mechanisms are excluded from this graph.
- Only extracted figure/table text and captions were read; no original figure pixels, full supplements or raw data audit is claimed.
- Library list returned an empty object and get failed generically; these do not prove remote absence. No source file was acquired, imported or shared.
- No actual event/history, full applied QC or whole-goal completion is claimed. The 68-owner plan is unchanged.
- An ignored/hidden-inclusive exact-owner canonical search matched four reviews of other targets. Their target lists, summaries and matching assessments/findings were read; none lists this exact owner as its reviewed target.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T035355Z-seep-azide-iron-response-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Seep: iron-mat enrichment response proposal'
started_at: '2026-12-14T03:47:01Z'
finished_at: '2026-12-14T03:53:55Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent primary-text assessment and full private projection
    review; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 2df8c288b3e8f44b9980a2d033fbfe3a77028c09
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: curation/decisions.tsv
    sha256: 8c1ca9baf3fb75c5ab6a796d64db4ace6f0727c73e21f9adff5e2e7fc80c7a4a
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 3d61a60c6ecc28ff9889a12b3e4d640557cdc75eb5efa56e8ebbc5ff600293f8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/seep.yaml
    sha256: ae1151137886e2b8152af7185bc9e5b37a2986daba69ce76a611dd4bddbbf722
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
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000262
  path: data/habitats/terrestrial/seep.yaml
  label: seep
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/seep.yaml
    role: Potential authoritative graph overlay; not applied
summary: The primary text supports a bounded enrichment treatment-response graph.
  The validated private proposal remains unapplied; inherited taxon residency is not
  newly endorsed.
scope:
  description: Whole current seep record and private graph projection, with exact
    source rows and selected primary evidence.
  selection: ENVO:01000262 from the remaining terrestrial graphless inventory; outside
    the frozen 68-owner batch.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000262
  exclusions:
  - target: Original figure pixels, supplementary data and complete underlying replicate
      allocation
    reason: Unavailable or not inspected; no numerical effect size or statistical
      significance is represented.
  - target: Independent residency and active identifier checks for all inherited PREGO
      taxa
    reason: Source associations are preserved, not used to attribute the intervention
      response to a species.
checks:
- check_id: C1
  name: just validate
  command: just validate data/habitats/terrestrial/seep.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000262
  evidence_ids:
  - E7
  summary: Actual command passed; complete private projection and logs were read.
- check_id: C2
  name: just validate-strict
  command: just validate-strict data/habitats/terrestrial/seep.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000262
  evidence_ids:
  - E7
  summary: Actual command passed; complete private projection and logs were read.
- check_id: C3
  name: just validate-causal
  command: just validate-causal .temp/soil-causal-20261210/seep-fleming-private/seep.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000262
  evidence_ids:
  - E7
  summary: Actual command passed; complete private projection and logs were read.
- check_id: C4
  name: just validate-strict
  command: just validate-strict .temp/soil-causal-20261210/seep-fleming-private/projection-seep.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000262
  evidence_ids:
  - E7
  summary: Actual command passed; complete private projection and logs were read.
- check_id: C5
  name: Applied curation acceptance
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000262
  summary: Native events/history, forced canary, regeneration, full QC and applied
    scientific follow-up remain pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/seep.yaml
  locator: Whole current record
  accessed_at: '2026-12-14T03:53:55Z'
  support: supports
  summary: Graphless EXACT/SEEDED seep record, with one spring parent, 18 PREGO TAXON
    assertions and 18 ranked taxon associations. Its historical seed event remains
    intact.
  snapshot_sha256: ae1151137886e2b8152af7185bc9e5b37a2986daba69ce76a611dd4bddbbf722
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: Row 7766; ontology_subclass_edges.tsv rows 5479 and 5973-5975; PATHS.tsv
    row 818
  accessed_at: '2026-12-14T03:53:55Z'
  support: supports
  summary: The frozen definition describes water filtering through permeable earth
    to the surface. The owner is a spring subtype; the source slice also places cold
    seep beneath it.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: record_content
  reference: data/raw/prego_habitats.tsv
  locator: Row 301; prego_habitat_taxa.tsv rows 8497-8514
  accessed_at: '2026-12-14T03:53:55Z'
  support: supports
  summary: The source annotations and count unit are preserved. A Leptothrix ochracea
    L12 annotation is not identity evidence for the mixed experimental culture.
  snapshot_sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1128/AEM.02239-17
  locator: Energy fueling Results; Collection, In vitro enrichment assembly, and Growth
    curves Methods
  accessed_at: '2026-12-14T03:53:55Z'
  support: supports
  summary: The inspected primary text supports the azide-versus-untreated enrichment
    response. Original figure pixels and supplemental material were not inspected.
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0017769
  locator: Methods, Characterization of a freshwater iron seep; site Results
  accessed_at: '2026-12-14T03:53:55Z'
  support: supports
  summary: The Lakeside Drive site is explicitly described as a freshwater iron seep
    and intermittent stream. This supports the sample context only.
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/seep-fleming-private/seep.yaml
  locator: Whole private overlay and generated projection
  accessed_at: '2026-12-14T03:53:55Z'
  support: supports
  summary: Three nodes separate habitat context, intervention and measured endpoint.
    One contextual and one experimental edge preserve their different evidential roles.
  snapshot_sha256: 18f464ff9280a0a110c6df2e53659bcf00acc34867c8c9d937da4b749207d800
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/seep-fleming-projection-proof.json
  locator: Actual four validation checks and full concept comparison
  accessed_at: '2026-12-14T03:53:55Z'
  support: supports
  summary: The checks passed and 3,217 other complete concepts are unchanged. The
    target projection adds only the graph; no actual event or maintained write has
    occurred.
  snapshot_sha256: 846bfce24714b788217a0a306bd2ab78a5abed74513b5b1692d9a2306abb0fcb
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/seep-fleming2018-source-screening.json
  locator: Source-reading scope and access limitations
  accessed_at: '2026-12-14T03:53:55Z'
  support: supports
  summary: The complete 2018 main scientific text and selected 2011 context were read.
    The later library get receipt records exit 1, superseding the pending process
    state in this earlier screening note. No original file was imported or shared.
  snapshot_sha256: b55c857a7c90503294d8adf7b495c2cda136b164041e42d49ee30f82f8bbe0fe
assessments:
- assessment_id: A1
  area: identity
  topic: Habitat and sample context
  outcome: supported
  target_ids:
  - ENVO:01000262
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: The owner denotes the seep feature. The experimental material is sampled
    iron mat, not a replacement habitat identity; the contextual edge records this
    distinction.
- assessment_id: A2
  area: graph
  topic: Intervention, direction and endpoint
  outcome: supported
  target_ids:
  - ENVO:01000262
  evidence_ids:
  - E4
  - E6
  summary: The azide comparison supports the reported direction for assayed Fe(III)
    accumulation in the mixed enrichment. It does not isolate a microbial species,
    gene or particular biochemical mediator. Replicate allocation remains unclear.
- assessment_id: A3
  area: consistency
  topic: Preservation of unrelated fields
  outcome: supported
  target_ids:
  - ENVO:01000262
  evidence_ids:
  - E1
  - E3
  - E6
  - E7
  summary: Only causal_graphs differs in the private projection. Definition, parent,
    source count and unit, 18 taxon annotations, native status and prior history remain
    unchanged.
- assessment_id: A4
  area: scope
  topic: Taxon residency and culture identity
  outcome: unknown
  target_ids:
  - ENVO:01000262
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The experimental enrichment is not an isolated L12 culture. The single
    amplified genome and broader PREGO associations do not establish the mechanism
    or independent characteristic residency of every listed taxon.
findings:
- finding_id: F1
  issue_key: seep-supported-azide-iron-response-graph-not-applied
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported enrichment-response graph remains unapplied
  target_ids:
  - ENVO:01000262
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/seep.yaml
    role: Potential authoritative graph overlay; not applied
  description: The maintained record lacks the scoped graph represented by the private
    proposal. Actual event/history, forced canary, generation and applied acceptance
    remain outstanding.
  normalization_reason: A supported optional enrichment within the requested goal;
    the absence does not invalidate habitat identity.
actions:
- action_id: A1
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/seep.yaml
    role: Potential authoritative graph overlay; not applied
  description: After the frozen 68-owner batch, reconcile current findings and inputs,
    then apply the reviewed graph through its authoritative overlay.
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck current source hashes and native finding heads.
  - Preserve the three nodes, two edges and experimental limits; append real graph
    and session history.
  - Inspect a forced canary and complete generated diff; regenerate corpus and site
    and pass required applied checks.
  - Save a linked applied scientific assessment without resolving unknown source-association
    scope.
limitations:
- Private unapplied proposal; canonical persistence is deferred while the existing
  archive check runs.
- This graph records only the reported response direction. Replication and randomization
  are not established; multiple growth curves under different conditions are not independent
  replicate treatment pairs.
- A nonspecific inhibitor and xenic culture do not establish a species-exclusive or
  molecular mechanism. No field rate, significance claim or quantitative effect is
  represented.
- The reported sheath ANOVA gives p=0.0668. Sheath statistics and inferred gene mechanisms
  are excluded from this graph.
- Only extracted figure/table text and captions were read; no original figure pixels,
  full supplements or raw data audit is claimed.
- Library list returned an empty object and get failed generically; these do not prove
  remote absence. No source file was acquired, imported or shared.
- No actual event/history, full applied QC or whole-goal completion is claimed. The
  68-owner plan is unchanged.
notes:
- An ignored/hidden-inclusive exact-owner canonical search matched four reviews of
  other targets. Their target lists, summaries and matching assessments/findings were
  read; none lists this exact owner as its reviewed target.
links:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5930342/
- https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0017769
```
