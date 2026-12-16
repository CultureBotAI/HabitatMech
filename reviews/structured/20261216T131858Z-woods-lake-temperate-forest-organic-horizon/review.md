# Liming of the Oe and Oa soil horizons in the Woods Lake watershed

- Review: 20261216T131858Z-woods-lake-temperate-forest-organic-horizon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:17:35.455332Z
- Finished UTC: 2026-12-16T13:18:58.202599Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In 1989 two approximately 50-ha Woods Lake subcatchments received one aerial application of limestone pellets and two subcatchments served as untreated controls. In 2008, five 0.04-ha plots per subcatchment each supplied six sampling locations. Investigators chose plots to span the landscape and reduce differences in vegetation, aspect and slope. The intervention was applied to subcatchments. In 2008 the mean soil pH in control and limed subcatchments was 4.1 and 5.3 in Oe and 3.9 and 4.7 in Oa, respectively (P &lt; 0.001 for each horizon). The authors measured pH in a 1:10 soil-to-water preparation. The Results report treatment-group means and Fig. 1B shows the subcatchments separately. Table 4 reports exchangeable calcium stocks in kmol Ca/ha (mean ± SE). In control subcatchments C1 and C2 and limed subcatchments L1 and L2, respectively, Oe contained 1.4 ± 0.3, 0.9 ± 0.3, 6.1 ± 1.6 and 4.7 ± 1.0. Oa contained 1.1 ± 0.5, 1.5 ± 1.0, 19.3 ± 5.2 and 20.0 ± 5.0. The lime term had P &lt; 0.001 in each horizon. The pool estimates used ammonium-chloride-extractable calcium and sampled soil mass per unit area.

## Scope And Provenance

Assess separately sampled temperate forest Oe and Oa soil after an experimental watershed intervention.

Selection: GOLD node 6006 identifies the organic horizon of temperate forest soil and has zero organism, study and biosample assertions in the frozen hierarchy. The independently studied Woods Lake watershed in the Adirondacks, New York, has mixed hardwood forest on Spodosols. The authors separately sampled the partially decomposed Oe and humified Oa horizons.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7c2bcf233e | data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml | generated | temperate forest soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7c2bcf233e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7c2bcf233e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7c2bcf233e | The native validation passed. |

## Scientific And Domain Assessments

### Nineteen-year pH and exchangeable calcium contrasts in temperate forest organic horizons

evidence: supported. Targets: habitatmech:GOLD.7c2bcf233e.

In 2008 the mean soil pH in control and limed subcatchments was 4.1 and 5.3 in Oe and 3.9 and 4.7 in Oa, respectively (P &lt; 0.001 for each horizon). The authors measured pH in a 1:10 soil-to-water preparation. The Results report treatment-group means and Fig. 1B shows the subcatchments separately. Table 4 reports exchangeable calcium stocks in kmol Ca/ha (mean ± SE). In control subcatchments C1 and C2 and limed subcatchments L1 and L2, respectively, Oe contained 1.4 ± 0.3, 0.9 ± 0.3, 6.1 ± 1.6 and 4.7 ± 1.0. Oa contained 1.1 ± 0.5, 1.5 ± 1.0, 19.3 ± 5.2 and 20.0 ± 5.0. The lime term had P &lt; 0.001 in each horizon. The pool estimates used ammonium-chloride-extractable calcium and sampled soil mass per unit area.

## Findings

### F1: The temperate forest organic horizon lacks a field comparison of soil pH and exchangeable calcium after liming

minor / open / confirmed; issue key: woods-lake-temperate-forest-organic-horizon.

The existing temperate O-horizon graph describes metagenomic responses to warming. Woods Lake supplies independent field evidence on the response of Oe and Oa soil pH and exchangeable calcium stocks to catchment liming.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Woods Lake forest-floor pH and exchangeable calcium comparisons after catchment liming.

