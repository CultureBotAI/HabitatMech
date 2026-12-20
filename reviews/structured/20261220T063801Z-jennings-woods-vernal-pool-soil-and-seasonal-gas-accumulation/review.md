# Seasonal methane and nitrous oxide accumulation in Jennings Woods vernal pool soil

- Review: 20261220T063801Z-jennings-woods-vernal-pool-soil-and-seasonal-gas-accumulation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T06:35:40.271497Z
- Finished UTC: 2026-12-20T06:38:01.930497Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil cores from ten seasonal forest pools in Ohio accumulated more methane in spring than in fall or winter. Methane accumulation covaried with soil mcrA abundance. An acetylene-block assay also detected a winter difference in nitrous oxide accumulation between bottomland and upland pools.

## Scope And Provenance

Seasonal carbon and nitrogen gas accumulation and the community methane-cycling marker in soil from ten Jennings Woods vernal pools.

Selection: The material was soil and litter from inside ten seasonal forest-pool basins in Ohio. Each of the two landscape positions contained five pools. This is an independently studied instance of the terrestrial GOLD pool-soil habitat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92beb0b96c07d3a08252332ac7b84af389a9778f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.30027d024a | data/habitats/terrestrial/vernal_pools.yaml | generated | vernal pool wetland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.30027d024a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.30027d024a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.30027d024a | The native validation passed. |

## Scientific And Domain Assessments

### How did soil-core methane and nitrous oxide accumulation vary with season and pool position, and how did the methane signal relate to community marker abundance?

evidence: supported. Targets: habitatmech:GOLD.30027d024a.

Soil cores from ten seasonal forest pools in Ohio accumulated more methane in spring than in fall or winter. Methane accumulation covaried with soil mcrA abundance. An acetylene-block assay also detected a winter difference in nitrous oxide accumulation between bottomland and upland pools.

## Findings

### F1: Vernal pool soil lacks the Jennings Woods seasonal gas and methane-marker comparisons

minor / open / confirmed; issue key: jennings-woods-vernal-pool-soil-and-seasonal-gas-accumulation.

Soil cores from ten seasonal forest pools in Ohio accumulated more methane in spring than in fall or winter. Methane accumulation covaried with soil mcrA abundance. An acetylene-block assay also detected a winter difference in nitrous oxide accumulation between bottomland and upland pools.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Jennings Woods seasonal intact-core gas assays and the regression against soil mcrA abundance.

- Preserve the previous six graphs and GOLD soil attestation.
- Check sampling within ten pools and separate numeric denominators by gas.
- Retain the scope of the seasonal model, marker association and conflicting methane scales.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/vernal_pools.yaml; Native identity and source attestation | supports | The material was soil and litter from inside ten seasonal forest-pool basins in Ohio. Each of the two landscape positions contained five pools. This is an independently studied instance of the terrestrial GOLD pool-soil habitat. |
| E2 | https://doi.org/10.1007/s13157-019-01225-z; Study site and Sample Collection and Processing, pp. 722–723. Statistical Analyses, pp. 723–724. | supports | At Jennings Woods, Ohio, five bottomland and five upland forest vernal pools each supplied five randomly sampled soil cores per visit. The approximately 7.62 cm cores included surface litter. The three visits covered spring and fall 2016 and winter 2017. The two landscape positions both supplied pool-floor material. The mixed model treated individual pools as random effects and accounted for repeated sampling within pools. |
| E3 | https://doi.org/10.1007/s13157-019-01225-z; Published Table S1, Methane emission column (150 core visits), and article Results, Fig. 1b, p. 724. Compare the abstract and the printed axis. | supports | One-hour headspace measurements in collected soil cores showed higher net methane accumulation in spring than in fall or winter (season P &lt; 0.0001). Fall and winter shared a significance group in Figure 1b. Table S1 gives 47, 41 and 48 numerical methane values in spring, fall and winter. Their means yield fall and winter values about 23% and 6% of spring. Neither landscape position (P = 0.22) nor its interaction with season (P = 0.50) was significant. The same acetylene-treated cores supplied both gases. The abstract, Results and plotted scale disagree on absolute methane rates, and Table S1 additionally includes a dry-mass denominator. |
| E4 | https://doi.org/10.1007/s13157-019-01225-z; Published Table S1, Denitrification column, and article Fig. 1a and Results p. 724, topographic comparisons within each season. | supports | Acetylene-blocked nitrous oxide accumulation indexed denitrification potential in the collected soil. Season and landscape position interacted (P = 0.01). Bottomland cores accumulated more nitrous oxide than upland cores in winter (P = 0.01), with no detected between-position difference in spring or fall. Table S1 gives 50, 41 and 48 numerical values for spring, fall and winter, respectively. The assay measured nitrous oxide without measuring dinitrogen or field nitrogen loss. |
| E5 | https://doi.org/10.1007/s13157-019-01225-z; Table 3 and Results on pp. 726–727, with DNA subsampling on p. 723. Figure 2 reports copies per gram dry mass. | supports | A soil DNA marker for the alpha subunit of methyl-coenzyme M reductase (mcrA) was positively associated with methane accumulation. The authors sampled three cores per pool and season for markers. In the model including log organic matter and log soil pH, the coefficient for log mcrA copy abundance was 0.50 (P &lt; 0.0001; model R² = 0.36). Gene copies index the standing community marker pool. The regression cannot separate methane production, consumption and release or establish that changes in the marker caused the seasonal gas differences. |

