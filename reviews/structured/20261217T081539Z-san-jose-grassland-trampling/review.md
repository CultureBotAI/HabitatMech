# Topsoil bulk density after simulated trampling and mineral nitrogen after fertilization in a Uruguayan grassland

- Review: 20261217T081539Z-san-jose-grassland-trampling
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:13:18.824465Z
- Finished UTC: 2026-12-17T08:15:39.603128Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In one Uruguayan grassland exclosure, three years of simulated trampling increased bulk density in the upper 5 cm relative to untrampled plots. In the same factorial experiment, urea-fertilized plots had more mineral nitrogen in the upper 10 cm than unfertilized plots. The authors sampled both soil outcomes at the end of the trial.

## Scope And Provenance

Surface soil in the San José natural grassland exclosure after three years of crossed field treatments.

Selection: The named owner covers soil found in grassland. Researchers directly sampled an Argiudoll in natural grassland in Uruguay. The field material is independent of the native source occurrences.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a26aff8855764807560b16378ee27ad52dd615ee.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005750 | data/habitats/terrestrial/grassland_soil.yaml | generated | grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005750 | The native validation passed. |
| overlay | passed | True | ENVO:00005750 | The native validation passed. |
| strict | passed | True | ENVO:00005750 | The native validation passed. |

## Scientific And Domain Assessments

### Grassland soil bulk density under simulated trampling and mineral N under urea addition

evidence: supported. Targets: ENVO:00005750.

In one natural grassland grazing exclosure on an Argiudoll in San José, Uruguay, researchers randomly assigned 68 plots to 16 factorial combinations plus an unmanipulated reference, four plots per treatment. The factorial design varied simulated hoof trampling, urea application, and the intensity and selectivity of defoliation. After three years, mean bulk density in the upper 5 cm was 0.7198 g/cm³ without simulated trampling and 0.7862 g/cm³ with it (9.2% higher, t₆₂ = −3.574, P &lt; 0.01). Three cores from each plot were measured separately and averaged. These are simultaneous endpoint groups. Plots in the factorial experiment were independently assigned the presence or absence of urea fertilization crossed with trampling and defoliation. The authors used urea to represent the nitrogen input associated with urine deposition. After three years the upper 10 cm contained 7.61 mg mineral N/kg soil without urea and 14.72 mg/kg with urea (93.4% higher, t₂₆ = −5.359, P &lt; 0.001). Three subsamples per plot were taken for ammonium and nitrate assays. The reported comparison is for combined mineral N.

## Findings

### F1: A field factorial experiment measured separate soil responses to hoof pressure and urea

minor / open / confirmed; issue key: san-jose-grassland-trampling.

In one natural grassland grazing exclosure on an Argiudoll in San José, Uruguay, researchers randomly assigned 68 plots to 16 factorial combinations plus an unmanipulated reference, four plots per treatment. The factorial design varied simulated hoof trampling, urea application, and the intensity and selectivity of defoliation. After three years, mean bulk density in the upper 5 cm was 0.7198 g/cm³ without simulated trampling and 0.7862 g/cm³ with it (9.2% higher, t₆₂ = −3.574, P &lt; 0.01). Three cores from each plot were measured separately and averaged. These are simultaneous endpoint groups. Plots in the factorial experiment were independently assigned the presence or absence of urea fertilization crossed with trampling and defoliation. The authors used urea to represent the nitrogen input associated with urine deposition. After three years the upper 10 cm contained 7.61 mg mineral N/kg soil without urea and 14.72 mg/kg with urea (93.4% higher, t₂₆ = −5.359, P &lt; 0.001). Three subsamples per plot were taken for ammonium and nitrate assays. The reported comparison is for combined mineral N.

## Recommended Actions And Acceptance Checks

### ACT1

Add the San José grassland field comparisons for upper-soil bulk density under simulated trampling and mineral nitrogen under urea addition.

- Confirm the 16 factorial cells and separate reference, four assigned plots per treatment and the single exclosure.
- Check the endpoint group means, analytical depth, units and test for each response.
- Preserve both earlier graphs, the native source records and prior review history. Verify the forced single-owner canary and the committed evidence report.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/grassland_soil.yaml; Native identity and source attestation | supports | The named owner covers soil found in grassland. Researchers directly sampled an Argiudoll in natural grassland in Uruguay. The field material is independent of the native source occurrences. |
| E2 | https://doi.org/10.1111/avsc.12250; Page 559, site and factorial assignment | supports | In one natural grassland grazing exclosure on an Argiudoll in San José, Uruguay, researchers randomly assigned 68 plots to 16 factorial combinations plus an unmanipulated reference, four plots per treatment. The factorial design varied simulated hoof trampling, urea application, and the intensity and selectivity of defoliation. |
| E3 | https://doi.org/10.1111/avsc.12250; Page 559, Sampling procedure, soil bulk density contrast | supports | After three years, mean bulk density in the upper 5 cm was 0.7198 g/cm³ without simulated trampling and 0.7862 g/cm³ with it (9.2% higher, t₆₂ = −3.574, P &lt; 0.01). Three cores from each plot were measured separately and averaged. These are simultaneous endpoint groups. |
| E4 | https://doi.org/10.1111/avsc.12250; Page 559, experimental design and N fertilization | supports | Plots in the factorial experiment were independently assigned the presence or absence of urea fertilization crossed with trampling and defoliation. The authors used urea to represent the nitrogen input associated with urine deposition. |
| E5 | https://doi.org/10.1111/avsc.12250; Page 559, Sampling procedure, mineral N contrast | supports | After three years the upper 10 cm contained 7.61 mg mineral N/kg soil without urea and 14.72 mg/kg with urea (93.4% higher, t₂₆ = −5.359, P &lt; 0.001). Three subsamples per plot were taken for ammonium and nitrate assays. The reported comparison is for combined mineral N. |

