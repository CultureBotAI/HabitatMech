# Salinity and sulfate reduction in Mono Lake sediment

- Review: 20261215T105303Z-saline-lake-sediment-sulfate-and-alias
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:49:25.722429Z
- Finished UTC: 2026-12-15T10:53:03.704666Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Potential sulfate reduction was lower at 90 g/L than at 25 g/L in lactate-amended Mono Lake sediment slurries. The existing ENVO synonym-scope finding remains open because the native representation cannot store both sources at the corrected scope.

## Scope And Provenance

One sediment owner, one salinity contrast in its sampled material, one source-specific synonym and the existing finding lineage.

Selection: The authors sampled bottom sediment in an explicitly saline lake. The ENVO material definition matches that sample.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002209 | data/habitats/aquatic/saline_lake_sediment.yaml | generated | saline lake sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002209 | The committed target passes schema validation. |
| baseline-strict | passed | True | ENVO:00002209 | The committed record passes closed-schema checks. |
| candidate-graph | passed | True | ENVO:00002209 | The native validator accepted the four-node, three-edge candidate. |
| candidate-record | passed | True | ENVO:00002209 | The native writer produced a projected target that passes strict validation. |
| Trial source-specific synonym correction | failed | False | ENVO:00002209 | The native corpus builder rejected the proposed alias before application because the spelling already carries an independent PREGO assertion. The accepted graph-only candidate preserves both baseline aliases. |

## Scientific And Domain Assessments

### Sample and ontology identity

identity: supported. Targets: ENVO:00002209.

Littoral bottom sediment is a direct example of saline lake sediment. October F1 remains resolved and the only current genus is lake sediment.

### Experimental direction

graph: supported. Targets: ENVO:00002209.

The graph traces material provenance and reports the lower potential sulfate reduction rate at the higher salinity. The two published values use the same tracer, lactate and sulfate conditions.

### Typed synonym

scope: concern. Targets: ENVO:00002209.

The original ENVO scope is related. The current record calls the ENVO alias exact and its PREGO counterpart related. The native guard rejected a record-only correction, so the two source entries remain unchanged.

## Findings

### F2: The ENVO alias soda lake sediment has the wrong scope

major / open / confirmed; issue key: envo-00002209-ontology-synonym-scope.

ENVO marks soda lake sediment as related. The identically spelled PREGO related annotation already occupies the destination key. The native correction guard rejects the proposed change because both sources are present.

Disposition: The source scope is confirmed. The current synonym representation cannot retain ENVO and PREGO independently at the same corrected spelling and scope. The failed standalone table candidate was excluded.

### F3: The measured Mono Lake slurry response is missing

minor / open / confirmed; issue key: envo-00002209-sediment-salinity-sulfate-reduction.

A controlled salinity contrast supplies an experimental example for this sediment owner. The existing corpus record has no graph for this result.

## Recommended Actions And Acceptance Checks

### A1

Retain the open source-scope finding until the native synonym representation can preserve multiple sources sharing a spelling and scope.

- Preserve both ENVO and PREGO attribution when both assert a related synonym for the same spelling. Validate native regeneration before closing the source-scope finding.

### A2

Add the source-linked environmental sulfate-reduction graph.

