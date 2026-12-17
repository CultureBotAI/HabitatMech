# Field amendment and allocation of glucose carbon in cropped Russell Ranch soil

- Review: 20261217T223050Z-russell-ranch-agricultural-soil-microbial-carbon-use
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:29:12.256602Z
- Finished UTC: 2026-12-17T22:30:50.240939Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Manure history increased tracer-based microbial carbon use efficiency at the lower glucose dose. The higher-dose comparison was nonsignificant. The isotope fraction of assay CO₂ was lower in manure-treated soil at each glucose dose.

## Scope And Provenance

Sayre et al. studied eight randomized, cropped silty clay loam plots at Russell Ranch near Davis, California. Four received manure and four received mineral fertilizer. Ten cores from the center bed of each plot, sampled to 15 cm, formed one soil composite per plot on the final sampling day (day 665). The end-point assay tested two glucose additions in fresh field soil, with four microcosms per field-treatment and assay-dose combination. The authors calculated glucose-derived microbial carbon use efficiency as labelled microbial biomass carbon divided by the sum of labelled biomass carbon and cumulative respired labelled carbon. The second endpoint was the atom percentage of carbon-13 in collected CO₂.

Selection: The maintained ENVO record describes soil in agricultural ecosystems. Its five source attestations remain independent of the eight soil plots at Russell Ranch. The prior three graphs cover nitrogen transformations and losses, an acetylene assay, and Reckenholz topsoil porosity.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9b1ccc12695f388bd1ce7de4986ec903d0fce6f2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002259 | data/habitats/terrestrial/agricultural_soil.yaml | generated | agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002259 | The native validation passed. |
| overlay | passed | True | ENVO:00002259 | The native validation passed. |
| strict | passed | True | ENVO:00002259 | The native validation passed. |

## Scientific And Domain Assessments

### Respiratory carbon-13 atom fraction and measured substrate carbon allocation

evidence: supported. Targets: ENVO:00002259.

At 1 mg glucose per g soil, glucose-derived carbon use efficiency was about 0.79 with mineral fertilizer and 0.86 with manure (P &lt; 0.05). At 3 mg glucose per g soil, the corresponding estimates were about 0.65 and 0.70. The manure–mineral fertilizer contrast at this dose was nonsignificant. At 1 mg glucose per g soil, CO₂ from mineral-fertilizer plots contained about 3.85 atom% carbon-13, compared with about 3.25 atom% from manure plots (P &lt; 0.001). At 3 mg glucose per g soil, the corresponding values were about 5.1 and 4.6 atom% carbon-13 (P &lt; 0.001). The plotted means and standard-deviation bars are from laboratory assays of the final field samples. The tracer fraction concerns the added glucose. Gas isotope composition does not directly measure a CO₂ flux or a proportion of all substrate respired. The field treatments also differed in organic matter inputs.

## Findings

### F1: Agricultural soil lacks the Russell Ranch field treatment and subsequent microbial carbon allocation measurements

minor / open / confirmed; issue key: russell-ranch-agricultural-soil-microbial-carbon-use.

Manure history increased tracer-based microbial carbon use efficiency at the lower glucose dose. The higher-dose comparison was nonsignificant. The isotope fraction of assay CO₂ was lower in manure-treated soil at each glucose dose.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Russell Ranch site, field-to-laboratory comparison and four dose-specific microbial carbon response measurements. Preserve all three current graphs and the five source attestations.

- Verify eight randomized plots and four microcosms per field-treatment and glucose-dose combination.
- Verify four Fig. 1 treatment contrasts, the nonsignificant high-dose CUE result and distinction between isotope fraction and gas flux.
- Preserve the prior three graphs and all source attestations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00002259; Agricultural soil record, five source attestations and three earlier graphs. | supports | The maintained ENVO record describes soil in agricultural ecosystems. Its five source attestations remain independent of the eight soil plots at Russell Ranch. The prior three graphs cover nitrogen transformations and losses, an acetylene assay, and Reckenholz topsoil porosity. |
| E2 | DOI:10.1007/s00374-026-01986-w; Sayre et al. (2026), Experimental design and soil sampling, C use efficiency, Fig. 1A–B, and Results. | supports | Sayre et al. studied eight randomized, cropped silty clay loam plots at Russell Ranch near Davis, California. Four received manure and four received mineral fertilizer. Ten cores from the center bed of each plot, sampled to 15 cm, formed one soil composite per plot on the final sampling day (day 665). The end-point assay tested two glucose additions in fresh field soil, with four microcosms per field-treatment and assay-dose combination. The authors calculated glucose-derived microbial carbon use efficiency as labelled microbial biomass carbon divided by the sum of labelled biomass carbon and cumulative respired labelled carbon. The second endpoint was the atom percentage of carbon-13 in collected CO₂. Manure history increased tracer-based microbial carbon use efficiency at the lower glucose dose. The higher-dose comparison was nonsignificant. The isotope fraction of assay CO₂ was lower in manure-treated soil at each glucose dose. |
| E3 | reviews/structured/20261216T195222Z-reckenholz-ley-porosity-scope/review.yaml; Earlier review of the Reckenholz porosity response, cover and soil depth. | supports | The maintained ENVO record describes soil in agricultural ecosystems. Its five source attestations remain independent of the eight soil plots at Russell Ranch. The prior three graphs cover nitrogen transformations and losses, an acetylene assay, and Reckenholz topsoil porosity. |

