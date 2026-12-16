# Distinguish field, database and isolated-culture evidence in two salt mine records

- Review: 20261216T055319Z-qiaohou-salt-mine-evidence-settings
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T05:46:27.137622Z
- Finished UTC: 2026-12-16T05:53:19.333071Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Three curated provenance entries warrant DATABASE. The original mine sampling account warrants FIELD_STUDY for its compartment observation. Four isolate-study entries warrant IN_VITRO for the cultured material. All eight claims retain their existing evidence strength.

## Scope And Provenance

Eight evidence-source fields in the two existing Qiaohou isolate graphs and one obsolete explanatory sentence in each graph.

Selection: Two salt-mine owners that already cite the same Thanakarn study.
Coverage: partial; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base cd4fd6bfdf87e36851ed90f980cb449100b379a8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a73e965336 | data/habitats/terrestrial/soil__1b8be4ed.yaml | generated | salt mine soil |
| habitatmech:GOLD.5ac267ae18 | data/habitats/terrestrial/salt_mine.yaml | generated | subsurface salt mine |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.a73e965336 | Current strict record passed. |
| Prospective causal overlay | passed | True | habitatmech:GOLD.a73e965336 | Prospective causal overlay passed. |
| Strict projected record | passed | True | habitatmech:GOLD.a73e965336 | Strict projected record passed. |
| Current strict record | passed | True | habitatmech:GOLD.5ac267ae18 | Current strict record passed. |
| Prospective causal overlay | passed | True | habitatmech:GOLD.5ac267ae18 | Prospective causal overlay passed. |
| Strict projected record | passed | True | habitatmech:GOLD.5ac267ae18 | Strict projected record passed. |

## Scientific And Domain Assessments

### Curated specimen provenance

provenance: supported. Targets: habitatmech:GOLD.a73e965336, habitatmech:GOLD.5ac267ae18.

BacDive reports the collection provenance in both graphs. DATABASE identifies this evidence source.

### The sampled tunnel-wall soil compartment

scope: supported. Targets: habitatmech:GOLD.5ac267ae18.

Xiao et al. directly sampled tunnel walls in the two mines. FIELD_STUDY describes this portion of the article. The collection study supplies no exact isolate-specimen match.

### Culture-level optical-density experiment

graph: supported. Targets: habitatmech:GOLD.a73e965336, habitatmech:GOLD.5ac267ae18.

The comparison underlying both graph endpoints uses an isolated culture. The four original study entries warrant IN_VITRO. The existing assay and field boundaries remain supported.

## Findings

### F1: Specify Qiaohou evidence sources on salt mine soil

minor / open / confirmed; issue key: qiaohou-salt-mine-soil-evidence-source-classification.

The 3 inherited evidence entries can be classified by the source supplying each assertion. One explanatory sentence in this graph still names the generic OTHER category.

### F2: Specify Qiaohou evidence sources on subsurface salt mine

minor / open / confirmed; issue key: qiaohou-subsurface-salt-mine-evidence-source-classification.

The 5 inherited evidence entries can be classified by the source supplying each assertion. One explanatory sentence in this graph still names the generic OTHER category.

## Recommended Actions And Acceptance Checks

### R1

Apply the evidence-source refinements and remove the obsolete OTHER explanation from this graph.

- Verify source categories against the database entry, primary sampling or culture study and native category definitions.
- Preserve all claims, identifiers, support ratings, other graphs and prior events. Validate a forced canary and append one scoped history record.

### R2

Apply the evidence-source refinements and remove the obsolete OTHER explanation from this graph.

