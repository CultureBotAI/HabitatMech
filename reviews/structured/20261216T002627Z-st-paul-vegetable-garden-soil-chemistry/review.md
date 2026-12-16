# Organic matter and extractable phosphorus in Saint Paul vegetable garden soil

- Review: 20261216T002627Z-st-paul-vegetable-garden-soil-chemistry
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:23:32.200958Z
- Finished UTC: 2026-12-16T00:26:27.192892Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the Saint Paul vegetable garden, high municipal compost inputs were associated with higher topsoil organic matter and Bray P-1 than the no-input comparison by the seventh growing season. The measurements characterize treatment-level composite samples.

## Scope And Provenance

Two soil-chemistry responses in the Saint Paul high municipal compost and no-input garden beds.

Selection: Replicated outdoor vegetable beds, verified control and topsoil assays, one original seven-year study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005779 | data/habitats/terrestrial/vegetable_garden_soil.yaml | generated | vegetable garden soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Original record | passed | True | ENVO:00005779 | Current record passed native validation. |
| Proposed overlay | passed | True | ENVO:00005779 | Both the proposed study and the original graph passed native overlay validation. |
| Projected record | passed | True | ENVO:00005779 | Strict validation found zero errors in the projected record. |
| Full native projection | passed | True | ENVO:00005779 | Only the selected owner changes across 3,218 records, with identical assigned paths and prior graph. |

## Scientific And Domain Assessments

### Soil of actual outdoor vegetable beds

identity: supported. Targets: ENVO:00005779.

This study directly sampled the upper 10 cm of soil in garden beds growing peppers, carrots, beans and cabbage or collards. The PREGO assertion and its associated taxon are independent of these beds.

### Direct dry-soil measurements and sample pooling

evidence: supported. Targets: ENVO:00005779.

The high municipal compost and untreated arms started with the same homogenized garden soil. The primary chemistry is loss-on-ignition organic matter and extractable Bray P-1. Year-seven observations came from monthly composites of the treatment’s A subplots.

### An independent field experiment

completeness: supported. Targets: ENVO:00005779.

The Saint Paul trial is independent of the Austrian study retained on this record and the Cambisol sibling. The earlier Saint Paul publication describes the same garden beds and their allocation. The cumulative Cambisol record separately added a Czech fertilization study. Its original Noller representation agrees with the reviewed base.

## Findings

### F1: The soil record lacks the independent Saint Paul amendment comparison

minor / open / confirmed; issue key: envo-00005779-st-paul-compost-soil-chemistry.

The existing vegetable-bed graph measures operationally extractable lead in previously washed Austrian soil. Saint Paul provides an independent seven-season field study of soil organic matter and Bray P-1 under municipal compost and no-input management.

## Recommended Actions And Acceptance Checks

### ACT1

Append the three field-evidence edges and retain the original graph with its prior event history.