## Limits And Additional Notes

- The plotted means and standard-deviation bars are from laboratory assays of the final field samples. The tracer fraction concerns the added glucose. Gas isotope composition does not directly measure a CO₂ flux or a proportion of all substrate respired. The field treatments also differed in organic matter inputs.
- The maintained ENVO record describes soil in agricultural ecosystems. Its five source attestations remain independent of the eight soil plots at Russell Ranch. The prior three graphs cover nitrogen transformations and losses, an acetylene assay, and Reckenholz topsoil porosity.
- The publisher supplies the article under CC BY 4.0. Fig. 1 and the published results were independently checked against the full article. Library status is recorded separately for the verified publisher PDF.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T223050Z-russell-ranch-agricultural-soil-microbial-carbon-use
kind: record
repository: CultureBotAI/HabitatMech
title: Field amendment and allocation of glucose carbon in cropped Russell Ranch soil
started_at: '2026-12-17T22:29:12.256602Z'
finished_at: '2026-12-17T22:30:50.240939Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original figure, tracer denominator,
    replication levels, direction and statistical annotations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Manure history increased tracer-based microbial carbon use efficiency at
  the lower glucose dose. The higher-dose comparison was nonsignificant. The isotope
  fraction of assay CO₂ was lower in manure-treated soil at each glucose dose.
source:
  git_revision: 9b1ccc12695f388bd1ce7de4986ec903d0fce6f2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: 1887275b77a23450a0ce68cd1f87f35e1dd8928bad584a304e72f741be2d1597
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T014636Z-reckenholz-agricultural-soil-compaction/review.yaml
    sha256: 4c69b389da81c19c08124a45ebe937fbe8fea4db08fbfe66e207b9d886001a94
    role: context
  - path: reviews/structured/20261216T114519Z-lincoln-agricultural-soil-nitrate-leaching/review.yaml
    sha256: 3e7b41ffe9bb24d18ba39fcdf7286286c6e12f330634d4eea417220e58a6a531
    role: context
  - path: reviews/structured/20261216T195222Z-reckenholz-ley-porosity-scope/review.yaml
    sha256: 582759c85d18501ae669c2db1dbb2ab16bc151202b7ce0bcbf7937128ab4a9c8
    role: context
targets:
- target_id: ENVO:00002259
  label: agricultural soil
  path: data/habitats/terrestrial/agricultural_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