- Check the two limed and two untreated subcatchments, separate Oe and Oa measurements and distinction between pH, calcium concentration and calcium stock.
- Retain the prior warming graph and its history. Verify native canary, schema and strict evidence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml; GOLD node 6006, temperate forest organic horizon and existing warming study | supports | GOLD node 6006 identifies the organic horizon of temperate forest soil and has zero organism, study and biosample assertions in the frozen hierarchy. The independently studied Woods Lake watershed in the Adirondacks, New York, has mixed hardwood forest on Spodosols. The authors separately sampled the partially decomposed Oe and humified Oa horizons. The existing temperate O-horizon graph describes metagenomic responses to warming. Woods Lake supplies independent field evidence on the response of Oe and Oa soil pH and exchangeable calcium stocks to catchment liming. |
| E2 | PMID:24555321; Melvin et al. 2013, Methods pp. 1963–1966, study area, plot selection, soil collection, soil laboratory analyses and statistics | supports | In 1989 two approximately 50-ha Woods Lake subcatchments received one aerial application of limestone pellets and two subcatchments served as untreated controls. In 2008, five 0.04-ha plots per subcatchment each supplied six sampling locations. Investigators chose plots to span the landscape and reduce differences in vegetation, aspect and slope. The intervention was applied to subcatchments. The 2008 differences compare untreated and limed subcatchments 19 years after treatment. The paper gives no randomized subcatchment assignment. Its mixed model treated the lime treatment and nested subcatchment as fixed effects and the plots and within-plot samples as random effects. Soil pH measured in water and exchangeable calcium pool estimates describe the sampled forest floor. Soil chemistry and plot selection limit extrapolation to other catchments. |
| E3 | https://people.clas.ufl.edu/jlichstein/files/Melvin_etal_2013_Ecol_Applic.pdf#page=6; Results p. 1967, Table 4, Oe and Oa rows, control and limed subcatchments | supports | Table 4 reports exchangeable calcium stocks in kmol Ca/ha (mean ± SE). In control subcatchments C1 and C2 and limed subcatchments L1 and L2, respectively, Oe contained 1.4 ± 0.3, 0.9 ± 0.3, 6.1 ± 1.6 and 4.7 ± 1.0. Oa contained 1.1 ± 0.5, 1.5 ± 1.0, 19.3 ± 5.2 and 20.0 ± 5.0. The lime term had P &lt; 0.001 in each horizon. The pool estimates used ammonium-chloride-extractable calcium and sampled soil mass per unit area. |
| E4 | https://people.clas.ufl.edu/jlichstein/files/Melvin_etal_2013_Ecol_Applic.pdf#page=7; Results p. 1967 and Figure 1B, p. 1968, separate subcatchment pH observations | supports | In 2008 the mean soil pH in control and limed subcatchments was 4.1 and 5.3 in Oe and 3.9 and 4.7 in Oa, respectively (P &lt; 0.001 for each horizon). The authors measured pH in a 1:10 soil-to-water preparation. The Results report treatment-group means and Fig. 1B shows the subcatchments separately. |

## Limits And Additional Notes

- The 2008 differences compare untreated and limed subcatchments 19 years after treatment. The paper gives no randomized subcatchment assignment. Its mixed model treated the lime treatment and nested subcatchment as fixed effects and the plots and within-plot samples as random effects. Soil pH measured in water and exchangeable calcium pool estimates describe the sampled forest floor. Soil chemistry and plot selection limit extrapolation to other catchments.
- GOLD node 6006 identifies the organic horizon of temperate forest soil and has zero organism, study and biosample assertions in the frozen hierarchy. The independently studied Woods Lake watershed in the Adirondacks, New York, has mixed hardwood forest on Spodosols. The authors separately sampled the partially decomposed Oe and humified Oa horizons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T131858Z-woods-lake-temperate-forest-organic-horizon
kind: record
repository: CultureBotAI/HabitatMech
title: Liming of the Oe and Oa soil horizons in the Woods Lake watershed
started_at: '2026-12-16T13:17:35.455332Z'
finished_at: '2026-12-16T13:18:58.202599Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the author-hosted published paper, field
    sampling, model, original Table 4 and Figure 1B. A second reader independently
    verified horizon identity, sampling hierarchy and Table 4 values.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In 1989 two approximately 50-ha Woods Lake subcatchments received one aerial
  application of limestone pellets and two subcatchments served as untreated controls.
  In 2008, five 0.04-ha plots per subcatchment each supplied six sampling locations.
  Investigators chose plots to span the landscape and reduce differences in vegetation,
  aspect and slope. The intervention was applied to subcatchments. In 2008 the mean
  soil pH in control and limed subcatchments was 4.1 and 5.3 in Oe and 3.9 and 4.7
  in Oa, respectively (P < 0.001 for each horizon). The authors measured pH in a 1:10
  soil-to-water preparation. The Results report treatment-group means and Fig. 1B
  shows the subcatchments separately. Table 4 reports exchangeable calcium stocks
  in kmol Ca/ha (mean ± SE). In control subcatchments C1 and C2 and limed subcatchments
  L1 and L2, respectively, Oe contained 1.4 ± 0.3, 0.9 ± 0.3, 6.1 ± 1.6 and 4.7 ±
  1.0. Oa contained 1.1 ± 0.5, 1.5 ± 1.0, 19.3 ± 5.2 and 20.0 ± 5.0. The lime term
  had P < 0.001 in each horizon. The pool estimates used ammonium-chloride-extractable
  calcium and sampled soil mass per unit area.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml
    sha256: 029af22a745d3f2446fab52d7ab5062b7b9982aa13e78f997cfa62a4ab980a73
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T033027Z-temperate-o-horizon-applied-warming/review.yaml
    sha256: 7b05016b2f2cdeceeefe36887ff830b77965f02fc75ee0c5143e10d5b3992713
    role: context
