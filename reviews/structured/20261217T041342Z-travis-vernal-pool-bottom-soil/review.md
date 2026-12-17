# Review vernal-pool basin soil carbon after restoration at Travis

- Review: 20261217T041342Z-travis-vernal-pool-bottom-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T04:10:54.599226Z
- Finished UTC: 2026-12-17T04:13:42.844136Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

About twelve years after basin excavation, soil from the created vernal pools had a lower carbon-to-nitrogen ratio and lower microbial biomass carbon than the native-dominated natural reference pools.

## Scope And Provenance

Assess the measured field contrasts in soil from natural and created vernal pools in one California meadow.

Selection: The frozen GOLD source denotes soil in the basin of a seasonal vernal pool. The selected California field observations measure bulk soil collected in the bottoms of such basins at Travis Air Force Base, Solano County.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dd27515ff6045211e2507131adaf36972ec3e215.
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

### Bottom-soil microbial biomass carbon and elemental C:N at Travis Air Force Base

evidence: supported. Targets: habitatmech:GOLD.30027d024a.

In one 15-ha meadow, the authors compared 24 pools. The created pools had been excavated by removing about 20 cm of topsoil in 1999 and seeded. By the sampling date they were dominated by invasive grasses. The natural pools included invaded and native-dominated reference sites. In April 2011 one 125-cm³ sample was collected from each pool bottom, transition and edge. The Methods assign microbial biomass sampling to the pool bottoms. The published data provide complete bottom-labelled values for the created and native-dominated reference pools. In the three classes, created, naturally invaded and naturally native-dominated reference, the respective mean bottom-soil C:N mass ratios were 10.37, 11.88, 11.40, calculated from the original soil archive. Figure 4A and the published mixed model combine all three sampling positions. The Results report ratios of 10.7, 11.8 and 11.7 in the same order, with lower C:N in the created pools (F₂,₆₈ = 11.9, P &lt; 0.001). The study gives no separate significance test for the bottom-only ratios. For eight created pool bottoms and seven native-dominated natural reference pool bottoms, mean microbial biomass carbon was 4.983 and 6.717 mg C/g dry soil, respectively, calculated from individual observations in the archive. Both classes have one recorded value per sampled bottom. The published three-class comparison gave F₂,₂₁ = 4.6, P = 0.02. Figure 4B shows the 95% interval for created pools below the natural reference, with the interval for naturally invaded pools including zero. The three zones were nested in each pool. The created group combined excavation and seeding history with later vegetation change. The site lacked a native-dominated created group and pre-excavation soil measurements. Carbon mineralization, change through time and an isolated effect of vegetation invasion cannot be derived from these field contrasts. The file contains 73 rows for 24 identifiers, including two invaded pool-63 transition entries and two differently classified pool-52 edge entries. The Methods describe 72 field samples. The Methods describe all 24 biomass samples as pool bottoms. The archive places one invaded pool-52 biomass value at the edge and leaves its bottom biomass value empty. Neither affected row belongs to the new two-class bottom comparison. The authors describe a log transformation. For all 24 biomass values in the archive, a one-way model gives F₂,₂₁ = 5.316, P = 0.0135 on the log scale and F₂,₂₁ = 4.655, P = 0.0212 on the original scale. The graph identifies the overall test as reported and leaves the numerical biomass comparison limited to clearly labelled bottom samples.

## Findings

### F1: Field pool restoration history and vernal-pool basin soil carbon are unrepresented

minor / open / confirmed; issue key: travis-vernal-pool-bottom-soil.

The frozen GOLD source denotes soil in the basin of a seasonal vernal pool. The selected California field observations measure bulk soil collected in the bottoms of such basins at Travis Air Force Base, Solano County. The published Oregon soil perching and redox study is present in the prior overlay. Its original completeness finding is open in the saved review. The earlier source-note finding is resolved, and the existing nitrate microcosm graph remains an independent study.

## Recommended Actions And Acceptance Checks

