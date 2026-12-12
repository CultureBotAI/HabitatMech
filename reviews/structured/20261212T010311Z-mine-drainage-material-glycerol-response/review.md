# Mine drainage-associated material: a bounded glycerol–pH response

- Review: 20261212T010311Z-mine-drainage-material-glycerol-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T00:55:00Z
- Finished UTC: 2026-12-12T01:03:11Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private two-edge graph preserves the limited sediment-pH response to glycerol addition in acidic mine-water columns. The broad material identity and all source metadata remain unchanged. The source lacks within-sample treatment replication and does not establish a unique microbial mediator. Application and its repository gates remain pending.

## Scope And Provenance

Complete target and proposed projection, exact authoritative rows, normalized source summaries and selected original intervention evidence.

Selection: One remaining graphless owner in the frozen soil-source routes.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 42b844dbf058e69e9eea88d02a9ccee65eb63ec5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.acc3f2cd61 | data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml | generated | mine drainage-associated environmental material |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private overlay schema | passed | True | habitatmech:GOLD.acc3f2cd61 | Tool session 4466 exited 0; exact candidate and log hashes are retained. |
| Maintained and private strict validation | passed | True | habitatmech:GOLD.acc3f2cd61 | Tool session 75081 exited 0; both records passed with no errors. |
| Complete private isolation proof | passed | True | habitatmech:GOLD.acc3f2cd61 | Tool session 34610 exited 0; one graph field differs among 3,218 complete concepts. |
| Applied repository gates | skipped | True | habitatmech:GOLD.acc3f2cd61 | The candidate is private. The ongoing committed-batch QC run cannot validate an unapplied proposal. |

## Scientific And Domain Assessments

### Material identity and source context

identity: supported. Targets: habitatmech:GOLD.acc3f2cd61.

The environmental-material genus accommodates the observed source mixtures. The selected acidic sediment is an example within the class, not a new universal definition. Preserve the organism and sample units separately.

### Glycerol addition and sediment pH

graph: supported. Targets: habitatmech:GOLD.acc3f2cd61.

The two edges capture experimental context and a qualitative measured response. Scope includes column handling, dose, comparator, duration and the absence of within-source replication. No sulfate-reduction, taxon or protein mediator is asserted.

### Limits of experimental replication

evidence: concern. Targets: habitatmech:GOLD.acc3f2cd61.

The three selected contrasts come from two lakes, and the sequencing triplicates are technical aliquots. Treat this as limited experimental support, not a replicated effect-size estimate or a completed mechanistic explanation.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Apply the bounded graph through a maintained overlay after the current committed validation run and applied reviews finish.

- Preserve all non-graph target fields, source counts and units, native status and prior history.
- Record actual graph and append-only history events; inspect forced canary and complete regeneration.
- Run strict, evidence, reproduction, product, ontology and full QC gates, and save a linked applied assessment.
- Retain the explicit replication limits and do not promote community association to causal mediation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml; Complete maintained target, all exact source/decision rows and environmental-material genus | supports | The minted owner denotes material in contact with mine drainage. Retain its broad material identity, six ORGANISM assertions, source path, bare-label exclusion and native reviewed status. No characteristic taxon or experimental parameter is supplied by this record. |
| E2 | data/raw/gold_path_triads.tsv; Normalized Mine drainage path; node 4221, three triad summaries, two study rows and BioSample summary | supports | Omitting the empty source-path level connects the vocabulary node to seven BioSamples and two studies. The local and medium top shares are 0.57, so neither acidity nor sediment is universal. These sample units are separate from the six organism assertions. |
| E3 | https://doi.org/10.3389/fbioe.2022.978728; Original Methods 2.1–2.3, PDF pages 3–5; Figure 2A–C, page 6; Results 3.1.1–3.1.2, pages 7–8 | supports | Glycerol addition at 18 mM is compared with no addition in sediment–water columns from two acidic pit lakes. The FC18, FC0 and GU0 comparisons show higher sediment pH after amendment. Each source has one column per treatment; two sources are depths of the same lake. The result supports a limited qualitative response, without treatment replication or taxon-specific mediation. |
| E4 | src/habitatmech/seed.py; Complete private build_corpus/build_document comparison with the clean committed baseline | supports | Only the target causal_graphs field changes; all 3,217 other complete concepts remain identical. The projected target retains its identity, source units, parent, native status and all four prior generated events. The whole projection was inspected. |
| E5 | scripts/record_review.py; Native input capture and historical-byte verification against 42b844dbf058e69e9eea88d02a9ccee65eb63ec5 | supports | The source commit and hashes are retained. The private assessment uses git_commit only after historical-byte verification. Applied QC is not inferred from the separate ongoing gate. |

