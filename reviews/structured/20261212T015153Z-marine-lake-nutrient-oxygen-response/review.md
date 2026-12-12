# Marine lake: a bounded nutrient-addition and oxygen-response experiment

- Review: 20261212T015153Z-marine-lake-nutrient-oxygen-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T01:46:00Z
- Finished UTC: 2026-12-12T01:51:53Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-edge graph captures a selected combined nutrient-addition experiment and two oxygen endpoints in OTM surface-water bottles. It preserves the marine-lake identity, earlier parent correction, omitted source counts and native SEEDED status. No taxon-specific or universal lake mechanism is inferred. Application and its repository gates remain pending.

## Scope And Provenance

Whole maintained record and private projection, exact source and hierarchy rows, earlier finding context and selected original experiment.

Selection: One remaining graphless owner in the frozen soil-related inventory; its definition includes connection through substrate.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 42b844dbf058e69e9eea88d02a9ccee65eb63ec5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03600041 | data/habitats/aquatic/marine_lake.yaml | generated | marine lake |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private overlay schema | passed | True | ENVO:03600041 | Tool session 16699 exited 0; candidate and log hashes retained. |
| Private strict projection validation | passed | True | ENVO:03600041 | Tool session 6259 exited 0 with zero errors. |
| Complete private isolation proof | passed | True | ENVO:03600041 | Tool session 37658 exited 0; only the intended graph field differs among 3,218 complete concepts. |
| Applied repository gates | skipped | True | ENVO:03600041 | The proposal is private. The separate committed-batch QC run is ongoing and has a confirmed biochar test failure; it cannot validate this candidate. |

## Scientific And Domain Assessments

### Lake identity, hierarchy and source units

identity: supported. Targets: ENVO:03600041.

Preserve exact marine-lake grounding, lake-only strict parentage and separate MIxS roles. The source path is retained even though its immediate marine-water parent was excluded. Later samples do not replace frozen source counts or promote native mapping status.

### Co-amendment and separate oxygen endpoints

graph: supported. Targets: ENVO:03600041.

Represent the whole treatment and the two measured responses. Net oxygen loss does not by itself prove suppressed photosynthesis, and dark oxygen consumption does not identify a single biochemical route. No direct mediator edge connects the endpoints.

### Scope and replication

evidence: concern. Targets: ENVO:03600041.

Three assay bottles per condition are not independent lakes or sampling dates. The later analysis is not an independent functional replication. Responses in other lakes vary, so the graph does not assert a universal effect or claim a uniquely causal taxon.

## Findings

### F1: A supported marine-lake bottle experiment is unrepresented

minor / open / confirmed; issue key: envo-03600041-nutrient-oxygen-graph-gap.

The current owner has no causal graph. A bounded nutrient-addition comparison supports context and two oxygen-response edges without changing habitat identity or inferring microbial mediation.

## Recommended Actions And Acceptance Checks

### A1

Apply the reviewed overlay through maintained causal inputs after the current validation and review cycle.

- Retain all non-graph metadata, source omissions, native SEEDED status, parent correction and prior history.
- Append actual graph and session-history events, inspect the forced canary and the complete generated diff.
- Pass strict, evidence, reproduction, product, ontology and full QC gates and save a linked applied review.
- Keep the selected lake/date scope, separate oxygen endpoints and replication and mediation limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/marine_lake.yaml; Complete maintained record, exact source path, parent exclusion, ontology row, BioSample and triad summaries | supports | The exact ENVO identity retains lake as its sole strict parent and SEA-connected habitat scope. The frozen path collapses two GOLD nodes and has zero counts, which are omitted rather than invented. Later 30 BioSamples and 27 triad samples from one study are distinct evidence units. No ITEM decision is present; native SEEDED status remains unchanged. |
| E2 | https://doi.org/10.3389/fmars.2017.00012; Original Methods/Table 1 pages 3–5, Results pages 8–9, Figure 6B/C page 10 visually inspected | supports | A combined ammonium-chloride/sucrose amendment in triplicate OTM surface-water bottles increases dark-bottle oxygen consumption and lowers light-bottle net oxygen production relative to controls. The selected assay is at 1 m for 24 hours on one lake/date. Distinct Tukey letters support the directions; no effect size or unique biochemical mediation is inferred. |
| E3 | https://doi.org/10.1525/elementa.2024.00007; Publisher HTML abstract, introduction, experimental Methods and opening Results; Introduction states functional responses were previously published in Wilson et al. 2017 | supports | The later community analysis reuses the functional experiment. It provides context for avoiding duplicate replication credit. Taxonomic network correlations do not establish a causal mediator in the proposed graph. This is a bounded online reading, not a locally acquired or full-paper reassessment. |
| E4 | src/habitatmech/seed.py; Private complete-concept comparison and entire projected target | supports | Only causal_graphs changes in the proposed target; all 3,217 other complete concepts remain identical. All non-graph fields and both prior generated events remain intact. The full projection was read. Actual graph and session-history events remain pending. |
| E5 | reviews/structured/20261012T063553Z-marine_lake-followup/review.yaml; Both earlier native summaries, assessments, findings and limitations; current exact parent-exclusion row | supports | The earlier hierarchy finding was resolved by removing only the GOLD marine-water contribution. Current lake-only parentage retains that correction. This graph proposal does not change the earlier disposition or certify unrelated source-equivalence and mapping-endpoint issues. |