### ACT1

Add the April 2011 comparison of created and natural vernal-pool basin soil carbon at Travis Air Force Base, based on the measured field soil and original data (PMID:34804465).

- Preserve both prior graphs and all existing identity and review history.
- Verify the pool bottom as the sampled soil compartment and distinguish all-zone statistical tests.
- Recompute bottom-only C:N and microbial biomass carbon from individual pool data.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.30027d024a; Frozen vernal-pool wetland soil identity, source context and prior graphs. | supports | The frozen GOLD source denotes soil in the basin of a seasonal vernal pool. The selected California field observations measure bulk soil collected in the bottoms of such basins at Travis Air Force Base, Solano County. |
| E2 | https://doi.org/10.1093/aobpla/plab042; Study site, soil sampling, Results and Figure 4. | supports | In one 15-ha meadow, the authors compared 24 pools. The created pools had been excavated by removing about 20 cm of topsoil in 1999 and seeded. By the sampling date they were dominated by invasive grasses. The natural pools included invaded and native-dominated reference sites. In April 2011 one 125-cm³ sample was collected from each pool bottom, transition and edge. The Methods assign microbial biomass sampling to the pool bottoms. The published data provide complete bottom-labelled values for the created and native-dominated reference pools. In the three classes, created, naturally invaded and naturally native-dominated reference, the respective mean bottom-soil C:N mass ratios were 10.37, 11.88, 11.40, calculated from the original soil archive. Figure 4A and the published mixed model combine all three sampling positions. The Results report ratios of 10.7, 11.8 and 11.7 in the same order, with lower C:N in the created pools (F₂,₆₈ = 11.9, P &lt; 0.001). The study gives no separate significance test for the bottom-only ratios. For eight created pool bottoms and seven native-dominated natural reference pool bottoms, mean microbial biomass carbon was 4.983 and 6.717 mg C/g dry soil, respectively, calculated from individual observations in the archive. Both classes have one recorded value per sampled bottom. The published three-class comparison gave F₂,₂₁ = 4.6, P = 0.02. Figure 4B shows the 95% interval for created pools below the natural reference, with the interval for naturally invaded pools including zero. |
| E3 | https://doi.org/10.5061/dryad.d2547d80g; Investigator soil data, ChurchillFaist_SoilMetrics.csv. Only pool bottoms selected for the new compartment means. | supports | In the three classes, created, naturally invaded and naturally native-dominated reference, the respective mean bottom-soil C:N mass ratios were 10.37, 11.88, 11.40, calculated from the original soil archive. Figure 4A and the published mixed model combine all three sampling positions. The Results report ratios of 10.7, 11.8 and 11.7 in the same order, with lower C:N in the created pools (F₂,₆₈ = 11.9, P &lt; 0.001). The study gives no separate significance test for the bottom-only ratios. For eight created pool bottoms and seven native-dominated natural reference pool bottoms, mean microbial biomass carbon was 4.983 and 6.717 mg C/g dry soil, respectively, calculated from individual observations in the archive. Both classes have one recorded value per sampled bottom. The published three-class comparison gave F₂,₂₁ = 4.6, P = 0.02. Figure 4B shows the 95% interval for created pools below the natural reference, with the interval for naturally invaded pools including zero. |
| E4 | habitatmech:GOLD.30027d024a; Existing Oregon vernal pool soil review and source history. | supports | The published Oregon soil perching and redox study is present in the prior overlay. Its original completeness finding is open in the saved review. The earlier source-note finding is resolved, and the existing nitrate microcosm graph remains an independent study. |

## Limits And Additional Notes