scope:
  description: Sayre et al. studied eight randomized, cropped silty clay loam plots
    at Russell Ranch near Davis, California. Four received manure and four received
    mineral fertilizer. Ten cores from the center bed of each plot, sampled to 15
    cm, formed one soil composite per plot on the final sampling day (day 665). The
    end-point assay tested two glucose additions in fresh field soil, with four microcosms
    per field-treatment and assay-dose combination. The authors calculated glucose-derived
    microbial carbon use efficiency as labelled microbial biomass carbon divided by
    the sum of labelled biomass carbon and cumulative respired labelled carbon. The
    second endpoint was the atom percentage of carbon-13 in collected CO₂.
  selection: The maintained ENVO record describes soil in agricultural ecosystems.
    Its five source attestations remain independent of the eight soil plots at Russell
    Ranch. The prior three graphs cover nitrogen transformations and losses, an acetylene
    assay, and Reckenholz topsoil porosity.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00002259
  locator: Agricultural soil record, five source attestations and three earlier graphs.
  summary: The maintained ENVO record describes soil in agricultural ecosystems. Its
    five source attestations remain independent of the eight soil plots at Russell
    Ranch. The prior three graphs cover nitrogen transformations and losses, an acetylene
    assay, and Reckenholz topsoil porosity.
  snapshot_sha256: 1887275b77a23450a0ce68cd1f87f35e1dd8928bad584a304e72f741be2d1597
  accessed_at: '2026-12-17T22:30:50.240939Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s00374-026-01986-w
  locator: Sayre et al. (2026), Experimental design and soil sampling, C use efficiency,
    Fig. 1A–B, and Results.
  summary: Sayre et al. studied eight randomized, cropped silty clay loam plots at
    Russell Ranch near Davis, California. Four received manure and four received mineral
    fertilizer. Ten cores from the center bed of each plot, sampled to 15 cm, formed
    one soil composite per plot on the final sampling day (day 665). The end-point
    assay tested two glucose additions in fresh field soil, with four microcosms per
    field-treatment and assay-dose combination. The authors calculated glucose-derived
    microbial carbon use efficiency as labelled microbial biomass carbon divided by
    the sum of labelled biomass carbon and cumulative respired labelled carbon. The
    second endpoint was the atom percentage of carbon-13 in collected CO₂. Manure
    history increased tracer-based microbial carbon use efficiency at the lower glucose
    dose. The higher-dose comparison was nonsignificant. The isotope fraction of assay
    CO₂ was lower in manure-treated soil at each glucose dose.
  snapshot_sha256: 5488249acd697693a549d31896ed70c1dc3fd0bffcfaaf8f68274cf9ebc9a731
  accessed_at: '2026-12-17T22:30:50.240939Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261216T195222Z-reckenholz-ley-porosity-scope/review.yaml
  locator: Earlier review of the Reckenholz porosity response, cover and soil depth.
  summary: The maintained ENVO record describes soil in agricultural ecosystems. Its
    five source attestations remain independent of the eight soil plots at Russell
    Ranch. The prior three graphs cover nitrogen transformations and losses, an acetylene
    assay, and Reckenholz topsoil porosity.
  snapshot_sha256: 582759c85d18501ae669c2db1dbb2ab16bc151202b7ce0bcbf7937128ab4a9c8
  accessed_at: '2026-12-17T22:30:50.240939Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/russell-ranch-agricultural-soil-microbial-carbon-use/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/russell-ranch-agricultural-soil-microbial-carbon-use/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/russell-ranch-agricultural-soil-microbial-carbon-use/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Respiratory carbon-13 atom fraction and measured substrate carbon allocation
  outcome: supported
  summary: At 1 mg glucose per g soil, glucose-derived carbon use efficiency was about
    0.79 with mineral fertilizer and 0.86 with manure (P < 0.05). At 3 mg glucose
    per g soil, the corresponding estimates were about 0.65 and 0.70. The manure–mineral
    fertilizer contrast at this dose was nonsignificant. At 1 mg glucose per g soil,
    CO₂ from mineral-fertilizer plots contained about 3.85 atom% carbon-13, compared
    with about 3.25 atom% from manure plots (P < 0.001). At 3 mg glucose per g soil,
    the corresponding values were about 5.1 and 4.6 atom% carbon-13 (P < 0.001). The
    plotted means and standard-deviation bars are from laboratory assays of the final
    field samples. The tracer fraction concerns the added glucose. Gas isotope composition
    does not directly measure a CO₂ flux or a proportion of all substrate respired.
    The field treatments also differed in organic matter inputs.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: russell-ranch-agricultural-soil-microbial-carbon-use
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Agricultural soil lacks the Russell Ranch field treatment and subsequent
    microbial carbon allocation measurements
  description: Manure history increased tracer-based microbial carbon use efficiency
    at the lower glucose dose. The higher-dose comparison was nonsignificant. The
    isotope fraction of assay CO₂ was lower in manure-treated soil at each glucose
    dose.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Russell Ranch site, field-to-laboratory comparison and four
    dose-specific microbial carbon response measurements. Preserve all three current
    graphs and the five source attestations.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify eight randomized plots and four microcosms per field-treatment and glucose-dose
    combination.
  - Verify four Fig. 1 treatment contrasts, the nonsignificant high-dose CUE result
    and distinction between isotope fraction and gas flux.
  - Preserve the prior three graphs and all source attestations.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- The plotted means and standard-deviation bars are from laboratory assays of the
  final field samples. The tracer fraction concerns the added glucose. Gas isotope
  composition does not directly measure a CO₂ flux or a proportion of all substrate
  respired. The field treatments also differed in organic matter inputs.
- The maintained ENVO record describes soil in agricultural ecosystems. Its five source
  attestations remain independent of the eight soil plots at Russell Ranch. The prior
  three graphs cover nitrogen transformations and losses, an acetylene assay, and
  Reckenholz topsoil porosity.
- The publisher supplies the article under CC BY 4.0. Fig. 1 and the published results
  were independently checked against the full article. Library status is recorded
  separately for the verified publisher PDF.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T195222Z-reckenholz-ley-porosity-scope
  relationship: Follows the Reckenholz field-porosity scope correction. The new study
    supplies a different site and measured process.
```
