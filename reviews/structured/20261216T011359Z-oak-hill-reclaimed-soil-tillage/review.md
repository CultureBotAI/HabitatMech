# Add the Oak Hill field tillage comparison on reclaimed mine soil

- Review: 20261216T011359Z-oak-hill-reclaimed-soil-tillage
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:11:34Z
- Finished UTC: 2026-12-16T01:13:59.542833Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

An original randomized field experiment measured bulk density and total porosity in samples from reconstructed soil under cross-ripping plus disking and no tillage.

## Scope And Provenance

Oak Hill provides an independent soil physics field example for the maintained reclaimed surface mine soil owner.

Selection: One reclaimed surface-mine soil record and one randomized field trial at Oak Hill Mine, Texas.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.18caa9152c | data/habitats/terrestrial/reclaimed.yaml | generated | reclaimed surface mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current closed schema | passed | True | habitatmech:GOLD.18caa9152c | The complete existing reclaimed soil record passed. |
| Strict baseline | passed | True | habitatmech:GOLD.18caa9152c | The complete original record passed strict validation. |
| Causal overlay | passed | True | habitatmech:GOLD.18caa9152c | The native loader validated the full two-graph candidate. |
| Strict proposed record | passed | True | habitatmech:GOLD.18caa9152c | The proposed field graph passed strict validation with the old experiment, original event and other owner content preserved. |

## Scientific And Domain Assessments

### Mine soil setting

identity: supported. Targets: habitatmech:GOLD.18caa9152c.

Oak Hill is a lignite surface mine where the reconstructed soil used salvaged pre-mining surface material over graded overburden. The study describes the actual treatment plots and revegetation.

### Field treatment and soil endpoints

graph: supported. Targets: habitatmech:GOLD.18caa9152c.

The randomized block comparison supports a lower bulk density and higher total porosity in plots given combined cross-ripping and disking. The measurements are treatment means across depths on one site.

### Existing source roles

evidence: supported. Targets: habitatmech:GOLD.18caa9152c.

The original Brazilian study, its stable graph and the closed citation finding can be retained independently of this Texas tillage experiment.

## Findings

### F1: Add the Oak Hill field tillage comparison on reclaimed mine soil

minor / open / confirmed; issue key: gold-18caa9152c-oak-hill-combined-tillage.

Oak Hill provides an independent soil physics field example for the maintained reclaimed surface mine soil owner.

## Recommended Actions And Acceptance Checks

### A1

Append the field treatment and its two measured soil endpoints while preserving the existing graph.

- Verify the July core depth midpoints, treatment replication, numerical contrasts, SE and native evidence design against the original.
- Check that the Brazilian graph and its field limits, the one GOLD organism occurrence, and the broader parent record are preserved by native generation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/reclaimed.yaml; Complete reclaimed surface mine soil record | supports | GOLD node 7741 supplies the reclaimed leaf of a surface mine soil path, with one organism occurrence. The existing Brazilian graph reports the response to poultry litter after reclamation. |
| E2 | https://www.stovallforestry.com/documents/angel_sssaj_2018.pdf; Angel et al. (2018), Study Area, Experimental Design and Figures 1–2 | supports | At the recently reclaimed Oak Hill lignite surface mine, salvaged pre-mining surface material was placed over graded overburden. Five randomized field blocks included plots receiving cross-ripping plus disking and plots with no tillage. |
| E3 | https://www.stovallforestry.com/documents/angel_sssaj_2018.pdf; Soil Sampling, Tables 2 and 3, Results on soil physical properties | supports | In July 2016 soil cores at 15, 45 and 75 cm gave treatment means across depths of 1.36 ± 0.03 and 1.55 ± 0.02 Mg/m³ bulk density for cross-ripping plus disking and no tillage (means ± SE). The treatment letters differ at α = 0.10. |
| E4 | https://www.stovallforestry.com/documents/angel_sssaj_2018.pdf; Table 3, porosity column, treatment rows and significance footnote | supports | Total porosity from the same depth-pooled samples averaged 49 ± 1.16% for cross-ripping plus disking and 43 ± 1.00% with no tillage. The reported standard errors describe these means. Table 3 separates their groups at α = 0.10. |
| E5 | reviews/structured/20261211T002457Z-reclaimed-soil-applied-lipid-graph/review.yaml; Prior applied Brazilian soil assessment and closed F1 | supports | The audit resolved the legacy definition-citation finding and retained the four-block Brazilian field study. Two related parent reviews separately cover the biochar study on the broader surface mine soil owner. |

## Limits And Additional Notes