- Verify source categories against the database entry, primary sampling or culture study and native category definitions.
- Preserve all claims, identifiers, support ratings, other graphs and prior events. Validate a forced canary and append one scoped history record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/soil__1b8be4ed.yaml; First graph, two isolate-related edges | supports | Three source entries use OTHER. The separate Khewra field study is outside the change. |
| E2 | curation/causal_graphs/salt_mine.yaml; Compartment and isolate graph, five evidence entries | supports | The salt-mine graph uses OTHER for four evidence items and LABORATORY for the remaining culture assay. |
| E3 | https://bacdive.dsmz.de/strain/130352; BacDive 130352, isolation source and exact collection accession | supports | BacDive 130352, original collection and isolation-source fields, DSMZ curator reference 21898. This curated record links the isolate identifier to soil from a mine tunnel wall at Qiaohou. |
| E4 | https://doi.org/10.1002/jobm.201200200; Original p. 943, Site description and sampling | supports | Xiao et al., p. 943, site description and sampling: direct collection of tunnel-wall soils in the two underground mines. The field study establishes the material inside a mine and does not identify the sampled soil as the source specimen of DSM 26770. |
| E5 | https://doi.org/10.3389/fbioe.2026.1923905; Primary Methods §§2.1–2.3 and 2.6, Supplementary Tables S5 and S7 | supports | Thanakarn et al., Methods §§2.1–2.3, 2.6 and strain-specific Supplementary Tables S5 and S7: the measured optical-density comparison concerns isolated cultures in the laboratory. It supplies assay context and a culture-level response without measuring in-place mine or soil growth. |
| E6 | docs/EVIDENCE_ASSESSMENT.md; Study setting categories and their relative specificity | supports | The schema distinguishes an assertion from a curated database, observation in a field system, and a culture experiment outside an intact organism. |

## Limits And Additional Notes

- The field paper supports the source material in the Qiaohou mine but does not link the field sample to the assayed specimen.
- The observed optical-density response belongs to the culture comparison. It provides no measurement of growth in mine soil.
- The separate Khewra field study, earlier owner-specific findings and their dispositions are retained.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T055319Z-qiaohou-salt-mine-evidence-settings
kind: batch
repository: CultureBotAI/HabitatMech
title: Distinguish field, database and isolated-culture evidence in two salt mine
  records
started_at: '2026-12-16T05:46:27.137622Z'
finished_at: '2026-12-16T05:53:19.333071Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the scoped primary study and supplement,
    BacDive provenance and the direct field sampling account; the original biological
    claims were kept intact.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: cd4fd6bfdf87e36851ed90f980cb449100b379a8
  state: git_commit
  inputs:
  - path: curation/causal_graphs/salt_mine.yaml
    sha256: 4595e8727dc1d4e72dfcbf55c0186b94bacf026c994ff1d5ae58b8a690c098db
    role: context
  - path: curation/causal_graphs/soil__1b8be4ed.yaml
    sha256: 3fdadd11485f804a42dbd7a19899f55cbc325c58851dd251dd1a160e90fd5b69
    role: context
  - path: data/habitats/terrestrial/salt_mine.yaml
    sha256: 22c18da86b57e5bd7ce25679408eb29934161c8532ddd46bb8a5d1c36bb62dbd
    role: target
  - path: data/habitats/terrestrial/soil__1b8be4ed.yaml
    sha256: cbfa7741b480de824ba1b355d07fb8a8d9f9eab676f5b801d7f9d31aa3a6039e
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261211T125641Z-saltmine-soil-evidence-rebased/review.yaml
    sha256: f738ef88724886648c2d7823630048aef30ccde2c7b6c09308e995a526963e8c
    role: context
  - path: reviews/structured/20261212T040249Z-saltmine-soil-isolate-medium-response/review.yaml
    sha256: 1dca58e7b30648397b7e94e34d95391ae29f67445e929a435123c74145a41f23
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: reviews/structured/20261212T221647Z-assay-node-types-nine-scoped-proposals/review.yaml
    sha256: 3aa3c5514474a46a6ca78329f8061007eb476d7c9f11b391f143abb74395ed65
    role: context
  - path: reviews/structured/20261213T151317Z-subsurface-salt-mine-isolate-and-identity-proposal/review.yaml
    sha256: 869353c641a2d155982aafbe3a903083c9d576bdbc98a1c76797886fe783f71b
    role: context
  - path: reviews/structured/20261214T011145Z-fifty-three-owners-corrected-applied-followup/review.yaml
    sha256: 932276131faf005b73ca66d7e93f4be222944a39d5eae29c3df073b1f1f0e1bc
    role: context
  - path: reviews/structured/20261214T102127Z-sixty-eight-habitats-applied-followup/review.yaml
    sha256: 0fe2762db44b2455d69ec7bd158b46b8b86b7e3889c39fe4692d36da3fd6d2c2
    role: context
  - path: reviews/structured/20261215T220904Z-khewra-underground-soil-moisture/review.yaml
    sha256: de11e58931aa96ec826e53c92cf8f6308011cdc7e0b6a703f7c3cbb0859247e1
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.a73e965336
  path: data/habitats/terrestrial/soil__1b8be4ed.yaml
  kind: generated
  label: salt mine soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Evidence-source categories in the existing Qiaohou isolate graph