- The three zones were nested in each pool. The created group combined excavation and seeding history with later vegetation change. The site lacked a native-dominated created group and pre-excavation soil measurements. Carbon mineralization, change through time and an isolated effect of vegetation invasion cannot be derived from these field contrasts. The file contains 73 rows for 24 identifiers, including two invaded pool-63 transition entries and two differently classified pool-52 edge entries. The Methods describe 72 field samples. The Methods describe all 24 biomass samples as pool bottoms. The archive places one invaded pool-52 biomass value at the edge and leaves its bottom biomass value empty. Neither affected row belongs to the new two-class bottom comparison. The authors describe a log transformation. For all 24 biomass values in the archive, a one-way model gives F₂,₂₁ = 5.316, P = 0.0135 on the log scale and F₂,₂₁ = 4.655, P = 0.0212 on the original scale. The graph identifies the overall test as reported and leaves the numerical biomass comparison limited to clearly labelled bottom samples.
- The published Oregon soil perching and redox study is present in the prior overlay. Its original completeness finding is open in the saved review. The earlier source-note finding is resolved, and the existing nitrate microcosm graph remains an independent study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T041342Z-travis-vernal-pool-bottom-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Review vernal-pool basin soil carbon after restoration at Travis
started_at: '2026-12-17T04:10:54.599226Z'
finished_at: '2026-12-17T04:13:42.844136Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the investigators’ soil data with the Methods,
    Results and Figure 4. A second reader checked which soil zones supplied the published
    analyses.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: About twelve years after basin excavation, soil from the created vernal pools
  had a lower carbon-to-nitrogen ratio and lower microbial biomass carbon than the
  native-dominated natural reference pools.