## Limits And Additional Notes

- This is an unapplied private proposal; no maintained graph, actual curation event or prepared-owner completion credit is claimed.
- The publisher HTML abstract, introduction, Methods, Results and Discussion through the nutrient-addition subsection were inspected. Original PDF pages 3–5 and 8–9 were read; Figure 6 on page 10 and the CC BY notice on page 17 were visually inspected. No all-page, supplement or raw-data reanalysis is claimed.
- The selected experiment has one lake/date and three bottles per light/dark condition. Random allocation and blinding were not established. No sterile control isolates biological from non-biological oxygen demand.
- The selected contrast does not isolate individual substrates, prove synergy, identify a taxon/protein mediator or quantify carbon flux. A lower light-bottle net oxygen endpoint is not itself evidence of photosynthesis inhibition.
- Only bounded portions of the 2024 online paper were inspected to establish reuse and context. It was not downloaded or registered as an additional source file, and adds no independent experimental replication.
- Earlier native reviews were read for summary, finding, assessment and limitation context; their complete source memberships and original literature were not reassessed. The current parent exclusion was inspected directly. No new finding disposition or GitHub issue closure is claimed.
- The original CC BY PDF is preserved. Initial library lookup and ingest failed generically; a filesystem-authorized selected ingest returned exit 2 with a verified durable local object. Drive publication remains pending.
- The separate full QC remains in progress with a confirmed biochar test failure. No applied repository or whole-goal completion follows from the private checks.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T015153Z-marine-lake-nutrient-oxygen-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Marine lake: a bounded nutrient-addition and oxygen-response experiment'
started_at: '2026-12-12T01:46:00Z'
finished_at: '2026-12-12T01:51:53Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-target and projection assessment with exact
    source rows and selected original experimental evidence; not independent peer
    review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A private three-edge graph captures a selected combined nutrient-addition
  experiment and two oxygen endpoints in OTM surface-water bottles. It preserves the
  marine-lake identity, earlier parent correction, omitted source counts and native
  SEEDED status. No taxon-specific or universal lake mechanism is inferred. Application
  and its repository gates remain pending.