- Verify the source site, salinity values, rate units, replicate unit and assay duration against the original paper. Record the actual graph event and input history. Force the canary and validate the resulting record.
- Assess the integrated changes and full generated products before closing this finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/saline_lake_sediment.yaml; Current record and its source attestations | supports | The generated record denotes material covering the bottom of a saline lake. It retains ENVO:00000546 lake sediment as genus, 43 GOLD organism assertions and 355 PREGO taxon assertions. |
| E2 | reviews/structured/20261012T115107Z-saline_lake_sediment-followup/review.yaml; Resolved F1 and open F2 | supports | The October follow-up retained the distinction between sediment and the whole lake. Its open F2 documents the source-specific synonym scope error. |
| E3 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Pinned ENVO release 2026-10-23, entire ENVO:00002209 stanza | supports | The ontology records soda lake sediment as RELATED. It gives lake sediment as the parent and treats the saline lake as an adjacent entity. |
| E4 | https://doi.org/10.1128/AEM.00771-07; Kulp et al. (2007), p. 5131, field site and sampling, slurry preparation and sulfate bioassay | supports | Surficial material was taken from the upper 6–8 cm in the shallow littoral zone of Mono Lake in May 2005. Triplicate slurries used artificial lake water adjusted with sodium chloride. Equal sulfate and lactate conditions in the selected arms permit a within-study contrast. The tracer assay quantified radiolabeled sulfide after seven days. |
| E5 | https://doi.org/10.1128/AEM.00771-07; p. 5134, sulfate-reduction Results and original Figure 4D | supports | The open symbols designate Mono Lake. The authors report 0.66 micromoles per milliliter per day at 25 g/L total salinity and 0.26 at 90 g/L. The comparison is between matched lactate-amended sediment slurries. |
| E6 | src/habitatmech/curate/record_annotation_corrections.py; Guard in apply_record_annotation_corrections (lines 95–98), current ENVO and PREGO source assertions | supports | The candidate ENVO correction was rejected by the native guard. The same wording already appears from PREGO at RELATED. The concept stores one source for each spelling and scope. The validated graph-only projection preserves both current annotations and all 3,217 other concepts. |
| E7 | curation/causal_graphs/hypersaline_soda_lake.yaml; Neighboring hypersaline soda lake overlay | supports | The neighboring owner describes a different lake class, study sites and microbial claims. The Mono Lake sulfate assay reports a sediment-material response. |

## Limits And Additional Notes

- Replicates were laboratory slurries from the sampled sediment. The primary paper does not give a pairwise significance test for the two selected values or establish an in situ rate, a responsible taxon or a specific molecular mediator.
- The source PDF bears an all-rights-reserved notice and was retained locally. The study’s separate electron-donor, other redox-process, second-lake and community-composition results fall outside this assessment.
- The open findings describe the reviewed Git revision. Integrated acceptance and subsequent dispositions are separate.
- The validated application is graph-only. The attempted source-specific synonym correction failed the native guard because the target spelling and scope already carry independent PREGO provenance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T105303Z-saline-lake-sediment-sulfate-and-alias
kind: record
repository: CultureBotAI/HabitatMech
title: Salinity and sulfate reduction in Mono Lake sediment
started_at: '2026-12-15T10:49:25.722429Z'
finished_at: '2026-12-15T10:53:03.704666Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the original article, figure and ontology
    entry and prepared the scoped candidate.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: Potential sulfate reduction was lower at 90 g/L than at 25 g/L in lactate-amended
  Mono Lake sediment slurries. The existing ENVO synonym-scope finding remains open
  because the native representation cannot store both sources at the corrected scope.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/hypersaline_soda_lake.yaml
    sha256: 177f484124fc56f904e6ec3b9d0a016c8b35ad79e0a8d493abe910b3980347bc
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 4e4c9240315750d4537b713c16dc7133827fe735e74746f06b8b05d1248fb432
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/saline_lake_sediment.yaml
    sha256: 4be81b47184b23b90247e7207ca007e3bdffbd183e75635a09939e9471f96fb0
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
  - path: reviews/structured/20261012T111106Z-saline_lake_sediment/review.yaml
    sha256: b8890f1568c0ec2454e132dbf7067ed5aaabef86403f8a5daad46319b44d9da4
    role: context
  - path: reviews/structured/20261012T115107Z-saline_lake_sediment-followup/review.yaml
    sha256: 738705016f2073fe27777e331927e9615954b0a6a3ea52d2368d1c523fa7d96b
    role: context
  - path: src/habitatmech/curate/record_annotation_corrections.py
    sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00002209
  path: data/habitats/aquatic/saline_lake_sediment.yaml
  label: saline lake sediment
  kind: generated
  record_class: HabitatRecord
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_lake_sediment.yaml
    role: Reviewed causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded, source-specific synonym scope
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Retained site-context parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: GOLD and PREGO decisions
scope:
  description: One sediment owner, one salinity contrast in its sampled material,
    one source-specific synonym and the existing finding lineage.
  selection: The authors sampled bottom sediment in an explicitly saline lake. The
    ENVO material definition matches that sample.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002209
  exclusions: []
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/saline_lake_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002209
  summary: The committed target passes schema validation.
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/aquatic/saline_lake_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002209
  summary: The committed record passes closed-schema checks.