- Both outcomes are treatment means across sampled depths at one field site. Cores and pits were subsamples within five plot-level replicates per treatment. No individual-depth difference or exact pairwise p-value is reported by these summaries.
- The comparison is of the combined tillage regime. Hydraulic conductivity did not differ significantly across treatments (overall p=0.5569); the graph makes no claim of increased infiltration. Root growth and porosity as a mediator were not tested in the selected comparison.
- Surface material replacement is described in the original as placement of salvaged or previously stored oxidized surface materials. The paper does not document an isolated pedogenic A horizon in the replacement layer.
- The Discussion states that sampling did not explicitly account for distance from ripper traces within plots. The treatment summaries do not specify where the physical change occurred within each plot.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T011359Z-oak-hill-reclaimed-soil-tillage
kind: record
repository: CultureBotAI/HabitatMech
title: Add the Oak Hill field tillage comparison on reclaimed mine soil
started_at: '2026-12-16T01:11:34Z'
finished_at: '2026-12-16T01:13:59.542833Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected original study and source-identity records,
    retained the earlier record context, and checked the proposed native projection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/reclaimed.yaml
    sha256: cff00c29500b444ecebe0d3463b32e4c86150b45c94e0fb1225a255620d52ae6
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/terrestrial/reclaimed.yaml
    sha256: 12d5ebc9d79445e6c0dbe3468af763c4623f4002bd9cf3ee3d4c42aa2849e5c2
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261211T000625Z-surface-mine-soil-biochar-audit/review.yaml
    sha256: 777e01d285927c07cd260353752d549ee4809b18c1d3eb4bff505fe5b39f065b
    role: context
  - path: reviews/structured/20261211T001339Z-surface-mine-soil-applied-biochar/review.yaml
    sha256: 17332ad3e113dd1193e80ada26ef11dc76a9a5e9ee1fbeddf26e789a45c6830e
    role: context
  - path: reviews/structured/20261211T001734Z-reclaimed-soil-poultry-lipid-audit/review.yaml
    sha256: 2ea787ba61cec116064be0cd6153d6d5391f59ebb0983774c6f2434d99d5656d
    role: context
  - path: reviews/structured/20261211T002457Z-reclaimed-soil-applied-lipid-graph/review.yaml
    sha256: 3d866c68de7dc8e05891d359f9125bad7b9edc42e5a0bddba08a0c0343ee7979
    role: context
targets:
- target_id: habitatmech:GOLD.18caa9152c
  path: data/habitats/terrestrial/reclaimed.yaml
  kind: generated
  label: reclaimed surface mine soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Native reclaimed surface mine soil causal overlay
scope:
  description: Oak Hill provides an independent soil physics field example for the
    maintained reclaimed surface mine soil owner.
  selection: One reclaimed surface-mine soil record and one randomized field trial
    at Oak Hill Mine, Texas.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.18caa9152c
summary: An original randomized field experiment measured bulk density and total porosity
  in samples from reconstructed soil under cross-ripping plus disking and no tillage.
checks:
- check_id: C1
  name: Current closed schema
  command: just validate data/habitats/terrestrial/reclaimed.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The complete existing reclaimed soil record passed.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/reclaimed.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The complete original record passed strict validation.
- check_id: C3
  name: Causal overlay
  command: just validate-causal .temp/oak-hill-reclaimed-mine-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The native loader validated the full two-graph candidate.
- check_id: C4
  name: Strict proposed record
  command: just validate-strict .temp/oak-hill-reclaimed-mine-soil/reclaimed.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The proposed field graph passed strict validation with the old experiment,
    original event and other owner content preserved.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/reclaimed.yaml
  locator: Complete reclaimed surface mine soil record
  summary: GOLD node 7741 supplies the reclaimed leaf of a surface mine soil path,
    with one organism occurrence. The existing Brazilian graph reports the response
    to poultry litter after reclamation.
  support: supports
  accessed_at: '2026-12-16T01:13:59.524150Z'
  snapshot_sha256: 12d5ebc9d79445e6c0dbe3468af763c4623f4002bd9cf3ee3d4c42aa2849e5c2
- evidence_id: E2
  kind: primary_source
  reference: https://www.stovallforestry.com/documents/angel_sssaj_2018.pdf
  locator: Angel et al. (2018), Study Area, Experimental Design and Figures 1–2
  summary: At the recently reclaimed Oak Hill lignite surface mine, salvaged pre-mining
    surface material was placed over graded overburden. Five randomized field blocks
    included plots receiving cross-ripping plus disking and plots with no tillage.
  support: supports
  accessed_at: '2026-12-16T01:13:59.524150Z'
  snapshot_sha256: 4e34ebc0774d60fe849aa394a0c2230edb1b7a88ab839a0a763cb52fc7dcfce9