- target_id: habitatmech:GOLD.5ac267ae18
  path: data/habitats/terrestrial/salt_mine.yaml
  kind: generated
  label: subsurface salt mine
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_mine.yaml
    role: Evidence-source categories in the existing Qiaohou isolate graph
scope:
  description: Eight evidence-source fields in the two existing Qiaohou isolate graphs
    and one obsolete explanatory sentence in each graph.
  selection: Two salt-mine owners that already cite the same Thanakarn study.
  coverage: partial
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.5ac267ae18
summary: Three curated provenance entries warrant DATABASE. The original mine sampling
  account warrants FIELD_STUDY for its compartment observation. Four isolate-study
  entries warrant IN_VITRO for the cultured material. All eight claims retain their
  existing evidence strength.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/soil__1b8be4ed.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: Current strict record passed.
- check_id: C2
  name: Prospective causal overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/qiaohou-evidence-settings/candidates/soil__1b8be4ed.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: Prospective causal overlay passed.
- check_id: C3
  name: Strict projected record
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/qiaohou-evidence-settings/projected/soil__1b8be4ed.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: Strict projected record passed.
- check_id: C4
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/salt_mine.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5ac267ae18
  summary: Current strict record passed.
- check_id: C5
  name: Prospective causal overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/qiaohou-evidence-settings/candidates/salt_mine.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5ac267ae18
  summary: Prospective causal overlay passed.
- check_id: C6
  name: Strict projected record
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/qiaohou-evidence-settings/projected/salt_mine.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5ac267ae18
  summary: Strict projected record passed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/soil__1b8be4ed.yaml
  locator: First graph, two isolate-related edges
  summary: Three source entries use OTHER. The separate Khewra field study is outside
    the change.
  support: supports
  accessed_at: '2026-12-16T05:53:19.333071Z'
  snapshot_sha256: 3fdadd11485f804a42dbd7a19899f55cbc325c58851dd251dd1a160e90fd5b69
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/salt_mine.yaml
  locator: Compartment and isolate graph, five evidence entries
  summary: The salt-mine graph uses OTHER for four evidence items and LABORATORY for
    the remaining culture assay.
  support: supports
  accessed_at: '2026-12-16T05:53:19.333071Z'
  snapshot_sha256: 4595e8727dc1d4e72dfcbf55c0186b94bacf026c994ff1d5ae58b8a690c098db
- evidence_id: E3
  kind: database
  reference: https://bacdive.dsmz.de/strain/130352
  locator: BacDive 130352, isolation source and exact collection accession
  summary: BacDive 130352, original collection and isolation-source fields, DSMZ curator
    reference 21898. This curated record links the isolate identifier to soil from
    a mine tunnel wall at Qiaohou.
  support: supports
  accessed_at: '2026-12-16T05:53:19.333071Z'
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/jobm.201200200
  locator: Original p. 943, Site description and sampling
  summary: 'Xiao et al., p. 943, site description and sampling: direct collection
    of tunnel-wall soils in the two underground mines. The field study establishes
    the material inside a mine and does not identify the sampled soil as the source
    specimen of DSM 26770.'
  support: supports
  accessed_at: '2026-12-16T05:53:19.333071Z'
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2026.1923905
  locator: Primary Methods §§2.1–2.3 and 2.6, Supplementary Tables S5 and S7
  summary: 'Thanakarn et al., Methods §§2.1–2.3, 2.6 and strain-specific Supplementary
    Tables S5 and S7: the measured optical-density comparison concerns isolated cultures
    in the laboratory. It supplies assay context and a culture-level response without
    measuring in-place mine or soil growth.'
  support: supports
  accessed_at: '2026-12-16T05:53:19.333071Z'
