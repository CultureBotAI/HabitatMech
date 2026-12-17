# Review field soil carbon dioxide efflux after nitrogen additions in Dinghushan Biosphere Reserve

- Review: 20261217T005623Z-dinghushan-reserve-soil-nitrogen-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:54:53.088279Z
- Finished UTC: 2026-12-17T00:56:23.126469Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Field nitrogen additions to mature forest plots in Dinghushan reduced measured soil-surface carbon dioxide efflux at the highest addition. Repeated chamber measurements covered a full year and showed a larger difference during the growing season.

## Scope And Provenance

Assess measured soil respiration following randomized field additions of nitrogen to mature forest soil.

Selection: GOLD records soil in a nature reserve under a terrestrial soil path. Mo et al. measured soil-surface carbon dioxide efflux in a mature forest within the Dinghushan Biosphere Reserve in China. The field study measures a response to nitrogen addition that is absent from the earlier Ailaoshan glucose-incubation and Jasper Ridge field-moisture graphs.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5d52c5b5510252eba2be1e1d1b1306aacde05545.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.576e16fca0 | data/habitats/terrestrial/nature_reserve_soil.yaml | generated | nature reserve soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.576e16fca0 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.576e16fca0 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.576e16fca0 | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogen additions and soil-surface carbon dioxide efflux in reserve soil

evidence: supported. Targets: habitatmech:GOLD.576e16fca0.

The researchers randomly allocated twelve 20 × 10 m plots among water-only control and three nitrogen additions (5, 10 or 15 g N/m²/year), with three plots per arm. The nitrogen treatments began in 2003 and continued during flux monitoring from October 2005 through September 2006. Two chambers per plot supplied repeated measurements of soil-surface carbon dioxide efflux. The annual mean soil-surface fluxes were 69 ± 3, 72 ± 3, 63 ± 1 and 59 ± 1 mg CO₂-C/m²/hour in the control, low, medium and high nitrogen plots, respectively (Results and Figure 2a, means ± SE, three plots per treatment). The annual treatment test gave P = 0.013. Only the high addition differed significantly from the control in the annual comparison. In the April–September growing season, mean efflux was 95 ± 6 mg CO₂-C/m²/hour in the control and 76 ± 2 under high nitrogen. The treatment test for the dry season gave P = 0.87. The warm-season means describe the same trial and are included in the annual values.

## Findings

### F1: The nature reserve soil record lacks a replicated field comparison of soil carbon dioxide efflux under nitrogen addition

minor / open / confirmed; issue key: dinghushan-reserve-soil-nitrogen-respiration.

Field nitrogen additions to mature forest plots in Dinghushan reduced measured soil-surface carbon dioxide efflux at the highest addition. Repeated chamber measurements covered a full year and showed a larger difference during the growing season.

## Recommended Actions And Acceptance Checks

### ACT1

Append the directly measured Dinghushan nitrogen-addition flux response alongside the existing laboratory and field results.