source:
  git_revision: 42b844dbf058e69e9eea88d02a9ccee65eb63ec5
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
  - path: data/habitats/aquatic/marine_lake.yaml
    sha256: 1e23a4668fa1d80736642d3772667f5903388998c35c32c88de87e53aea76079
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
  - path: reviews/structured/20261012T054253Z-marine_lake/review.yaml
    sha256: 5e8a6ae9f3713bd495eefa168ae9a55a7c90bd74beaa07ede7fcbe75ed9d2411
    role: context
  - path: reviews/structured/20261012T063553Z-marine_lake-followup/review.yaml
    sha256: 656b03c9f89c91336f5d11c90190bc39e78bdbdb4fb19f88ddf02727b8cf5035
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:03600041
  path: data/habitats/aquatic/marine_lake.yaml
  label: marine lake
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained input or generator context
scope:
  description: Whole maintained record and private projection, exact source and hierarchy
    rows, earlier finding context and selected original experiment.
  selection: One remaining graphless owner in the frozen soil-related inventory; its
    definition includes connection through substrate.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:03600041
  exclusions:
  - target: Universal nutrient limitation and taxon/protein mediation
    reason: The selected graph is limited to an operational bottle-assay response.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/marine_lake.yaml
  locator: Complete maintained record, exact source path, parent exclusion, ontology
    row, BioSample and triad summaries
  summary: The exact ENVO identity retains lake as its sole strict parent and SEA-connected
    habitat scope. The frozen path collapses two GOLD nodes and has zero counts, which
    are omitted rather than invented. Later 30 BioSamples and 27 triad samples from
    one study are distinct evidence units. No ITEM decision is present; native SEEDED
    status remains unchanged.
  accessed_at: '2026-12-12T01:51:53Z'
  support: supports
  snapshot_sha256: 1de1126897d5592067fd7fa0a128c365a600a08942c3c9dc0b12331bb4f96597
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2017.00012
  locator: Original Methods/Table 1 pages 3–5, Results pages 8–9, Figure 6B/C page
    10 visually inspected
  summary: A combined ammonium-chloride/sucrose amendment in triplicate OTM surface-water
    bottles increases dark-bottle oxygen consumption and lowers light-bottle net oxygen
    production relative to controls. The selected assay is at 1 m for 24 hours on
    one lake/date. Distinct Tukey letters support the directions; no effect size or
    unique biochemical mediation is inferred.
  accessed_at: '2026-12-12T01:51:53Z'
  support: supports
  snapshot_sha256: 32c1afb4b4f2579c1c4ab83fe349a088fcba7874ef9c3d7f61f137a2c9513451
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1525/elementa.2024.00007
  locator: Publisher HTML abstract, introduction, experimental Methods and opening
    Results; Introduction states functional responses were previously published in
    Wilson et al. 2017
  summary: The later community analysis reuses the functional experiment. It provides
    context for avoiding duplicate replication credit. Taxonomic network correlations
    do not establish a causal mediator in the proposed graph. This is a bounded online
    reading, not a locally acquired or full-paper reassessment.
  accessed_at: '2026-12-12T01:51:53Z'
  support: supports
  snapshot_sha256: 92168ade2069f7d24118f96e3d677c6be885038196c785ae623cb29f5a84b954
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Private complete-concept comparison and entire projected target
  summary: Only causal_graphs changes in the proposed target; all 3,217 other complete
    concepts remain identical. All non-graph fields and both prior generated events
    remain intact. The full projection was read. Actual graph and session-history
    events remain pending.
  accessed_at: '2026-12-12T01:51:53Z'
  support: supports
  snapshot_sha256: f6e39a37fc4dec546aca20fb2956831e07ed0f953d7285033f09b3441f01e068
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261012T063553Z-marine_lake-followup/review.yaml
  locator: Both earlier native summaries, assessments, findings and limitations; current
    exact parent-exclusion row
  summary: The earlier hierarchy finding was resolved by removing only the GOLD marine-water
    contribution. Current lake-only parentage retains that correction. This graph
    proposal does not change the earlier disposition or certify unrelated source-equivalence
    and mapping-endpoint issues.
  accessed_at: '2026-12-12T01:51:53Z'
  support: supports
  snapshot_sha256: 656b03c9f89c91336f5d11c90190bc39e78bdbdb4fb19f88ddf02727b8cf5035
checks:
- check_id: C1
  name: Private overlay schema
  command: just validate-causal .temp/soil-causal-20261210/marine-lake-wilson2017-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600041
  summary: Tool session 16699 exited 0; candidate and log hashes retained.
- check_id: C2
  name: Private strict projection validation
  command: just validate-strict .temp/soil-causal-20261210/marine-lake-wilson2017-proof/marine_lake.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600041
  summary: Tool session 6259 exited 0 with zero errors.
- check_id: C3
  name: Complete private isolation proof
  command: uv run python .temp/soil-causal-20261210/prove_marine_lake_wilson2017.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600041
  summary: Tool session 37658 exited 0; only the intended graph field differs among
    3,218 complete concepts.
- check_id: C4
  name: Applied repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:03600041
  summary: The proposal is private. The separate committed-batch QC run is ongoing
    and has a confirmed biochar test failure; it cannot validate this candidate.