- evidence_id: E6
  kind: record_content
  reference: docs/EVIDENCE_ASSESSMENT.md
  locator: Study setting categories and their relative specificity
  summary: The schema distinguishes an assertion from a curated database, observation
    in a field system, and a culture experiment outside an intact organism.
  support: supports
  accessed_at: '2026-12-16T05:53:19.333071Z'
  snapshot_sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
assessments:
- assessment_id: A1
  area: provenance
  topic: Curated specimen provenance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.5ac267ae18
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: BacDive reports the collection provenance in both graphs. DATABASE identifies
    this evidence source.
- assessment_id: A2
  area: scope
  topic: The sampled tunnel-wall soil compartment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5ac267ae18
  evidence_ids:
  - E2
  - E4
  - E6
  summary: Xiao et al. directly sampled tunnel walls in the two mines. FIELD_STUDY
    describes this portion of the article. The collection study supplies no exact
    isolate-specimen match.
- assessment_id: A3
  area: graph
  topic: Culture-level optical-density experiment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.5ac267ae18
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: The comparison underlying both graph endpoints uses an isolated culture.
    The four original study entries warrant IN_VITRO. The existing assay and field
    boundaries remain supported.
findings:
- finding_id: F1
  issue_key: qiaohou-salt-mine-soil-evidence-source-classification
  category: evidence
  severity: minor
  certainty: confirmed
  status: open
  title: Specify Qiaohou evidence sources on salt mine soil
  description: The 3 inherited evidence entries can be classified by the source supplying
    each assertion. One explanatory sentence in this graph still names the generic
    OTHER category.
  target_ids:
  - habitatmech:GOLD.a73e965336
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Evidence-source categories in the existing Qiaohou isolate graph
  evidence_ids:
  - E1
  - E3
  - E5
  - E6
  field_paths:
  - causal_graphs[0].edges
- finding_id: F2
  issue_key: qiaohou-subsurface-salt-mine-evidence-source-classification
  category: evidence
  severity: minor
  certainty: confirmed
  status: open
  title: Specify Qiaohou evidence sources on subsurface salt mine
  description: The 5 inherited evidence entries can be classified by the source supplying
    each assertion. One explanatory sentence in this graph still names the generic
    OTHER category.
  target_ids:
  - habitatmech:GOLD.5ac267ae18
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_mine.yaml
    role: Evidence-source categories in the existing Qiaohou isolate graph
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  - E6
  field_paths:
  - causal_graphs[0].edges
actions:
- action_id: R1
  description: Apply the evidence-source refinements and remove the obsolete OTHER
    explanation from this graph.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.a73e965336
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Evidence-source categories in the existing Qiaohou isolate graph
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify source categories against the database entry, primary sampling or culture
    study and native category definitions.
  - Preserve all claims, identifiers, support ratings, other graphs and prior events.
    Validate a forced canary and append one scoped history record.
- action_id: R2
  description: Apply the evidence-source refinements and remove the obsolete OTHER
    explanation from this graph.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.5ac267ae18
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_mine.yaml
    role: Evidence-source categories in the existing Qiaohou isolate graph
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify source categories against the database entry, primary sampling or culture
    study and native category definitions.
  - Preserve all claims, identifiers, support ratings, other graphs and prior events.
    Validate a forced canary and append one scoped history record.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: Existing owner finding is outside the evidence-source classification
    change.
- repository: CultureBotAI/HabitatMech
  review_id: 20261214T011145Z-fifty-three-owners-corrected-applied-followup
  relationship: Existing owner finding is outside the evidence-source classification
    change.
- repository: CultureBotAI/HabitatMech
  review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
  relationship: Existing owner finding is outside the evidence-source classification
    change.
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T220904Z-khewra-underground-soil-moisture
  relationship: Existing owner finding is outside the evidence-source classification
    change.
limitations:
- The field paper supports the source material in the Qiaohou mine but does not link
  the field sample to the assayed specimen.
- The observed optical-density response belongs to the culture comparison. It provides
  no measurement of growth in mine soil.
- The separate Khewra field study, earlier owner-specific findings and their dispositions
  are retained.
```