- Retain both prior graphs and their full history.
- Separate annual and growing-season fluxes and use Figure 2a and the Results for the annual high-nitrogen mean.
- Distinguish independent field plots from chamber readings and avoid attribution to roots or microbes separately.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.576e16fca0; Nature reserve soil identity, retained GOLD path and independent prior studies. | supports | GOLD records soil in a nature reserve under a terrestrial soil path. Mo et al. measured soil-surface carbon dioxide efflux in a mature forest within the Dinghushan Biosphere Reserve in China. The field study measures a response to nitrogen addition that is absent from the earlier Ailaoshan glucose-incubation and Jasper Ridge field-moisture graphs. |
| E2 | https://doi.org/10.1111/j.1365-2486.2007.01503.x; Methods, Results and Figure 2a. | supports | The researchers randomly allocated twelve 20 × 10 m plots among water-only control and three nitrogen additions (5, 10 or 15 g N/m²/year), with three plots per arm. The nitrogen treatments began in 2003 and continued during flux monitoring from October 2005 through September 2006. Two chambers per plot supplied repeated measurements of soil-surface carbon dioxide efflux. The Results and Figure 2a support 59 ± 1 for annual mean high-nitrogen efflux. The abstract prints 58 ± 3. The researchers calculated surface flux from chamber concentration changes. This combines root and microbial respiration. The annual figure reports n = 3 plots per treatment. The repeated-measures analysis used six chambers per treatment and excluded seven of 816 observations. Repeated dates and chambers within a plot do not increase the number of independently assigned treatments. |
| E3 | https://doi.org/10.1111/j.1365-2486.2007.01503.x; Annual means in Figure 2a, seasonal comparison in Results and differing abstract value. | supports | The annual mean soil-surface fluxes were 69 ± 3, 72 ± 3, 63 ± 1 and 59 ± 1 mg CO₂-C/m²/hour in the control, low, medium and high nitrogen plots, respectively (Results and Figure 2a, means ± SE, three plots per treatment). The annual treatment test gave P = 0.013. Only the high addition differed significantly from the control in the annual comparison. In the April–September growing season, mean efflux was 95 ± 6 mg CO₂-C/m²/hour in the control and 76 ± 2 under high nitrogen. The treatment test for the dry season gave P = 0.87. The warm-season means describe the same trial and are included in the annual values. |
| E4 | habitatmech:GOLD.576e16fca0; Jasper Ridge scientific review; prior finding and graph. | supports | The earlier laboratory glucose experiment has a resolved scientific-review finding. The Jasper Ridge review saved an open finding before adding the warming and soil-moisture graph. The source and principal both retain its graph and review status. This case concerns a separate nitrogen-addition treatment in reserve soil. |

## Limits And Additional Notes

- GOLD records soil in a nature reserve under a terrestrial soil path. Mo et al. measured soil-surface carbon dioxide efflux in a mature forest within the Dinghushan Biosphere Reserve in China. The field study measures a response to nitrogen addition that is absent from the earlier Ailaoshan glucose-incubation and Jasper Ridge field-moisture graphs.
- The Results and Figure 2a support 59 ± 1 for annual mean high-nitrogen efflux. The abstract prints 58 ± 3. The researchers calculated surface flux from chamber concentration changes. This combines root and microbial respiration. The annual figure reports n = 3 plots per treatment. The repeated-measures analysis used six chambers per treatment and excluded seven of 816 observations. Repeated dates and chambers within a plot do not increase the number of independently assigned treatments.
- The earlier laboratory glucose experiment has a resolved scientific-review finding. The Jasper Ridge review saved an open finding before adding the warming and soil-moisture graph. The source and principal both retain its graph and review status. This case concerns a separate nitrogen-addition treatment in reserve soil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T005623Z-dinghushan-reserve-soil-nitrogen-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Review field soil carbon dioxide efflux after nitrogen additions in Dinghushan
  Biosphere Reserve
started_at: '2026-12-17T00:54:53.088279Z'
finished_at: '2026-12-17T00:56:23.126469Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the experimental allocation, chamber nesting, seasonal
    and annual means against the Methods, Results and Figure 2a. An independent reader
    inspected the journal figure and compared the Results to the differing abstract
    value. I compared the existing record, graphs and scientific finding heads to
    their placed versions.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Field nitrogen additions to mature forest plots in Dinghushan reduced measured
  soil-surface carbon dioxide efflux at the highest addition. Repeated chamber measurements
  covered a full year and showed a larger difference during the growing season.
source:
  git_revision: 5d52c5b5510252eba2be1e1d1b1306aacde05545
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/nature_reserve_soil.yaml
    sha256: 1f0ae4058c44711631416385dd08b6645fa8cf42c6767134f969978f082ad856
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: reviews/structured/20261216T074003Z-jasper-ridge-reserve-soil-warming/review.yaml
    sha256: 874b7235703c8d63d398e1d6fc8eaf45102d6b54446fd4c2b83f56a32d0665f0
    role: context