## Limits And Additional Notes

- This is a private proposal; no maintained graph, actual curation event or prepared-owner credit is claimed.
- Original PDF pages 1–8 and the beginning of Results 3.2 on page 9 were read; Figure 2 and the page 1 license were visually inspected. No whole-paper, supplementary-data or raw-data reassessment is claimed.
- The selected experiment has one column per treatment for each source sample. Randomization and blinding were not established. Two sample depths belong to the same lake.
- The 4 degree Celsius comparison is not sterile. No killed control, matched alternative carbon source or sulfate-inhibition comparison isolates microbial mediation.
- No numeric field-remediation benefit, statistical treatment effect, universal pH response or exact protein/taxon cause is inferred.
- Native normalized triad summaries were read; their seven samples are not seven additional organism assertions or a complete reconstruction of individual GOLD memberships.
- Earlier issue #2431 is closed and the current record uses the broader material definition. No issue was changed and no new whole-issue audit is claimed.
- The original paper has a CC BY notice. The initial CLI attempt failed generically; an authorized filesystem retry returned exit 2 with a verified durable local object. Selected Drive publication remains pending.
- Full QC is running on the separate committed 82-owner batch. Its eventual result will not validate this private proposal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T010311Z-mine-drainage-material-glycerol-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Mine drainage-associated material: a bounded glycerol–pH response'
started_at: '2026-12-12T00:55:00Z'
finished_at: '2026-12-12T01:03:11Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-target and projection review with selected
    original methods, results and Figure 2; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A private two-edge graph preserves the limited sediment-pH response to glycerol
  addition in acidic mine-water columns. The broad material identity and all source
  metadata remain unchanged. The source lacks within-sample treatment replication
  and does not establish a unique microbial mediator. Application and its repository
  gates remain pending.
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
  - path: data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
    sha256: 72a63ea3600bbb4ec4a11430359b79910c851866d379be9fb8348fad1e797b14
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.acc3f2cd61
  path: data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
  label: mine drainage-associated environmental material
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native authoritative input or generator context
scope:
  description: Complete target and proposed projection, exact authoritative rows,
    normalized source summaries and selected original intervention evidence.
  selection: One remaining graphless owner in the frozen soil-source routes.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.acc3f2cd61
  exclusions:
  - target: Universal mine-drainage remediation and taxon/protein-specific mediation
    reason: The experiment supplies limited column contrasts and endpoint community
      associations.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
  locator: Complete maintained target, all exact source/decision rows and environmental-material
    genus
  summary: The minted owner denotes material in contact with mine drainage. Retain
    its broad material identity, six ORGANISM assertions, source path, bare-label
    exclusion and native reviewed status. No characteristic taxon or experimental
    parameter is supplied by this record.
  accessed_at: '2026-12-12T01:03:11Z'
  support: supports
  snapshot_sha256: 236ef2c98b1dd3ed225da7c977836586b68b6dfca4f5c1b30b7c18a352a00f59
- evidence_id: E2
  kind: record_content
  reference: data/raw/gold_path_triads.tsv
  locator: Normalized Mine drainage path; node 4221, three triad summaries, two study
    rows and BioSample summary
  summary: Omitting the empty source-path level connects the vocabulary node to seven
    BioSamples and two studies. The local and medium top shares are 0.57, so neither
    acidity nor sediment is universal. These sample units are separate from the six
    organism assertions.
  accessed_at: '2026-12-12T01:03:11Z'
  support: supports
  snapshot_sha256: 574cdb665936d3a754723c4af9614ce048169e6037265fb855b6db90880496d9
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2022.978728
  locator: Original Methods 2.1–2.3, PDF pages 3–5; Figure 2A–C, page 6; Results 3.1.1–3.1.2,
    pages 7–8
  summary: Glycerol addition at 18 mM is compared with no addition in sediment–water
    columns from two acidic pit lakes. The FC18, FC0 and GU0 comparisons show higher
    sediment pH after amendment. Each source has one column per treatment; two sources
    are depths of the same lake. The result supports a limited qualitative response,
    without treatment replication or taxon-specific mediation.
  accessed_at: '2026-12-12T01:03:11Z'
  support: supports
  snapshot_sha256: 40900d0f3745c28d0dc732d5f26351029f74ad4fb8fa8aa7afab666c5b7af2ac
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private build_corpus/build_document comparison with the clean
    committed baseline
  summary: Only the target causal_graphs field changes; all 3,217 other complete concepts
    remain identical. The projected target retains its identity, source units, parent,
    native status and all four prior generated events. The whole projection was inspected.
  accessed_at: '2026-12-12T01:03:11Z'
  support: supports
  snapshot_sha256: 58144d8c37e8442903e6cd3e70be494ce07b80f7e9cacc9ecee17672650661a1