- Verify the source identity, whole-bed assignment, year-seven composites, organic matter and Bray P-1 quantities and absence of a claimed pairwise test.
- Inspect a forced single-owner canary, strict validation, native history and the byte-preserved Noller graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/vegetable_garden_soil.yaml; ENVO identity, PREGO attestation and Noller raised-bed graph | supports | The native concept is soil of a garden used for growing vegetables. One PREGO taxon assertion remains separate from the evidence for the Austrian soil washing and amendment experiment. |
| E2 | reviews/structured/20261212T112128Z-vegetable-cambisol-current-applied-followup/review.yaml; Source-bound readback of the vegetable-garden soil and Cambisol records | supports | The paired prior assessment recognized that the Austrian garden and Cambisol graphs reused one dataset. It recorded no separate finding family for this owner. |
| E3 | https://doi.org/10.1002/uar2.20055; Small et al. (2024), Sections 2.1, 2.2, 2.4 and Figure 1 | supports | At the Saint Paul campus garden, researchers randomly assigned 32 four-square-metre raised beds to six treatments. The high municipal compost treatment annually targeted estimated crop N demand; the comparison received no compost or fertilizer. The common soil was previously used, homogenized and redistributed. |
| E4 | https://doi.org/10.1002/uar2.20055; Sections 2.4, 3.2–3.3 and original Figures 3–4 on printed p. 8 | supports | The common soil began at 9.4% organic matter and 75 ppm Bray P-1. By year seven high municipal compost beds reached about 15% soil organic matter against about 7% for the no-input beds. The authors report a 120 ppm year-seven mean Bray P-1 with high municipal compost and about 50 ppm by the end of the study for the no-input beds. Later points are treatment-level composite samples. |
| E5 | https://doi.org/10.1371/journal.pone.0230996; Shrestha et al. (2020), experimental design for the same Saint Paul trial | supports | The original allocation assigned five beds to high municipal compost and six beds to no fertilizer. Each bed contained four vegetable subplots. This publication covers the initial part of the same trial. |
| E6 | https://doi.org/10.6073/pasta/31fe007247fb2fcd750ba4b98e5958eb; Small and Shrestha, version 3 dataset, 2017–2023, EML description of soil_data_2017to2023.csv | supports | The authors archived soil organic matter and Bray-1 extractable phosphorus as distinct topsoil measurements. The publicly mirrored metadata identifies the garden, trial, soil file and methods. The paper supplies the year-seven observations used here. |

## Limits And Additional Notes

- One garden supplied all beds. The plotted LOESS curves have confidence bands; the paper gives no separate pairwise year-seven test for the selected soil outcomes.
- The metadata description summarizes soil sampling at roughly two-week intervals; the journal explicitly describes monthly compositing in year seven. The archived metadata and data-file identity were verified. Public delivery of the soil CSV returned HTTP 403, so the concentrations are attributed to the original paper and figures.
- Neither organic matter loss on ignition nor Bray P-1 identifies a soil carbon stock, whole phosphorus store, or an export rate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T002627Z-st-paul-vegetable-garden-soil-chemistry
kind: record
repository: CultureBotAI/HabitatMech
title: Organic matter and extractable phosphorus in Saint Paul vegetable garden soil
started_at: '2026-12-16T00:23:32.200958Z'
finished_at: '2026-12-16T00:26:27.192892Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the original journal PDF, Figures 3 and
    4, its same-trial design publication and the authors’ dataset metadata. A second
    reader checked the treatment contrasts and composite sampling.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the Saint Paul vegetable garden, high municipal compost inputs were associated
  with higher topsoil organic matter and Bray P-1 than the no-input comparison by
  the seventh growing season. The measurements characterize treatment-level composite
  samples.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/cambisol.yaml
    sha256: 40bc1f4dcbe6f8b022ba4e8195d80a3dfa1ed223152b9291bdd0621afb9be87b
    role: context
  - path: curation/causal_graphs/vegetable_garden_soil.yaml
    sha256: 5b860375d2328da119cc0c3713aa3058df3f6bab18e7195e81789e9e5e282b7b
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/cambisol.yaml
    sha256: 28963fc115b6ec0b8b82284fe450f2055e2fee109d029247238b0f324503324d
    role: context
  - path: data/habitats/terrestrial/vegetable_garden_soil.yaml
    sha256: 718d3b0cc63c4155848745ad8095d4da5cfd5bfdff7ea1b39b3b8077eed56b0b
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261210T190520Z-vegetable-cambisol-combined-amendment-audit/review.yaml
    sha256: 9e4ea971cada82a359ddb5932f9cb65baa732de594d61ebf69678a63436d11f0
    role: context
  - path: reviews/structured/20261210T191621Z-vegetable-cambisol-applied-soil-graphs/review.yaml
    sha256: a5a847046a408f33acb0665acdbf79589c22d1be6ec8770ace8852417cd8c229
    role: context
  - path: reviews/structured/20261212T112128Z-vegetable-cambisol-current-applied-followup/review.yaml
    sha256: d5d4381d6f9f2e7af1e6c26a242fc94fe2d439f0e74603b99bee65857103893c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005779
  label: vegetable garden soil
  path: data/habitats/terrestrial/vegetable_garden_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vegetable_garden_soil.yaml
    role: Vegetable garden soil causal graph overlay