targets:
- target_id: habitatmech:GOLD.576e16fca0
  label: nature reserve soil
  path: data/habitats/terrestrial/nature_reserve_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Authoritative study graph
scope:
  description: Assess measured soil respiration following randomized field additions
    of nitrogen to mature forest soil.
  selection: GOLD records soil in a nature reserve under a terrestrial soil path.
    Mo et al. measured soil-surface carbon dioxide efflux in a mature forest within
    the Dinghushan Biosphere Reserve in China. The field study measures a response
    to nitrogen addition that is absent from the earlier Ailaoshan glucose-incubation
    and Jasper Ridge field-moisture graphs.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.576e16fca0
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.576e16fca0
  locator: Nature reserve soil identity, retained GOLD path and independent prior
    studies.
  summary: GOLD records soil in a nature reserve under a terrestrial soil path. Mo
    et al. measured soil-surface carbon dioxide efflux in a mature forest within the
    Dinghushan Biosphere Reserve in China. The field study measures a response to
    nitrogen addition that is absent from the earlier Ailaoshan glucose-incubation
    and Jasper Ridge field-moisture graphs.
  snapshot_sha256: 1f0ae4058c44711631416385dd08b6645fa8cf42c6767134f969978f082ad856
  accessed_at: '2026-12-17T00:56:23.126469Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2007.01503.x
  locator: Methods, Results and Figure 2a.
  summary: The researchers randomly allocated twelve 20 × 10 m plots among water-only
    control and three nitrogen additions (5, 10 or 15 g N/m²/year), with three plots
    per arm. The nitrogen treatments began in 2003 and continued during flux monitoring
    from October 2005 through September 2006. Two chambers per plot supplied repeated
    measurements of soil-surface carbon dioxide efflux. The Results and Figure 2a
    support 59 ± 1 for annual mean high-nitrogen efflux. The abstract prints 58 ±
    3. The researchers calculated surface flux from chamber concentration changes.
    This combines root and microbial respiration. The annual figure reports n = 3
    plots per treatment. The repeated-measures analysis used six chambers per treatment
    and excluded seven of 816 observations. Repeated dates and chambers within a plot
    do not increase the number of independently assigned treatments.
  snapshot_sha256: 0fb93f4a40dda43a13cc02d997dbb8553043b64fa467dd9ceb8123e237878356
  accessed_at: '2026-12-17T00:56:23.126469Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2007.01503.x
  locator: Annual means in Figure 2a, seasonal comparison in Results and differing
    abstract value.
  summary: The annual mean soil-surface fluxes were 69 ± 3, 72 ± 3, 63 ± 1 and 59
    ± 1 mg CO₂-C/m²/hour in the control, low, medium and high nitrogen plots, respectively
    (Results and Figure 2a, means ± SE, three plots per treatment). The annual treatment
    test gave P = 0.013. Only the high addition differed significantly from the control
    in the annual comparison. In the April–September growing season, mean efflux was
    95 ± 6 mg CO₂-C/m²/hour in the control and 76 ± 2 under high nitrogen. The treatment
    test for the dry season gave P = 0.87. The warm-season means describe the same
    trial and are included in the annual values.
  snapshot_sha256: bbda4a6258b4bac0fdca2eaff2cecd9f0046e3d7cff47c12a3e5b8a97c2cd882
  accessed_at: '2026-12-17T00:56:23.126469Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: habitatmech:GOLD.576e16fca0
  locator: Jasper Ridge scientific review; prior finding and graph.
  summary: The earlier laboratory glucose experiment has a resolved scientific-review
    finding. The Jasper Ridge review saved an open finding before adding the warming
    and soil-moisture graph. The source and principal both retain its graph and review
    status. This case concerns a separate nitrogen-addition treatment in reserve soil.
  snapshot_sha256: 874b7235703c8d63d398e1d6fc8eaf45102d6b54446fd4c2b83f56a32d0665f0
  accessed_at: '2026-12-17T00:56:23.126469Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/nature_reserve_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dinghushan-reserve-soil-nitrogen-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dinghushan-reserve-soil-nitrogen-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dinghushan-reserve-soil-nitrogen-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogen additions and soil-surface carbon dioxide efflux in reserve soil
  outcome: supported
  summary: The researchers randomly allocated twelve 20 × 10 m plots among water-only
    control and three nitrogen additions (5, 10 or 15 g N/m²/year), with three plots
    per arm. The nitrogen treatments began in 2003 and continued during flux monitoring
    from October 2005 through September 2006. Two chambers per plot supplied repeated
    measurements of soil-surface carbon dioxide efflux. The annual mean soil-surface
    fluxes were 69 ± 3, 72 ± 3, 63 ± 1 and 59 ± 1 mg CO₂-C/m²/hour in the control,
    low, medium and high nitrogen plots, respectively (Results and Figure 2a, means
    ± SE, three plots per treatment). The annual treatment test gave P = 0.013. Only
    the high addition differed significantly from the control in the annual comparison.
    In the April–September growing season, mean efflux was 95 ± 6 mg CO₂-C/m²/hour
    in the control and 76 ± 2 under high nitrogen. The treatment test for the dry
    season gave P = 0.87. The warm-season means describe the same trial and are included
    in the annual values.
  target_ids:
  - habitatmech:GOLD.576e16fca0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: dinghushan-reserve-soil-nitrogen-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The nature reserve soil record lacks a replicated field comparison of soil
    carbon dioxide efflux under nitrogen addition
  description: Field nitrogen additions to mature forest plots in Dinghushan reduced
    measured soil-surface carbon dioxide efflux at the highest addition. Repeated
    chamber measurements covered a full year and showed a larger difference during
    the growing season.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.576e16fca0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the directly measured Dinghushan nitrogen-addition flux response
    alongside the existing laboratory and field results.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain both prior graphs and their full history.
  - Separate annual and growing-season fluxes and use Figure 2a and the Results for
    the annual high-nitrogen mean.
  - Distinguish independent field plots from chamber readings and avoid attribution
    to roots or microbes separately.
  target_ids:
  - habitatmech:GOLD.576e16fca0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Authoritative study graph