- evidence_id: E3
  kind: primary_source
  reference: https://www.stovallforestry.com/documents/angel_sssaj_2018.pdf
  locator: Soil Sampling, Tables 2 and 3, Results on soil physical properties
  summary: In July 2016 soil cores at 15, 45 and 75 cm gave treatment means across
    depths of 1.36 ± 0.03 and 1.55 ± 0.02 Mg/m³ bulk density for cross-ripping plus
    disking and no tillage (means ± SE). The treatment letters differ at α = 0.10.
  support: supports
  accessed_at: '2026-12-16T01:13:59.524150Z'
  snapshot_sha256: 4e34ebc0774d60fe849aa394a0c2230edb1b7a88ab839a0a763cb52fc7dcfce9
- evidence_id: E4
  kind: primary_source
  reference: https://www.stovallforestry.com/documents/angel_sssaj_2018.pdf
  locator: Table 3, porosity column, treatment rows and significance footnote
  summary: Total porosity from the same depth-pooled samples averaged 49 ± 1.16% for
    cross-ripping plus disking and 43 ± 1.00% with no tillage. The reported standard
    errors describe these means. Table 3 separates their groups at α = 0.10.
  support: supports
  accessed_at: '2026-12-16T01:13:59.524150Z'
  snapshot_sha256: 4e34ebc0774d60fe849aa394a0c2230edb1b7a88ab839a0a763cb52fc7dcfce9
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261211T002457Z-reclaimed-soil-applied-lipid-graph/review.yaml
  locator: Prior applied Brazilian soil assessment and closed F1
  summary: The audit resolved the legacy definition-citation finding and retained
    the four-block Brazilian field study. Two related parent reviews separately cover
    the biochar study on the broader surface mine soil owner.
  support: supports
  accessed_at: '2026-12-16T01:13:59.524150Z'
  snapshot_sha256: 3d866c68de7dc8e05891d359f9125bad7b9edc42e5a0bddba08a0c0343ee7979
assessments:
- assessment_id: A1
  area: identity
  topic: Mine soil setting
  outcome: supported
  target_ids:
  - habitatmech:GOLD.18caa9152c
  evidence_ids:
  - E1
  - E2
  summary: Oak Hill is a lignite surface mine where the reconstructed soil used salvaged
    pre-mining surface material over graded overburden. The study describes the actual
    treatment plots and revegetation.
- assessment_id: A2
  area: graph
  topic: Field treatment and soil endpoints
  outcome: supported
  target_ids:
  - habitatmech:GOLD.18caa9152c
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The randomized block comparison supports a lower bulk density and higher
    total porosity in plots given combined cross-ripping and disking. The measurements
    are treatment means across depths on one site.
- assessment_id: A3
  area: evidence
  topic: Existing source roles
  outcome: supported
  target_ids:
  - habitatmech:GOLD.18caa9152c
  evidence_ids:
  - E1
  - E5
  summary: The original Brazilian study, its stable graph and the closed citation
    finding can be retained independently of this Texas tillage experiment.
findings:
- finding_id: F1
  issue_key: gold-18caa9152c-oak-hill-combined-tillage
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Add the Oak Hill field tillage comparison on reclaimed mine soil
  description: Oak Hill provides an independent soil physics field example for the
    maintained reclaimed surface mine soil owner.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.18caa9152c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Native reclaimed surface mine soil causal overlay
actions:
- action_id: A1
  description: Append the field treatment and its two measured soil endpoints while
    preserving the existing graph.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.18caa9152c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Native reclaimed surface mine soil causal overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the July core depth midpoints, treatment replication, numerical contrasts,
    SE and native evidence design against the original.
  - Check that the Brazilian graph and its field limits, the one GOLD organism occurrence,
    and the broader parent record are preserved by native generation.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T002457Z-reclaimed-soil-applied-lipid-graph
  relationship: The previous review closed the source-citation finding and checked
    the Brazilian poultry-litter field graph. The Oak Hill trial is an independent
    case.
limitations:
- Both outcomes are treatment means across sampled depths at one field site. Cores
  and pits were subsamples within five plot-level replicates per treatment. No individual-depth
  difference or exact pairwise p-value is reported by these summaries.
- The comparison is of the combined tillage regime. Hydraulic conductivity did not
  differ significantly across treatments (overall p=0.5569); the graph makes no claim
  of increased infiltration. Root growth and porosity as a mediator were not tested
  in the selected comparison.
- Surface material replacement is described in the original as placement of salvaged
  or previously stored oxidized surface materials. The paper does not document an
  isolated pedogenic A horizon in the replacement layer.
- The Discussion states that sampling did not explicitly account for distance from
  ripper traces within plots. The treatment summaries do not specify where the physical
  change occurred within each plot.
```