findings:
- finding_id: F1
  issue_key: envo-03600041-nutrient-oxygen-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported marine-lake bottle experiment is unrepresented
  description: The current owner has no causal graph. A bounded nutrient-addition
    comparison supports context and two oxygen-response edges without changing habitat
    identity or inferring microbial mediation.
  target_ids:
  - ENVO:03600041
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_lake.yaml
    role: Proposed maintained causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A scoped enrichment gap under the active curation goal, not
    a requirement to invent a universal mechanism.
assessments:
- assessment_id: A1
  area: identity
  topic: Lake identity, hierarchy and source units
  outcome: supported
  target_ids:
  - ENVO:03600041
  evidence_ids:
  - E1
  - E5
  summary: Preserve exact marine-lake grounding, lake-only strict parentage and separate
    MIxS roles. The source path is retained even though its immediate marine-water
    parent was excluded. Later samples do not replace frozen source counts or promote
    native mapping status.
- assessment_id: A2
  area: graph
  topic: Co-amendment and separate oxygen endpoints
  outcome: supported
  target_ids:
  - ENVO:03600041
  evidence_ids:
  - E2
  - E4
  summary: Represent the whole treatment and the two measured responses. Net oxygen
    loss does not by itself prove suppressed photosynthesis, and dark oxygen consumption
    does not identify a single biochemical route. No direct mediator edge connects
    the endpoints.
- assessment_id: A3
  area: evidence
  topic: Scope and replication
  outcome: concern
  target_ids:
  - ENVO:03600041
  evidence_ids:
  - E2
  - E3
  summary: Three assay bottles per condition are not independent lakes or sampling
    dates. The later analysis is not an independent functional replication. Responses
    in other lakes vary, so the graph does not assert a universal effect or claim
    a uniquely causal taxon.
actions:
- action_id: A1
  description: Apply the reviewed overlay through maintained causal inputs after the
    current validation and review cycle.
  finding_ids:
  - F1
  target_ids:
  - ENVO:03600041
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_lake.yaml
    role: Proposed maintained causal overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Retain all non-graph metadata, source omissions, native SEEDED status, parent
    correction and prior history.
  - Append actual graph and session-history events, inspect the forced canary and
    the complete generated diff.
  - Pass strict, evidence, reproduction, product, ontology and full QC gates and save
    a linked applied review.
  - Keep the selected lake/date scope, separate oxygen endpoints and replication and
    mediation limits.
limitations:
- This is an unapplied private proposal; no maintained graph, actual curation event
  or prepared-owner completion credit is claimed.
- The publisher HTML abstract, introduction, Methods, Results and Discussion through
  the nutrient-addition subsection were inspected. Original PDF pages 3–5 and 8–9
  were read; Figure 6 on page 10 and the CC BY notice on page 17 were visually inspected.
  No all-page, supplement or raw-data reanalysis is claimed.
- The selected experiment has one lake/date and three bottles per light/dark condition.
  Random allocation and blinding were not established. No sterile control isolates
  biological from non-biological oxygen demand.
- The selected contrast does not isolate individual substrates, prove synergy, identify
  a taxon/protein mediator or quantify carbon flux. A lower light-bottle net oxygen
  endpoint is not itself evidence of photosynthesis inhibition.
- Only bounded portions of the 2024 online paper were inspected to establish reuse
  and context. It was not downloaded or registered as an additional source file, and
  adds no independent experimental replication.
- Earlier native reviews were read for summary, finding, assessment and limitation
  context; their complete source memberships and original literature were not reassessed.
  The current parent exclusion was inspected directly. No new finding disposition
  or GitHub issue closure is claimed.
- The original CC BY PDF is preserved. Initial library lookup and ingest failed generically;
  a filesystem-authorized selected ingest returned exit 2 with a verified durable
  local object. Drive publication remains pending.
- The separate full QC remains in progress with a confirmed biochar test failure.
  No applied repository or whole-goal completion follows from the private checks.
links:
- https://doi.org/10.3389/fmars.2017.00012
- https://doi.org/10.1525/elementa.2024.00007
- https://github.com/CultureBotAI/HabitatMech/issues/1282
```