source:
  git_revision: dd27515ff6045211e2507131adaf36972ec3e215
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
  - path: data/habitats/terrestrial/vernal_pools.yaml
    sha256: 7d45d3f5e35a2790fc8f0a032d69687f20905cea5d73f9d924905eb85e8a930b
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261210T222525Z-vernal-pool-soil-applied-nitrate/review.yaml
    sha256: 3cf30a7aa59d47ad4beb2601d938988805a5c28cdf6b6f7ff33ae5012cfabe45
    role: context
  - path: reviews/structured/20261216T005504Z-oregon-vernal-pool-soil-hydrology/review.yaml
    sha256: 43a8adaa631732d63f5ff3de2705965b9137a6ca566df60538b4e4025f542c97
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
  description: Assess the measured field contrasts in soil from natural and created
    vernal pools in one California meadow.
  selection: The frozen GOLD source denotes soil in the basin of a seasonal vernal
    pool. The selected California field observations measure bulk soil collected in
    the bottoms of such basins at Travis Air Force Base, Solano County.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.30027d024a
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.30027d024a
  locator: Frozen vernal-pool wetland soil identity, source context and prior graphs.
  summary: The frozen GOLD source denotes soil in the basin of a seasonal vernal pool.
    The selected California field observations measure bulk soil collected in the
    bottoms of such basins at Travis Air Force Base, Solano County.
  snapshot_sha256: 7d45d3f5e35a2790fc8f0a032d69687f20905cea5d73f9d924905eb85e8a930b
  accessed_at: '2026-12-17T04:13:42.844136Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/aobpla/plab042
  locator: Study site, soil sampling, Results and Figure 4.
  summary: In one 15-ha meadow, the authors compared 24 pools. The created pools had
    been excavated by removing about 20 cm of topsoil in 1999 and seeded. By the sampling
    date they were dominated by invasive grasses. The natural pools included invaded
    and native-dominated reference sites. In April 2011 one 125-cm³ sample was collected
    from each pool bottom, transition and edge. The Methods assign microbial biomass
    sampling to the pool bottoms. The published data provide complete bottom-labelled
    values for the created and native-dominated reference pools. In the three classes,
    created, naturally invaded and naturally native-dominated reference, the respective
    mean bottom-soil C:N mass ratios were 10.37, 11.88, 11.40, calculated from the
    original soil archive. Figure 4A and the published mixed model combine all three
    sampling positions. The Results report ratios of 10.7, 11.8 and 11.7 in the same
    order, with lower C:N in the created pools (F₂,₆₈ = 11.9, P < 0.001). The study
    gives no separate significance test for the bottom-only ratios. For eight created
    pool bottoms and seven native-dominated natural reference pool bottoms, mean microbial
    biomass carbon was 4.983 and 6.717 mg C/g dry soil, respectively, calculated from
    individual observations in the archive. Both classes have one recorded value per
    sampled bottom. The published three-class comparison gave F₂,₂₁ = 4.6, P = 0.02.
    Figure 4B shows the 95% interval for created pools below the natural reference,
    with the interval for naturally invaded pools including zero.
  snapshot_sha256: 16983c4ec5179aff4f957cc094d902672854ab42139c8944e54729bc165e6685
  accessed_at: '2026-12-17T04:13:42.844136Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5061/dryad.d2547d80g
  locator: Investigator soil data, ChurchillFaist_SoilMetrics.csv. Only pool bottoms
    selected for the new compartment means.
  summary: In the three classes, created, naturally invaded and naturally native-dominated
    reference, the respective mean bottom-soil C:N mass ratios were 10.37, 11.88,
    11.40, calculated from the original soil archive. Figure 4A and the published
    mixed model combine all three sampling positions. The Results report ratios of
    10.7, 11.8 and 11.7 in the same order, with lower C:N in the created pools (F₂,₆₈
    = 11.9, P < 0.001). The study gives no separate significance test for the bottom-only
    ratios. For eight created pool bottoms and seven native-dominated natural reference
    pool bottoms, mean microbial biomass carbon was 4.983 and 6.717 mg C/g dry soil,
    respectively, calculated from individual observations in the archive. Both classes
    have one recorded value per sampled bottom. The published three-class comparison
    gave F₂,₂₁ = 4.6, P = 0.02. Figure 4B shows the 95% interval for created pools
    below the natural reference, with the interval for naturally invaded pools including
    zero.
  snapshot_sha256: 463c7be5b6672296cb999ecc53948051d0c1232701430f306686d80f52aae122
  accessed_at: '2026-12-17T04:13:42.844136Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: habitatmech:GOLD.30027d024a
  locator: Existing Oregon vernal pool soil review and source history.
  summary: The published Oregon soil perching and redox study is present in the prior
    overlay. Its original completeness finding is open in the saved review. The earlier
    source-note finding is resolved, and the existing nitrate microcosm graph remains
    an independent study.
  snapshot_sha256: 43a8adaa631732d63f5ff3de2705965b9137a6ca566df60538b4e4025f542c97
  accessed_at: '2026-12-17T04:13:42.844136Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/travis-vernal-pool-bottom-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.30027d024a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/travis-vernal-pool-bottom-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/travis-vernal-pool-bottom-soil/projected.tsv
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
  topic: Bottom-soil microbial biomass carbon and elemental C:N at Travis Air Force
    Base
  outcome: supported
  summary: In one 15-ha meadow, the authors compared 24 pools. The created pools had
    been excavated by removing about 20 cm of topsoil in 1999 and seeded. By the sampling
    date they were dominated by invasive grasses. The natural pools included invaded
    and native-dominated reference sites. In April 2011 one 125-cm³ sample was collected
    from each pool bottom, transition and edge. The Methods assign microbial biomass
    sampling to the pool bottoms. The published data provide complete bottom-labelled
    values for the created and native-dominated reference pools. In the three classes,
    created, naturally invaded and naturally native-dominated reference, the respective
    mean bottom-soil C:N mass ratios were 10.37, 11.88, 11.40, calculated from the
    original soil archive. Figure 4A and the published mixed model combine all three
    sampling positions. The Results report ratios of 10.7, 11.8 and 11.7 in the same
    order, with lower C:N in the created pools (F₂,₆₈ = 11.9, P < 0.001). The study
    gives no separate significance test for the bottom-only ratios. For eight created
    pool bottoms and seven native-dominated natural reference pool bottoms, mean microbial
    biomass carbon was 4.983 and 6.717 mg C/g dry soil, respectively, calculated from
    individual observations in the archive. Both classes have one recorded value per
    sampled bottom. The published three-class comparison gave F₂,₂₁ = 4.6, P = 0.02.
    Figure 4B shows the 95% interval for created pools below the natural reference,
    with the interval for naturally invaded pools including zero. The three zones
    were nested in each pool. The created group combined excavation and seeding history
    with later vegetation change. The site lacked a native-dominated created group
    and pre-excavation soil measurements. Carbon mineralization, change through time
    and an isolated effect of vegetation invasion cannot be derived from these field
    contrasts. The file contains 73 rows for 24 identifiers, including two invaded
    pool-63 transition entries and two differently classified pool-52 edge entries.
    The Methods describe 72 field samples. The Methods describe all 24 biomass samples
    as pool bottoms. The archive places one invaded pool-52 biomass value at the edge
    and leaves its bottom biomass value empty. Neither affected row belongs to the
    new two-class bottom comparison. The authors describe a log transformation. For
    all 24 biomass values in the archive, a one-way model gives F₂,₂₁ = 5.316, P =
    0.0135 on the log scale and F₂,₂₁ = 4.655, P = 0.0212 on the original scale. The
    graph identifies the overall test as reported and leaves the numerical biomass
    comparison limited to clearly labelled bottom samples.
  target_ids:
  - habitatmech:GOLD.30027d024a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: travis-vernal-pool-bottom-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field pool restoration history and vernal-pool basin soil carbon are unrepresented
  description: The frozen GOLD source denotes soil in the basin of a seasonal vernal
    pool. The selected California field observations measure bulk soil collected in
    the bottoms of such basins at Travis Air Force Base, Solano County. The published
    Oregon soil perching and redox study is present in the prior overlay. Its original
    completeness finding is open in the saved review. The earlier source-note finding
    is resolved, and the existing nitrate microcosm graph remains an independent study.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.30027d024a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vernal_pools.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the April 2011 comparison of created and natural vernal-pool basin
    soil carbon at Travis Air Force Base, based on the measured field soil and original
    data (PMID:34804465).
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both prior graphs and all existing identity and review history.
  - Verify the pool bottom as the sampled soil compartment and distinguish all-zone
    statistical tests.
  - Recompute bottom-only C:N and microbial biomass carbon from individual pool data.
  target_ids:
  - habitatmech:GOLD.30027d024a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vernal_pools.yaml
    role: Authoritative study graph