- evidence_id: E5
  kind: validation
  reference: scripts/record_review.py
  locator: Native input capture and historical-byte verification against 42b844dbf058e69e9eea88d02a9ccee65eb63ec5
  summary: The source commit and hashes are retained. The private assessment uses
    git_commit only after historical-byte verification. Applied QC is not inferred
    from the separate ongoing gate.
  accessed_at: '2026-12-12T01:03:11Z'
  support: supports
  snapshot_sha256: acb530dc85e79e9b1cc03dfba139dcb05d18e4ab1039be7cd57613a0feaf55fc
checks:
- check_id: C1
  name: Private overlay schema
  command: just validate-causal .temp/soil-causal-20261210/mine-drainage-ilin2022-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  summary: Tool session 4466 exited 0; exact candidate and log hashes are retained.
- check_id: C2
  name: Maintained and private strict validation
  command: just validate-strict data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
    .temp/soil-causal-20261210/mine-drainage-ilin2022-proof/mine_drainage__bd3e47d7.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  summary: Tool session 75081 exited 0; both records passed with no errors.
- check_id: C3
  name: Complete private isolation proof
  command: uv run python .temp/soil-causal-20261210/prove_mine_drainage_ilin2022.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  summary: Tool session 34610 exited 0; one graph field differs among 3,218 complete
    concepts.
- check_id: C4
  name: Applied repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  summary: The candidate is private. The ongoing committed-batch QC run cannot validate
    an unapplied proposal.
findings: []
assessments:
- assessment_id: A1
  area: identity
  topic: Material identity and source context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  evidence_ids:
  - E1
  - E2
  summary: The environmental-material genus accommodates the observed source mixtures.
    The selected acidic sediment is an example within the class, not a new universal
    definition. Preserve the organism and sample units separately.
- assessment_id: A2
  area: graph
  topic: Glycerol addition and sediment pH
  outcome: supported
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  evidence_ids:
  - E3
  - E4
  summary: The two edges capture experimental context and a qualitative measured response.
    Scope includes column handling, dose, comparator, duration and the absence of
    within-source replication. No sulfate-reduction, taxon or protein mediator is
    asserted.
- assessment_id: A3
  area: evidence
  topic: Limits of experimental replication
  outcome: concern
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  evidence_ids:
  - E3
  summary: The three selected contrasts come from two lakes, and the sequencing triplicates
    are technical aliquots. Treat this as limited experimental support, not a replicated
    effect-size estimate or a completed mechanistic explanation.
actions:
- action_id: A1
  description: Apply the bounded graph through a maintained overlay after the current
    committed validation run and applied reviews finish.
  finding_ids: []
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_drainage__bd3e47d7.yaml
    role: Proposed maintained causal overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all non-graph target fields, source counts and units, native status and
    prior history.
  - Record actual graph and append-only history events; inspect forced canary and
    complete regeneration.
  - Run strict, evidence, reproduction, product, ontology and full QC gates, and save
    a linked applied assessment.
  - Retain the explicit replication limits and do not promote community association
    to causal mediation.
limitations:
- This is a private proposal; no maintained graph, actual curation event or prepared-owner
  credit is claimed.
- Original PDF pages 1–8 and the beginning of Results 3.2 on page 9 were read; Figure
  2 and the page 1 license were visually inspected. No whole-paper, supplementary-data
  or raw-data reassessment is claimed.
- The selected experiment has one column per treatment for each source sample. Randomization
  and blinding were not established. Two sample depths belong to the same lake.
- The 4 degree Celsius comparison is not sterile. No killed control, matched alternative
  carbon source or sulfate-inhibition comparison isolates microbial mediation.
- No numeric field-remediation benefit, statistical treatment effect, universal pH
  response or exact protein/taxon cause is inferred.
- Native normalized triad summaries were read; their seven samples are not seven additional
  organism assertions or a complete reconstruction of individual GOLD memberships.
- 'Earlier issue #2431 is closed and the current record uses the broader material
  definition. No issue was changed and no new whole-issue audit is claimed.'
- The original paper has a CC BY notice. The initial CLI attempt failed generically;
  an authorized filesystem retry returned exit 2 with a verified durable local object.
  Selected Drive publication remains pending.
- Full QC is running on the separate committed 82-owner batch. Its eventual result
  will not validate this private proposal.
links:
- https://doi.org/10.3389/fbioe.2022.978728
- https://github.com/CultureBotAI/HabitatMech/issues/2431
```