## Limits And Additional Notes

- Both soil assays were made at the endpoint. No initial soil-density or mineral-N measurements are reported for these comparisons.
- All 68 plots were in a single exclosure. The four unmanipulated reference plots formed a separate treatment. The reported contrasts compare factorial groups with and without the respective factor.
- The paper reports degrees of freedom for the mineral-N contrast but gives no analyzed sample count for each marginal group. It gives no separate endpoint concentrations for ammonium and nitrate, mineralization rates or nitrogen flux.
- The artificial hoof and urea exposures represent individual components of grazing. Actual grazing in the adjacent paddock and the vegetation surveys are separate from these soil measurements. Neither the experiment nor the resulting graph identifies source-attested taxa from this field site.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T081539Z-san-jose-grassland-trampling
kind: record
repository: CultureBotAI/HabitatMech
title: Topsoil bulk density after simulated trampling and mineral nitrogen after fertilization
  in a Uruguayan grassland
started_at: '2026-12-17T08:13:18.824465Z'
finished_at: '2026-12-17T08:15:39.603128Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original field material, randomized
    allocation, subsampling, depths, measured endpoints and their corresponding tests.
    The five predecessor files were independently compared with the cumulative record.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In one Uruguayan grassland exclosure, three years of simulated trampling
  increased bulk density in the upper 5 cm relative to untrampled plots. In the same
  factorial experiment, urea-fertilized plots had more mineral nitrogen in the upper
  10 cm than unfertilized plots. The authors sampled both soil outcomes at the end
  of the trial.
source:
  git_revision: a26aff8855764807560b16378ee27ad52dd615ee
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/grassland_soil.yaml
    sha256: 5866b2d27ec336547f4ef57b60b927cf131444ceb33a8c2103ffcab5bb73b82a
    role: target
  - path: reviews/structured/20261210T102156Z-grassland-soil-causal-audit/review.yaml
    sha256: b127d038a63a21c1dea140fb247e5df7d4b636545c6f64c52eacd6e7f098e2c9
    role: context
  - path: reviews/structured/20261215T152117Z-hengill-grassland-soil-carbon-stocks/review.yaml
    sha256: 5983982e1000b7fc06ca41185d0b869c564fd4b65d5c982374001d3aeeedb0ac
    role: context
targets:
- target_id: ENVO:00005750
  label: grassland soil
  path: data/habitats/terrestrial/grassland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: Authoritative study graph