- check_id: C3
  name: candidate-graph
  command: just validate-causal .temp/saline-work/proposal/causal_graphs/saline_lake_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002209
  summary: The native validator accepted the four-node, three-edge candidate.
- check_id: C4
  name: candidate-record
  command: just validate-strict .temp/saline-work/proposal/saline_lake_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002209
  summary: The native writer produced a projected target that passes strict validation.
- check_id: C5
  name: Trial source-specific synonym correction
  command: ../../.venv/bin/python .temp/saline-work/prepare.py
  required: false
  status: failed
  exit_code: 1
  target_ids:
  - ENVO:00002209
  summary: The native corpus builder rejected the proposed alias before application
    because the spelling already carries an independent PREGO assertion. The accepted
    graph-only candidate preserves both baseline aliases.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/saline_lake_sediment.yaml
  locator: Current record and its source attestations
  summary: The generated record denotes material covering the bottom of a saline lake.
    It retains ENVO:00000546 lake sediment as genus, 43 GOLD organism assertions and
    355 PREGO taxon assertions.
  accessed_at: '2026-12-15T10:53:03.704666Z'
  support: supports
  snapshot_sha256: 4be81b47184b23b90247e7207ca007e3bdffbd183e75635a09939e9471f96fb0
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261012T115107Z-saline_lake_sediment-followup/review.yaml
  locator: Resolved F1 and open F2
  summary: The October follow-up retained the distinction between sediment and the
    whole lake. Its open F2 documents the source-specific synonym scope error.
  accessed_at: '2026-12-15T10:53:03.704666Z'
  support: supports
  snapshot_sha256: 738705016f2073fe27777e331927e9615954b0a6a3ea52d2368d1c523fa7d96b
- evidence_id: E3
  kind: authority
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Pinned ENVO release 2026-10-23, entire ENVO:00002209 stanza
  summary: The ontology records soda lake sediment as RELATED. It gives lake sediment
    as the parent and treats the saline lake as an adjacent entity.
  accessed_at: '2026-12-15T10:53:03.704666Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.00771-07
  locator: Kulp et al. (2007), p. 5131, field site and sampling, slurry preparation
    and sulfate bioassay
  summary: Surficial material was taken from the upper 6–8 cm in the shallow littoral
    zone of Mono Lake in May 2005. Triplicate slurries used artificial lake water
    adjusted with sodium chloride. Equal sulfate and lactate conditions in the selected
    arms permit a within-study contrast. The tracer assay quantified radiolabeled
    sulfide after seven days.
  accessed_at: '2026-12-15T10:53:03.704666Z'
  support: supports
  snapshot_sha256: 9795f6b02d30e6e6630dfff9918afe3d205bb92ddd178228ec76e94a39eebe1a
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.00771-07
  locator: p. 5134, sulfate-reduction Results and original Figure 4D
  summary: The open symbols designate Mono Lake. The authors report 0.66 micromoles
    per milliliter per day at 25 g/L total salinity and 0.26 at 90 g/L. The comparison
    is between matched lactate-amended sediment slurries.
  accessed_at: '2026-12-15T10:53:03.704666Z'
  support: supports
  snapshot_sha256: 9795f6b02d30e6e6630dfff9918afe3d205bb92ddd178228ec76e94a39eebe1a
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/curate/record_annotation_corrections.py
  locator: Guard in apply_record_annotation_corrections (lines 95–98), current ENVO
    and PREGO source assertions
  summary: The candidate ENVO correction was rejected by the native guard. The same
    wording already appears from PREGO at RELATED. The concept stores one source for
    each spelling and scope. The validated graph-only projection preserves both current
    annotations and all 3,217 other concepts.
  accessed_at: '2026-12-15T10:53:03.704666Z'
  support: supports
  snapshot_sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