limitations:
- The three zones were nested in each pool. The created group combined excavation
  and seeding history with later vegetation change. The site lacked a native-dominated
  created group and pre-excavation soil measurements. Carbon mineralization, change
  through time and an isolated effect of vegetation invasion cannot be derived from
  these field contrasts. The file contains 73 rows for 24 identifiers, including two
  invaded pool-63 transition entries and two differently classified pool-52 edge entries.
  The Methods describe 72 field samples. The Methods describe all 24 biomass samples
  as pool bottoms. The archive places one invaded pool-52 biomass value at the edge
  and leaves its bottom biomass value empty. Neither affected row belongs to the new
  two-class bottom comparison. The authors describe a log transformation. For all
  24 biomass values in the archive, a one-way model gives F₂,₂₁ = 5.316, P = 0.0135
  on the log scale and F₂,₂₁ = 4.655, P = 0.0212 on the original scale. The graph
  identifies the overall test as reported and leaves the numerical biomass comparison
  limited to clearly labelled bottom samples.
- The published Oregon soil perching and redox study is present in the prior overlay.
  Its original completeness finding is open in the saved review. The earlier source-note
  finding is resolved, and the existing nitrate microcosm graph remains an independent
  study.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T005504Z-oregon-vernal-pool-soil-hydrology
  relationship: The published Oregon soil perching and redox study is present in the
    prior overlay. Its original completeness finding is open in the saved review.
    The earlier source-note finding is resolved, and the existing nitrate microcosm
    graph remains an independent study.
```