scope:
  description: Two soil-chemistry responses in the Saint Paul high municipal compost
    and no-input garden beds.
  selection: Replicated outdoor vegetable beds, verified control and topsoil assays,
    one original seven-year study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005779
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vegetable_garden_soil.yaml
  locator: ENVO identity, PREGO attestation and Noller raised-bed graph
  accessed_at: '2026-12-16T00:26:27.192892Z'
  support: supports
  summary: The native concept is soil of a garden used for growing vegetables. One
    PREGO taxon assertion remains separate from the evidence for the Austrian soil
    washing and amendment experiment.
  snapshot_sha256: 718d3b0cc63c4155848745ad8095d4da5cfd5bfdff7ea1b39b3b8077eed56b0b
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T112128Z-vegetable-cambisol-current-applied-followup/review.yaml
  locator: Source-bound readback of the vegetable-garden soil and Cambisol records
  accessed_at: '2026-12-16T00:26:27.192892Z'
  support: supports
  summary: The paired prior assessment recognized that the Austrian garden and Cambisol
    graphs reused one dataset. It recorded no separate finding family for this owner.
  snapshot_sha256: d5d4381d6f9f2e7af1e6c26a242fc94fe2d439f0e74603b99bee65857103893c
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/uar2.20055
  locator: Small et al. (2024), Sections 2.1, 2.2, 2.4 and Figure 1
  accessed_at: '2026-12-16T00:26:27.192892Z'
  support: supports
  summary: At the Saint Paul campus garden, researchers randomly assigned 32 four-square-metre
    raised beds to six treatments. The high municipal compost treatment annually targeted
    estimated crop N demand; the comparison received no compost or fertilizer. The
    common soil was previously used, homogenized and redistributed.
  snapshot_sha256: 59a4145e7370ef0a6d26231473ef532dc42a3e20d0a867ab56f4582376ace7dc
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/uar2.20055
  locator: Sections 2.4, 3.2–3.3 and original Figures 3–4 on printed p. 8
  accessed_at: '2026-12-16T00:26:27.192892Z'
  support: supports
  summary: The common soil began at 9.4% organic matter and 75 ppm Bray P-1. By year
    seven high municipal compost beds reached about 15% soil organic matter against
    about 7% for the no-input beds. The authors report a 120 ppm year-seven mean Bray
    P-1 with high municipal compost and about 50 ppm by the end of the study for the
    no-input beds. Later points are treatment-level composite samples.
  snapshot_sha256: 59a4145e7370ef0a6d26231473ef532dc42a3e20d0a867ab56f4582376ace7dc
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0230996
  locator: Shrestha et al. (2020), experimental design for the same Saint Paul trial
  accessed_at: '2026-12-16T00:26:27.192892Z'
  support: supports
  summary: The original allocation assigned five beds to high municipal compost and
    six beds to no fertilizer. Each bed contained four vegetable subplots. This publication
    covers the initial part of the same trial.
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.6073/pasta/31fe007247fb2fcd750ba4b98e5958eb
  locator: Small and Shrestha, version 3 dataset, 2017–2023, EML description of soil_data_2017to2023.csv
  accessed_at: '2026-12-16T00:26:27.192892Z'
  support: supports
  summary: The authors archived soil organic matter and Bray-1 extractable phosphorus
    as distinct topsoil measurements. The publicly mirrored metadata identifies the
    garden, trial, soil file and methods. The paper supplies the year-seven observations
    used here.
  snapshot_sha256: 119d66490fd5b52f586bb6236e4b8aa6ad397ff4a083e8364ec871885af80a53