scope:
  description: Surface soil in the San José natural grassland exclosure after three
    years of crossed field treatments.
  selection: The named owner covers soil found in grassland. Researchers directly
    sampled an Argiudoll in natural grassland in Uruguay. The field material is independent
    of the native source occurrences.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005750
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/grassland_soil.yaml
  locator: Native identity and source attestation
  summary: The named owner covers soil found in grassland. Researchers directly sampled
    an Argiudoll in natural grassland in Uruguay. The field material is independent
    of the native source occurrences.
  snapshot_sha256: 5866b2d27ec336547f4ef57b60b927cf131444ceb33a8c2103ffcab5bb73b82a
  accessed_at: '2026-12-17T08:15:39.603128Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/avsc.12250
  locator: Page 559, site and factorial assignment
  summary: In one natural grassland grazing exclosure on an Argiudoll in San José,
    Uruguay, researchers randomly assigned 68 plots to 16 factorial combinations plus
    an unmanipulated reference, four plots per treatment. The factorial design varied
    simulated hoof trampling, urea application, and the intensity and selectivity
    of defoliation.
  snapshot_sha256: 02b25ee2f40cd41eb15a3dadb30a8bba5e94e58cacfcceab152d340fcae65a68
  accessed_at: '2026-12-17T08:15:39.603128Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/avsc.12250
  locator: Page 559, Sampling procedure, soil bulk density contrast
  summary: After three years, mean bulk density in the upper 5 cm was 0.7198 g/cm³
    without simulated trampling and 0.7862 g/cm³ with it (9.2% higher, t₆₂ = −3.574,
    P < 0.01). Three cores from each plot were measured separately and averaged. These
    are simultaneous endpoint groups.
  snapshot_sha256: 02b25ee2f40cd41eb15a3dadb30a8bba5e94e58cacfcceab152d340fcae65a68
  accessed_at: '2026-12-17T08:15:39.603128Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/avsc.12250
  locator: Page 559, experimental design and N fertilization
  summary: Plots in the factorial experiment were independently assigned the presence
    or absence of urea fertilization crossed with trampling and defoliation. The authors
    used urea to represent the nitrogen input associated with urine deposition.
  snapshot_sha256: 02b25ee2f40cd41eb15a3dadb30a8bba5e94e58cacfcceab152d340fcae65a68
  accessed_at: '2026-12-17T08:15:39.603128Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/avsc.12250
  locator: Page 559, Sampling procedure, mineral N contrast
  summary: After three years the upper 10 cm contained 7.61 mg mineral N/kg soil without
    urea and 14.72 mg/kg with urea (93.4% higher, t₂₆ = −5.359, P < 0.001). Three
    subsamples per plot were taken for ammonium and nitrate assays. The reported comparison
    is for combined mineral N.
  snapshot_sha256: 02b25ee2f40cd41eb15a3dadb30a8bba5e94e58cacfcceab152d340fcae65a68
  accessed_at: '2026-12-17T08:15:39.603128Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/grassland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/san-jose-grassland-trampling/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/san-jose-grassland-trampling/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/san-jose-grassland-trampling/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Grassland soil bulk density under simulated trampling and mineral N under
    urea addition
  outcome: supported
  summary: In one natural grassland grazing exclosure on an Argiudoll in San José,
    Uruguay, researchers randomly assigned 68 plots to 16 factorial combinations plus
    an unmanipulated reference, four plots per treatment. The factorial design varied
    simulated hoof trampling, urea application, and the intensity and selectivity
    of defoliation. After three years, mean bulk density in the upper 5 cm was 0.7198
    g/cm³ without simulated trampling and 0.7862 g/cm³ with it (9.2% higher, t₆₂ =
    −3.574, P < 0.01). Three cores from each plot were measured separately and averaged.
    These are simultaneous endpoint groups. Plots in the factorial experiment were
    independently assigned the presence or absence of urea fertilization crossed with
    trampling and defoliation. The authors used urea to represent the nitrogen input
    associated with urine deposition. After three years the upper 10 cm contained
    7.61 mg mineral N/kg soil without urea and 14.72 mg/kg with urea (93.4% higher,
    t₂₆ = −5.359, P < 0.001). Three subsamples per plot were taken for ammonium and
    nitrate assays. The reported comparison is for combined mineral N.
  target_ids:
  - ENVO:00005750
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: san-jose-grassland-trampling
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A field factorial experiment measured separate soil responses to hoof pressure
    and urea
  description: In one natural grassland grazing exclosure on an Argiudoll in San José,
    Uruguay, researchers randomly assigned 68 plots to 16 factorial combinations plus
    an unmanipulated reference, four plots per treatment. The factorial design varied
    simulated hoof trampling, urea application, and the intensity and selectivity
    of defoliation. After three years, mean bulk density in the upper 5 cm was 0.7198
    g/cm³ without simulated trampling and 0.7862 g/cm³ with it (9.2% higher, t₆₂ =
    −3.574, P < 0.01). Three cores from each plot were measured separately and averaged.
    These are simultaneous endpoint groups. Plots in the factorial experiment were
    independently assigned the presence or absence of urea fertilization crossed with
    trampling and defoliation. The authors used urea to represent the nitrogen input
    associated with urine deposition. After three years the upper 10 cm contained
    7.61 mg mineral N/kg soil without urea and 14.72 mg/kg with urea (93.4% higher,
    t₂₆ = −5.359, P < 0.001). Three subsamples per plot were taken for ammonium and
    nitrate assays. The reported comparison is for combined mineral N.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005750
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the San José grassland field comparisons for upper-soil bulk density
    under simulated trampling and mineral nitrogen under urea addition.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the 16 factorial cells and separate reference, four assigned plots per
    treatment and the single exclosure.
  - Check the endpoint group means, analytical depth, units and test for each response.
  - Preserve both earlier graphs, the native source records and prior review history.
    Verify the forced single-owner canary and the committed evidence report.
  target_ids:
  - ENVO:00005750
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: Authoritative study graph
limitations:
- Both soil assays were made at the endpoint. No initial soil-density or mineral-N
  measurements are reported for these comparisons.
- All 68 plots were in a single exclosure. The four unmanipulated reference plots
  formed a separate treatment. The reported contrasts compare factorial groups with
  and without the respective factor.
- The paper reports degrees of freedom for the mineral-N contrast but gives no analyzed
  sample count for each marginal group. It gives no separate endpoint concentrations
  for ammonium and nitrate, mineralization rates or nitrogen flux.
- The artificial hoof and urea exposures represent individual components of grazing.
  Actual grazing in the adjacent paddock and the vegetation surveys are separate from
  these soil measurements. Neither the experiment nor the resulting graph identifies
  source-attested taxa from this field site.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T152117Z-hengill-grassland-soil-carbon-stocks
  relationship: The existing studies concern a drought-related carbon response and
    Hengill warming and carbon stocks. The San José factorial experiment directly
    tests different field exposures and outcomes.
```