## Limits And Additional Notes

- One study forest contributed ten pools, visited three times. Field collections were compared at prevailing air temperatures in closed cores; season, water status and temperature varied together. The two gases measure short net accumulation under assay conditions. No isotope tracing, direct dinitrogen measurement or partition of methanogenesis, methane oxidation and physical release was available.
- The paper presents incompatible methane scales. Spring pooled Table S1 gives 0.002104 in its printed µg CH₄ per gram dry weight per square metre per hour, whereas Results print 0.0002103 by area and time; the Figure 1b scale differs again. The graph therefore uses scale-independent seasonal comparisons. Within-season Table S1 counts reflect available core observations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T063801Z-jennings-woods-vernal-pool-soil-and-seasonal-gas-accumulation
kind: record
repository: CultureBotAI/HabitatMech
title: Seasonal methane and nitrous oxide accumulation in Jennings Woods vernal pool
  soil
started_at: '2026-12-20T06:35:40.271497Z'
finished_at: '2026-12-20T06:38:01.930497Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent readers checked the published figure, primary Results
    and core-level gas observations in Table S1.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil cores from ten seasonal forest pools in Ohio accumulated more methane
  in spring than in fall or winter. Methane accumulation covaried with soil mcrA abundance.
  An acetylene-block assay also detected a winter difference in nitrous oxide accumulation
  between bottomland and upland pools.
source:
  git_revision: 92beb0b96c07d3a08252332ac7b84af389a9778f
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/vernal_pools.yaml
    sha256: 9d0a7914505bc3f5a3ae25fb3ad93dbe7d86d42f7027b7959c6e78ede1136f5b
    role: target
  - path: reviews/structured/20261218T210910Z-maine-vernal-pool-soil-nutrients-and-enzyme-activity/review.yaml
    sha256: 9d56998b6714ec1f677767a1627c7843eaf1d49f557dddf490332100f28fe9a2
    role: context
targets:
- target_id: habitatmech:GOLD.30027d024a
  label: vernal pool wetland soil
  path: data/habitats/terrestrial/vernal_pools.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vernal_pools.yaml
    role: Authoritative study graph