checks:
- check_id: C1
  name: Original record
  command: just validate data/habitats/terrestrial/vegetable_garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: Current record passed native validation.
- check_id: C2
  name: Proposed overlay
  command: just validate-causal .temp/saintpaulgarden/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: Both the proposed study and the original graph passed native overlay validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/saintpaulgarden/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: Strict validation found zero errors in the projected record.
- check_id: C4
  name: Full native projection
  command: python .temp/saintpaulgarden/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: Only the selected owner changes across 3,218 records, with identical assigned
    paths and prior graph.
assessments:
- assessment_id: A1
  area: identity
  topic: Soil of actual outdoor vegetable beds
  outcome: supported
  target_ids:
  - ENVO:00005779
  evidence_ids:
  - E1
  - E3
  summary: This study directly sampled the upper 10 cm of soil in garden beds growing
    peppers, carrots, beans and cabbage or collards. The PREGO assertion and its associated
    taxon are independent of these beds.
- assessment_id: A2
  area: evidence
  topic: Direct dry-soil measurements and sample pooling
  outcome: supported
  target_ids:
  - ENVO:00005779
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: The high municipal compost and untreated arms started with the same homogenized
    garden soil. The primary chemistry is loss-on-ignition organic matter and extractable
    Bray P-1. Year-seven observations came from monthly composites of the treatment’s
    A subplots.
- assessment_id: A3
  area: completeness
  topic: An independent field experiment
  outcome: supported
  target_ids:
  - ENVO:00005779
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: The Saint Paul trial is independent of the Austrian study retained on this
    record and the Cambisol sibling. The earlier Saint Paul publication describes
    the same garden beds and their allocation. The cumulative Cambisol record separately
    added a Czech fertilization study. Its original Noller representation agrees with
    the reviewed base.
findings:
- finding_id: F1
  issue_key: envo-00005779-st-paul-compost-soil-chemistry
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The soil record lacks the independent Saint Paul amendment comparison
  description: The existing vegetable-bed graph measures operationally extractable
    lead in previously washed Austrian soil. Saint Paul provides an independent seven-season
    field study of soil organic matter and Bray P-1 under municipal compost and no-input
    management.
  target_ids:
  - ENVO:00005779
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vegetable_garden_soil.yaml
    role: Vegetable garden soil causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: ACT1
  description: Append the three field-evidence edges and retain the original graph
    with its prior event history.
  target_ids:
  - ENVO:00005779
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vegetable_garden_soil.yaml
    role: Vegetable garden soil causal graph overlay
  acceptance_checks:
  - Verify the source identity, whole-bed assignment, year-seven composites, organic
    matter and Bray P-1 quantities and absence of a claimed pairwise test.
  - Inspect a forced single-owner canary, strict validation, native history and the
    byte-preserved Noller graph.
limitations:
- One garden supplied all beds. The plotted LOESS curves have confidence bands; the
  paper gives no separate pairwise year-seven test for the selected soil outcomes.
- The metadata description summarizes soil sampling at roughly two-week intervals;
  the journal explicitly describes monthly compositing in year seven. The archived
  metadata and data-file identity were verified. Public delivery of the soil CSV returned
  HTTP 403, so the concentrations are attributed to the original paper and figures.
- Neither organic matter loss on ignition nor Bray P-1 identifies a soil carbon stock,
  whole phosphorus store, or an export rate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T190520Z-vegetable-cambisol-combined-amendment-audit
  relationship: Original scientific review for the Austrian amendment comparison.
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T191621Z-vegetable-cambisol-applied-soil-graphs
  relationship: Initial application readback of both Austrian graph representations.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T112128Z-vegetable-cambisol-current-applied-followup
  relationship: Current source follow-up for the paired Austrian applications.
```