targets:
- target_id: habitatmech:GOLD.7c2bcf233e
  label: temperate forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic__a8bed45b.yaml
    role: Authoritative study graph
scope:
  description: Assess separately sampled temperate forest Oe and Oa soil after an
    experimental watershed intervention.
  selection: GOLD node 6006 identifies the organic horizon of temperate forest soil
    and has zero organism, study and biosample assertions in the frozen hierarchy.
    The independently studied Woods Lake watershed in the Adirondacks, New York, has
    mixed hardwood forest on Spodosols. The authors separately sampled the partially
    decomposed Oe and humified Oa horizons.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7c2bcf233e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml
  locator: GOLD node 6006, temperate forest organic horizon and existing warming study
  summary: GOLD node 6006 identifies the organic horizon of temperate forest soil
    and has zero organism, study and biosample assertions in the frozen hierarchy.
    The independently studied Woods Lake watershed in the Adirondacks, New York, has
    mixed hardwood forest on Spodosols. The authors separately sampled the partially
    decomposed Oe and humified Oa horizons. The existing temperate O-horizon graph
    describes metagenomic responses to warming. Woods Lake supplies independent field
    evidence on the response of Oe and Oa soil pH and exchangeable calcium stocks
    to catchment liming.
  snapshot_sha256: 029af22a745d3f2446fab52d7ab5062b7b9982aa13e78f997cfa62a4ab980a73
  accessed_at: '2026-12-16T13:18:58.202599Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:24555321
  locator: Melvin et al. 2013, Methods pp. 1963–1966, study area, plot selection,
    soil collection, soil laboratory analyses and statistics
  summary: In 1989 two approximately 50-ha Woods Lake subcatchments received one aerial
    application of limestone pellets and two subcatchments served as untreated controls.
    In 2008, five 0.04-ha plots per subcatchment each supplied six sampling locations.
    Investigators chose plots to span the landscape and reduce differences in vegetation,
    aspect and slope. The intervention was applied to subcatchments. The 2008 differences
    compare untreated and limed subcatchments 19 years after treatment. The paper
    gives no randomized subcatchment assignment. Its mixed model treated the lime
    treatment and nested subcatchment as fixed effects and the plots and within-plot
    samples as random effects. Soil pH measured in water and exchangeable calcium
    pool estimates describe the sampled forest floor. Soil chemistry and plot selection
    limit extrapolation to other catchments.
  snapshot_sha256: fcc899d3b5a6a6e8f38a7e599fbee9e0064f28ae7280d10dd5bac274f3d43b40
  accessed_at: '2026-12-16T13:18:58.202599Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://people.clas.ufl.edu/jlichstein/files/Melvin_etal_2013_Ecol_Applic.pdf#page=6
  locator: Results p. 1967, Table 4, Oe and Oa rows, control and limed subcatchments
  summary: Table 4 reports exchangeable calcium stocks in kmol Ca/ha (mean ± SE).
    In control subcatchments C1 and C2 and limed subcatchments L1 and L2, respectively,
    Oe contained 1.4 ± 0.3, 0.9 ± 0.3, 6.1 ± 1.6 and 4.7 ± 1.0. Oa contained 1.1 ±
    0.5, 1.5 ± 1.0, 19.3 ± 5.2 and 20.0 ± 5.0. The lime term had P < 0.001 in each
    horizon. The pool estimates used ammonium-chloride-extractable calcium and sampled
    soil mass per unit area.
  snapshot_sha256: 77801b34ff707b90b726e9f98177dc6abf98a6333eda733e648c367651710fb7
  accessed_at: '2026-12-16T13:18:58.202599Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://people.clas.ufl.edu/jlichstein/files/Melvin_etal_2013_Ecol_Applic.pdf#page=7
  locator: Results p. 1967 and Figure 1B, p. 1968, separate subcatchment pH observations
  summary: In 2008 the mean soil pH in control and limed subcatchments was 4.1 and
    5.3 in Oe and 3.9 and 4.7 in Oa, respectively (P < 0.001 for each horizon). The
    authors measured pH in a 1:10 soil-to-water preparation. The Results report treatment-group
    means and Fig. 1B shows the subcatchments separately.
  snapshot_sha256: d3eac21b75ec4093b534f9c036f23aaeea771e82b0f49fcd484194f0bc9cc140
  accessed_at: '2026-12-16T13:18:58.202599Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/woods-lake-temperate-forest-organic-horizon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/woods-lake-temperate-forest-organic-horizon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/woods-lake-temperate-forest-organic-horizon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nineteen-year pH and exchangeable calcium contrasts in temperate forest organic
    horizons
  outcome: supported
  summary: In 2008 the mean soil pH in control and limed subcatchments was 4.1 and
    5.3 in Oe and 3.9 and 4.7 in Oa, respectively (P < 0.001 for each horizon). The
    authors measured pH in a 1:10 soil-to-water preparation. The Results report treatment-group
    means and Fig. 1B shows the subcatchments separately. Table 4 reports exchangeable
    calcium stocks in kmol Ca/ha (mean ± SE). In control subcatchments C1 and C2 and
    limed subcatchments L1 and L2, respectively, Oe contained 1.4 ± 0.3, 0.9 ± 0.3,
    6.1 ± 1.6 and 4.7 ± 1.0. Oa contained 1.1 ± 0.5, 1.5 ± 1.0, 19.3 ± 5.2 and 20.0
    ± 5.0. The lime term had P < 0.001 in each horizon. The pool estimates used ammonium-chloride-extractable
    calcium and sampled soil mass per unit area.
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: woods-lake-temperate-forest-organic-horizon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The temperate forest organic horizon lacks a field comparison of soil pH
    and exchangeable calcium after liming
  description: The existing temperate O-horizon graph describes metagenomic responses
    to warming. Woods Lake supplies independent field evidence on the response of
    Oe and Oa soil pH and exchangeable calcium stocks to catchment liming.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic__a8bed45b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Woods Lake forest-floor pH and exchangeable calcium comparisons
    after catchment liming.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the two limed and two untreated subcatchments, separate Oe and Oa measurements
    and distinction between pH, calcium concentration and calcium stock.
  - Retain the prior warming graph and its history. Verify native canary, schema and
    strict evidence.
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic__a8bed45b.yaml
    role: Authoritative study graph
limitations:
- The 2008 differences compare untreated and limed subcatchments 19 years after treatment.
  The paper gives no randomized subcatchment assignment. Its mixed model treated the
  lime treatment and nested subcatchment as fixed effects and the plots and within-plot
  samples as random effects. Soil pH measured in water and exchangeable calcium pool
  estimates describe the sampled forest floor. Soil chemistry and plot selection limit
  extrapolation to other catchments.
- GOLD node 6006 identifies the organic horizon of temperate forest soil and has zero
  organism, study and biosample assertions in the frozen hierarchy. The independently
  studied Woods Lake watershed in the Adirondacks, New York, has mixed hardwood forest
  on Spodosols. The authors separately sampled the partially decomposed Oe and humified
  Oa horizons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T033027Z-temperate-o-horizon-applied-warming
  relationship: The field liming comparison complements the previously reviewed warming
    study.
```