scope:
  description: Seasonal carbon and nitrogen gas accumulation and the community methane-cycling
    marker in soil from ten Jennings Woods vernal pools.
  selection: The material was soil and litter from inside ten seasonal forest-pool
    basins in Ohio. Each of the two landscape positions contained five pools. This
    is an independently studied instance of the terrestrial GOLD pool-soil habitat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.30027d024a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vernal_pools.yaml
  locator: Native identity and source attestation
  summary: The material was soil and litter from inside ten seasonal forest-pool basins
    in Ohio. Each of the two landscape positions contained five pools. This is an
    independently studied instance of the terrestrial GOLD pool-soil habitat.
  snapshot_sha256: 9d0a7914505bc3f5a3ae25fb3ad93dbe7d86d42f7027b7959c6e78ede1136f5b
  accessed_at: '2026-12-20T06:38:01.930497Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s13157-019-01225-z
  locator: Study site and Sample Collection and Processing, pp. 722–723. Statistical
    Analyses, pp. 723–724.
  summary: At Jennings Woods, Ohio, five bottomland and five upland forest vernal
    pools each supplied five randomly sampled soil cores per visit. The approximately
    7.62 cm cores included surface litter. The three visits covered spring and fall
    2016 and winter 2017. The two landscape positions both supplied pool-floor material.
    The mixed model treated individual pools as random effects and accounted for repeated
    sampling within pools.
  snapshot_sha256: 00a4551dc8fab30b487444f89243a991cdbe7a4ee60985eb532c796f03b70e42
  accessed_at: '2026-12-20T06:38:01.930497Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s13157-019-01225-z
  locator: Published Table S1, Methane emission column (150 core visits), and article
    Results, Fig. 1b, p. 724. Compare the abstract and the printed axis.
  summary: One-hour headspace measurements in collected soil cores showed higher net
    methane accumulation in spring than in fall or winter (season P < 0.0001). Fall
    and winter shared a significance group in Figure 1b. Table S1 gives 47, 41 and
    48 numerical methane values in spring, fall and winter. Their means yield fall
    and winter values about 23% and 6% of spring. Neither landscape position (P =
    0.22) nor its interaction with season (P = 0.50) was significant. The same acetylene-treated
    cores supplied both gases. The abstract, Results and plotted scale disagree on
    absolute methane rates, and Table S1 additionally includes a dry-mass denominator.
  snapshot_sha256: 9d0273730dd0ec9ffa0bc4cd17cb68586f6a864851a8b4a869956e6b84a829e1
  accessed_at: '2026-12-20T06:38:01.930497Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s13157-019-01225-z
  locator: Published Table S1, Denitrification column, and article Fig. 1a and Results
    p. 724, topographic comparisons within each season.
  summary: Acetylene-blocked nitrous oxide accumulation indexed denitrification potential
    in the collected soil. Season and landscape position interacted (P = 0.01). Bottomland
    cores accumulated more nitrous oxide than upland cores in winter (P = 0.01), with
    no detected between-position difference in spring or fall. Table S1 gives 50,
    41 and 48 numerical values for spring, fall and winter, respectively. The assay
    measured nitrous oxide without measuring dinitrogen or field nitrogen loss.
  snapshot_sha256: 9d0273730dd0ec9ffa0bc4cd17cb68586f6a864851a8b4a869956e6b84a829e1
  accessed_at: '2026-12-20T06:38:01.930497Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s13157-019-01225-z
  locator: Table 3 and Results on pp. 726–727, with DNA subsampling on p. 723. Figure
    2 reports copies per gram dry mass.
  summary: A soil DNA marker for the alpha subunit of methyl-coenzyme M reductase
    (mcrA) was positively associated with methane accumulation. The authors sampled
    three cores per pool and season for markers. In the model including log organic
    matter and log soil pH, the coefficient for log mcrA copy abundance was 0.50 (P
    < 0.0001; model R² = 0.36). Gene copies index the standing community marker pool.
    The regression cannot separate methane production, consumption and release or
    establish that changes in the marker caused the seasonal gas differences.
  snapshot_sha256: 00a4551dc8fab30b487444f89243a991cdbe7a4ee60985eb532c796f03b70e42
  accessed_at: '2026-12-20T06:38:01.930497Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/vernal_pools.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/jennings-woods-vernal-pool-soil-and-seasonal-gas-accumulation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/jennings-woods-vernal-pool-soil-and-seasonal-gas-accumulation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/jennings-woods-vernal-pool-soil-and-seasonal-gas-accumulation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did soil-core methane and nitrous oxide accumulation vary with season
    and pool position, and how did the methane signal relate to community marker abundance?
  outcome: supported
  summary: Soil cores from ten seasonal forest pools in Ohio accumulated more methane
    in spring than in fall or winter. Methane accumulation covaried with soil mcrA
    abundance. An acetylene-block assay also detected a winter difference in nitrous
    oxide accumulation between bottomland and upland pools.
  target_ids:
  - habitatmech:GOLD.30027d024a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: jennings-woods-vernal-pool-soil-and-seasonal-gas-accumulation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Vernal pool soil lacks the Jennings Woods seasonal gas and methane-marker
    comparisons
  description: Soil cores from ten seasonal forest pools in Ohio accumulated more
    methane in spring than in fall or winter. Methane accumulation covaried with soil
    mcrA abundance. An acetylene-block assay also detected a winter difference in
    nitrous oxide accumulation between bottomland and upland pools.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.30027d024a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vernal_pools.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Jennings Woods seasonal intact-core gas assays and the regression
    against soil mcrA abundance.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the previous six graphs and GOLD soil attestation.
  - Check sampling within ten pools and separate numeric denominators by gas.
  - Retain the scope of the seasonal model, marker association and conflicting methane
    scales.
  target_ids:
  - habitatmech:GOLD.30027d024a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vernal_pools.yaml
    role: Authoritative study graph
limitations:
- One study forest contributed ten pools, visited three times. Field collections were
  compared at prevailing air temperatures in closed cores; season, water status and
  temperature varied together. The two gases measure short net accumulation under
  assay conditions. No isotope tracing, direct dinitrogen measurement or partition
  of methanogenesis, methane oxidation and physical release was available.
- The paper presents incompatible methane scales. Spring pooled Table S1 gives 0.002104
  in its printed µg CH₄ per gram dry weight per square metre per hour, whereas Results
  print 0.0002103 by area and time; the Figure 1b scale differs again. The graph therefore
  uses scale-independent seasonal comparisons. Within-season Table S1 counts reflect
  available core observations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T210910Z-maine-vernal-pool-soil-nutrients-and-enzyme-activity
  relationship: follows_up
```