- evidence_id: E7
  kind: record_content
  reference: curation/causal_graphs/hypersaline_soda_lake.yaml
  locator: Neighboring hypersaline soda lake overlay
  summary: The neighboring owner describes a different lake class, study sites and
    microbial claims. The Mono Lake sulfate assay reports a sediment-material response.
  accessed_at: '2026-12-15T10:53:03.704666Z'
  support: supports
  snapshot_sha256: 177f484124fc56f904e6ec3b9d0a016c8b35ad79e0a8d493abe910b3980347bc
findings:
- finding_id: F2
  issue_key: envo-00002209-ontology-synonym-scope
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: The ENVO alias soda lake sediment has the wrong scope
  description: ENVO marks soda lake sediment as related. The identically spelled PREGO
    related annotation already occupies the destination key. The native correction
    guard rejects the proposed change because both sources are present.
  target_ids:
  - ENVO:00002209
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Typed ontology ingestion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Governed ontology source snapshot
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Preserve source synonym scope
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261012T115107Z-saline_lake_sediment-followup
    finding_id: F2
  disposition_reason: The source scope is confirmed. The current synonym representation
    cannot retain ENVO and PREGO independently at the same corrected spelling and
    scope. The failed standalone table candidate was excluded.
- finding_id: F3
  issue_key: envo-00002209-sediment-salinity-sulfate-reduction
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The measured Mono Lake slurry response is missing
  description: A controlled salinity contrast supplies an experimental example for
    this sediment owner. The existing corpus record has no graph for this result.
  target_ids:
  - ENVO:00002209
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_lake_sediment.yaml
    role: Causal graph for this native material
actions:
- action_id: A1
  description: Retain the open source-scope finding until the native synonym representation
    can preserve multiple sources sharing a spelling and scope.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00002209
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Typed ontology ingestion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Governed ontology source snapshot
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Preserve source synonym scope
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve both ENVO and PREGO attribution when both assert a related synonym for
    the same spelling. Validate native regeneration before closing the source-scope
    finding.
- action_id: A2
  description: Add the source-linked environmental sulfate-reduction graph.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00002209
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_lake_sediment.yaml
    role: Causal graph for this native material
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the source site, salinity values, rate units, replicate unit and assay
    duration against the original paper. Record the actual graph event and input history.
    Force the canary and validate the resulting record.
  - Assess the integrated changes and full generated products before closing this
    finding.
assessments:
- assessment_id: AS1
  area: identity
  topic: Sample and ontology identity
  outcome: supported
  target_ids:
  - ENVO:00002209
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Littoral bottom sediment is a direct example of saline lake sediment. October
    F1 remains resolved and the only current genus is lake sediment.
- assessment_id: AS2
  area: graph
  topic: Experimental direction
  outcome: supported
  target_ids:
  - ENVO:00002209
  evidence_ids:
  - E4
  - E5
  - E7
  summary: The graph traces material provenance and reports the lower potential sulfate
    reduction rate at the higher salinity. The two published values use the same tracer,
    lactate and sulfate conditions.
- assessment_id: AS3
  area: scope
  topic: Typed synonym
  outcome: concern
  target_ids:
  - ENVO:00002209
  evidence_ids:
  - E2
  - E3
  - E6
  summary: The original ENVO scope is related. The current record calls the ENVO alias
    exact and its PREGO counterpart related. The native guard rejected a record-only
    correction, so the two source entries remain unchanged.
limitations:
- Replicates were laboratory slurries from the sampled sediment. The primary paper
  does not give a pairwise significance test for the two selected values or establish
  an in situ rate, a responsible taxon or a specific molecular mediator.
- The source PDF bears an all-rights-reserved notice and was retained locally. The
  study’s separate electron-donor, other redox-process, second-lake and community-composition
  results fall outside this assessment.
- The open findings describe the reviewed Git revision. Integrated acceptance and
  subsequent dispositions are separate.
- The validated application is graph-only. The attempted source-specific synonym correction
  failed the native guard because the target spelling and scope already carry independent
  PREGO provenance.
```