limitations:
- GOLD records soil in a nature reserve under a terrestrial soil path. Mo et al. measured
  soil-surface carbon dioxide efflux in a mature forest within the Dinghushan Biosphere
  Reserve in China. The field study measures a response to nitrogen addition that
  is absent from the earlier Ailaoshan glucose-incubation and Jasper Ridge field-moisture
  graphs.
- The Results and Figure 2a support 59 ± 1 for annual mean high-nitrogen efflux. The
  abstract prints 58 ± 3. The researchers calculated surface flux from chamber concentration
  changes. This combines root and microbial respiration. The annual figure reports
  n = 3 plots per treatment. The repeated-measures analysis used six chambers per
  treatment and excluded seven of 816 observations. Repeated dates and chambers within
  a plot do not increase the number of independently assigned treatments.
- The earlier laboratory glucose experiment has a resolved scientific-review finding.
  The Jasper Ridge review saved an open finding before adding the warming and soil-moisture
  graph. The source and principal both retain its graph and review status. This case
  concerns a separate nitrogen-addition treatment in reserve soil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T074003Z-jasper-ridge-reserve-soil-warming
  relationship: The earlier laboratory glucose experiment has a resolved scientific-review
    finding. The Jasper Ridge review saved an open finding before adding the warming
    and soil-moisture graph. The source and principal both retain its graph and review
    status. This case concerns a separate nitrogen-addition treatment in reserve soil.
```
