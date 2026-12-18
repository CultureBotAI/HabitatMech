# Review alpine soil lipid and ammonium measurements around snowmelt at Hohe Mut

- Review: 20261218T070301Z-hohe-mut-alpine-field-soil-lipids-and-ammonium
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T07:01:05.786825Z
- Finished UTC: 2026-12-18T07:03:01.367045Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The sums of the 16 archived phospholipid fatty acids averaged 62.38, 52.57 and 54.11 nmol per g dry soil on 28 March for removal, control and addition, respectively. On 1 June the means were 25.90, 26.18 and 56.51. On 8 July they were 5.53, 6.99 and 7.34. The authors report an 88% decline in total lipid abundance from late winter to summer across the experiment. The lipid pool is a proxy for microbial biomass. The group means describe the same five plots per arm at successive visits. Mean KCl-extractable ammonium-N on 1 June was 0.0539, 0.3483 and 0.4924 mg N per g dry soil under snow removal, control and addition, respectively. On 8 June the corresponding means were 0.0160, 0.0327 and 0.1287. The archive records µg N per g dry soil. Figure 4b marks the decrease from the removal plots’ own winter mean to 1 June. It supplies no significant within-date removal versus control contrast for that date.

## Scope And Provenance

At Hohe Mut, Austria (2,650 m), Broadbent and colleagues randomly assigned fifteen 5 m × 5 m plots on one alpine grassland to snow removal, undisturbed snow or snow addition, five per arm. At six visits from 28 March to 8 July 2017 they pooled five soil cores from each plot. The target depth was 7 cm, with shallower sampling in frozen soil. The plots were the field replicates and were sampled repeatedly.

Selection: Both frozen GOLD alpine soil paths support the native alpine-soil identity. The field study sampled shallow grassland soil at 2,650 m near Obergurgl, Austria.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3159b45c7bd4541472ee788298503b52e25124f3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005741 | data/habitats/terrestrial/alpine_soil.yaml | generated | alpine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005741 | The native validation passed. |
| overlay | passed | True | ENVO:00005741 | The native validation passed. |
| strict | passed | True | ENVO:00005741 | The native validation passed. |

## Scientific And Domain Assessments

### Assigned snow treatments and their measured alpine-soil response across a seasonal snowmelt gradient

graph: concern. Targets: ENVO:00005741.

On 1 June, longer elapsed time relative to plot melt-out was associated with lower soil fungal lipid concentrations across 15 plots (Figure 5a, R² = 0.68, P &lt; 0.01). Mean C18:2ω6,9 concentrations under removal, control and addition were 0.2693, 0.5056 and 1.1728 nmol per g dry soil. Figure 1a assigns these treatment groups b, ab and a, respectively. Only removal and addition differed in that within-date comparison. The sum of eleven bacterial lipid markers averaged 16.29, 15.16 and 32.44 nmol per g dry soil under removal, control and addition on 1 June. Across the 15 plots, the log-transformed marker sum fell with elapsed time relative to melt-out (Figure 5b, R² = 0.49, P &lt; 0.01). Figure 1b marks no within-date pairwise treatment difference on 1 June. On 1 June, log-transformed extractable ammonium-N decreased with elapsed time relative to melt-out across 15 plots (Figure 5e, reported R² = 0.40, P = 0.02). The archived plot values give R² ≈ 0.395. This regression across measured melt-out dates has a different comparator from the within-treatment winter contrast in Figure 4b.

## Findings

### F1: The graph treats a lipid marker pool as a biological process and conflates treatment comparisons with seasonal and melt-date tests

minor / open / confirmed; issue key: hohe-mut-alpine-field-soil-lipids-and-ammonium.

The graph asserts earlier biomass and ammonium declines relative to the control. The dataset provides sums of lipid markers and KCl-extractable ammonium. Figure 4b tests the 1 June ammonium change against the removal arm’s own winter mean, while Figure 5 regresses June values on measured plot melt dates. The treatment groups and the sampled soil pools require distinct interpretations.

## Recommended Actions And Acceptance Checks

### ACT1

Record the plot-level field treatment, measured lipid and ammonium concentrations, seasonal comparisons and June associations with observed snowmelt timing.

- Check both frozen alpine-soil paths, plot replication, pooling and timing.
- Recompute concentrations and melt dates from the original field archive.
- Verify within-date treatment, within-arm winter and continuous melt-date tests separately, preserving all three other studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1038/s41396-021-00922-0; Field design, soil sampling and Figure 1a/b | supports | At Hohe Mut, Austria (2,650 m), Broadbent and colleagues randomly assigned fifteen 5 m × 5 m plots on one alpine grassland to snow removal, undisturbed snow or snow addition, five per arm. At six visits from 28 March to 8 July 2017 they pooled five soil cores from each plot. The target depth was 7 cm, with shallower sampling in frozen soil. The plots were the field replicates and were sampled repeatedly. On 1 June, longer elapsed time relative to plot melt-out was associated with lower soil fungal lipid concentrations across 15 plots (Figure 5a, R² = 0.68, P &lt; 0.01). Mean C18:2ω6,9 concentrations under removal, control and addition were 0.2693, 0.5056 and 1.1728 nmol per g dry soil. Figure 1a assigns these treatment groups b, ab and a, respectively. Only removal and addition differed in that within-date comparison. |
| E2 | DOI:10.1038/s41396-021-00922-0; Figures 4b and 5a/b/e, June 1 field comparisons | supports | Mean KCl-extractable ammonium-N on 1 June was 0.0539, 0.3483 and 0.4924 mg N per g dry soil under snow removal, control and addition, respectively. On 8 June the corresponding means were 0.0160, 0.0327 and 0.1287. The archive records µg N per g dry soil. Figure 4b marks the decrease from the removal plots’ own winter mean to 1 June. It supplies no significant within-date removal versus control contrast for that date. On 1 June, log-transformed extractable ammonium-N decreased with elapsed time relative to melt-out across 15 plots (Figure 5e, reported R² = 0.40, P = 0.02). The archived plot values give R² ≈ 0.395. This regression across measured melt-out dates has a different comparator from the within-treatment winter contrast in Figure 4b. |
| E3 | DOI:10.5285/255320dd-38ae-4a07-93bb-4f90439309f8; Snow_cover_HM_soil_env_data.csv, six dates, plot identity, snow, days, individual lipid and NH4 fields | supports | The plot melt-out dates place snow removal 2.8 days earlier on average than the untreated controls and 9.8 days earlier than snow addition. On 1 June the three groups averaged +2.8, 0.0 and −7.0 days relative to melt-out, counting days after melt as positive. The authors counted four of five removal plots as having melted by this date. The archive classifies three as melted, one as snow on melt-out day and one as snow four days before melt-out. All five addition plots still had snow. The sums of the 16 archived phospholipid fatty acids averaged 62.38, 52.57 and 54.11 nmol per g dry soil on 28 March for removal, control and addition, respectively. On 1 June the means were 25.90, 26.18 and 56.51. On 8 July they were 5.53, 6.99 and 7.34. The authors report an 88% decline in total lipid abundance from late winter to summer across the experiment. The lipid pool is a proxy for microbial biomass. The group means describe the same five plots per arm at successive visits. |
| E4 | DOI:10.5285/255320dd-38ae-4a07-93bb-4f90439309f8; Study data guide, sampling design, lipid measurements, marker assignments and environmental variable units | supports | The sum of eleven bacterial lipid markers averaged 16.29, 15.16 and 32.44 nmol per g dry soil under removal, control and addition on 1 June. Across the 15 plots, the log-transformed marker sum fell with elapsed time relative to melt-out (Figure 5b, R² = 0.49, P &lt; 0.01). Figure 1b marks no within-date pairwise treatment difference on 1 June. |

## Limits And Additional Notes

- Field treatment assignment supports comparison of snow regimes at this site. Regressions against observed melt-out dates use one pooled soil specimen per plot on 1 June. The extracted lipid and ammonium pools describe concentrations; they do not resolve rates of microbial growth or nitrogen transformation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T070301Z-hohe-mut-alpine-field-soil-lipids-and-ammonium
kind: record
repository: CultureBotAI/HabitatMech
title: Review alpine soil lipid and ammonium measurements around snowmelt at Hohe
  Mut
started_at: '2026-12-18T07:01:05.786825Z'
finished_at: '2026-12-18T07:03:01.367045Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Inspected the original figures, field design and data guide,
    and reproduced treatment means and June melt-date regressions from the investigators’
    archived soil data. An independent reader checked the same-date treatment letters
    and within-winter comparisons.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The sums of the 16 archived phospholipid fatty acids averaged 62.38, 52.57
  and 54.11 nmol per g dry soil on 28 March for removal, control and addition, respectively.
  On 1 June the means were 25.90, 26.18 and 56.51. On 8 July they were 5.53, 6.99
  and 7.34. The authors report an 88% decline in total lipid abundance from late winter
  to summer across the experiment. The lipid pool is a proxy for microbial biomass.
  The group means describe the same five plots per arm at successive visits. Mean
  KCl-extractable ammonium-N on 1 June was 0.0539, 0.3483 and 0.4924 mg N per g dry
  soil under snow removal, control and addition, respectively. On 8 June the corresponding
  means were 0.0160, 0.0327 and 0.1287. The archive records µg N per g dry soil. Figure
  4b marks the decrease from the removal plots’ own winter mean to 1 June. It supplies
  no significant within-date removal versus control contrast for that date.
source:
  git_revision: 3159b45c7bd4541472ee788298503b52e25124f3
  state: git_commit
  inputs:
  - path: curation/causal_graphs/alpine_soil.yaml
    sha256: 74ec7f61ec6a05f5f5abe70a9e4cf45d7f75fffdd1838b878f17587024a32f03
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/alpine_soil.yaml
    sha256: 7220db6b8b039c26af56aae212a6d6f6780c24a328e86fe74e36c39870807530
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T175923Z-hohe-mut-alpine-soil-snowmelt/review.yaml
    sha256: 30a0e13fecea07a5ceb344413aa754b55b18fa3c0b4803692eb0317c9343709a
    role: context
  - path: reviews/structured/20261217T132925Z-niwot-alpine-soil-resolving-study-citation/review.yaml
    sha256: d012e209bad7b729db98b1283960651e9b6944feaa0b9f8fff4033308e7cdc33
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005741
  label: alpine soil
  path: data/habitats/terrestrial/alpine_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
scope:
  description: At Hohe Mut, Austria (2,650 m), Broadbent and colleagues randomly assigned
    fifteen 5 m × 5 m plots on one alpine grassland to snow removal, undisturbed snow
    or snow addition, five per arm. At six visits from 28 March to 8 July 2017 they
    pooled five soil cores from each plot. The target depth was 7 cm, with shallower
    sampling in frozen soil. The plots were the field replicates and were sampled
    repeatedly.
  selection: Both frozen GOLD alpine soil paths support the native alpine-soil identity.
    The field study sampled shallow grassland soil at 2,650 m near Obergurgl, Austria.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005741
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1038/s41396-021-00922-0
  locator: Field design, soil sampling and Figure 1a/b
  summary: At Hohe Mut, Austria (2,650 m), Broadbent and colleagues randomly assigned
    fifteen 5 m × 5 m plots on one alpine grassland to snow removal, undisturbed snow
    or snow addition, five per arm. At six visits from 28 March to 8 July 2017 they
    pooled five soil cores from each plot. The target depth was 7 cm, with shallower
    sampling in frozen soil. The plots were the field replicates and were sampled
    repeatedly. On 1 June, longer elapsed time relative to plot melt-out was associated
    with lower soil fungal lipid concentrations across 15 plots (Figure 5a, R² = 0.68,
    P < 0.01). Mean C18:2ω6,9 concentrations under removal, control and addition were
    0.2693, 0.5056 and 1.1728 nmol per g dry soil. Figure 1a assigns these treatment
    groups b, ab and a, respectively. Only removal and addition differed in that within-date
    comparison.
  snapshot_sha256: 4225776df8256c3d345d8794783a622dde87adfb3810c98d88f814ebabb5bb5e
  accessed_at: '2026-12-18T07:03:01.367045Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1038/s41396-021-00922-0
  locator: Figures 4b and 5a/b/e, June 1 field comparisons
  summary: Mean KCl-extractable ammonium-N on 1 June was 0.0539, 0.3483 and 0.4924
    mg N per g dry soil under snow removal, control and addition, respectively. On
    8 June the corresponding means were 0.0160, 0.0327 and 0.1287. The archive records
    µg N per g dry soil. Figure 4b marks the decrease from the removal plots’ own
    winter mean to 1 June. It supplies no significant within-date removal versus control
    contrast for that date. On 1 June, log-transformed extractable ammonium-N decreased
    with elapsed time relative to melt-out across 15 plots (Figure 5e, reported R²
    = 0.40, P = 0.02). The archived plot values give R² ≈ 0.395. This regression across
    measured melt-out dates has a different comparator from the within-treatment winter
    contrast in Figure 4b.
  snapshot_sha256: 4225776df8256c3d345d8794783a622dde87adfb3810c98d88f814ebabb5bb5e
  accessed_at: '2026-12-18T07:03:01.367045Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.5285/255320dd-38ae-4a07-93bb-4f90439309f8
  locator: Snow_cover_HM_soil_env_data.csv, six dates, plot identity, snow, days,
    individual lipid and NH4 fields
  summary: The plot melt-out dates place snow removal 2.8 days earlier on average
    than the untreated controls and 9.8 days earlier than snow addition. On 1 June
    the three groups averaged +2.8, 0.0 and −7.0 days relative to melt-out, counting
    days after melt as positive. The authors counted four of five removal plots as
    having melted by this date. The archive classifies three as melted, one as snow
    on melt-out day and one as snow four days before melt-out. All five addition plots
    still had snow. The sums of the 16 archived phospholipid fatty acids averaged
    62.38, 52.57 and 54.11 nmol per g dry soil on 28 March for removal, control and
    addition, respectively. On 1 June the means were 25.90, 26.18 and 56.51. On 8
    July they were 5.53, 6.99 and 7.34. The authors report an 88% decline in total
    lipid abundance from late winter to summer across the experiment. The lipid pool
    is a proxy for microbial biomass. The group means describe the same five plots
    per arm at successive visits.
  snapshot_sha256: 6da1eb6dbde5821fc200b860464bd4ba4f3e73cf704588f93c8d5862b9dda4b2
  accessed_at: '2026-12-18T07:03:01.367045Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.5285/255320dd-38ae-4a07-93bb-4f90439309f8
  locator: Study data guide, sampling design, lipid measurements, marker assignments
    and environmental variable units
  summary: The sum of eleven bacterial lipid markers averaged 16.29, 15.16 and 32.44
    nmol per g dry soil under removal, control and addition on 1 June. Across the
    15 plots, the log-transformed marker sum fell with elapsed time relative to melt-out
    (Figure 5b, R² = 0.49, P < 0.01). Figure 1b marks no within-date pairwise treatment
    difference on 1 June.
  snapshot_sha256: 51f2c96712532d00bb28f98898d7265ad81a5cc543f2c64e70ae377196dea2e4
  accessed_at: '2026-12-18T07:03:01.367045Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/alpine_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/hohe-mut-alpine-field-soil-lipids-and-ammonium/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/hohe-mut-alpine-field-soil-lipids-and-ammonium/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/hohe-mut-alpine-field-soil-lipids-and-ammonium/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Assigned snow treatments and their measured alpine-soil response across a
    seasonal snowmelt gradient
  outcome: concern
  summary: On 1 June, longer elapsed time relative to plot melt-out was associated
    with lower soil fungal lipid concentrations across 15 plots (Figure 5a, R² = 0.68,
    P < 0.01). Mean C18:2ω6,9 concentrations under removal, control and addition were
    0.2693, 0.5056 and 1.1728 nmol per g dry soil. Figure 1a assigns these treatment
    groups b, ab and a, respectively. Only removal and addition differed in that within-date
    comparison. The sum of eleven bacterial lipid markers averaged 16.29, 15.16 and
    32.44 nmol per g dry soil under removal, control and addition on 1 June. Across
    the 15 plots, the log-transformed marker sum fell with elapsed time relative to
    melt-out (Figure 5b, R² = 0.49, P < 0.01). Figure 1b marks no within-date pairwise
    treatment difference on 1 June. On 1 June, log-transformed extractable ammonium-N
    decreased with elapsed time relative to melt-out across 15 plots (Figure 5e, reported
    R² = 0.40, P = 0.02). The archived plot values give R² ≈ 0.395. This regression
    across measured melt-out dates has a different comparator from the within-treatment
    winter contrast in Figure 4b.
  target_ids:
  - ENVO:00005741
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: hohe-mut-alpine-field-soil-lipids-and-ammonium
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The graph treats a lipid marker pool as a biological process and conflates
    treatment comparisons with seasonal and melt-date tests
  description: The graph asserts earlier biomass and ammonium declines relative to
    the control. The dataset provides sums of lipid markers and KCl-extractable ammonium.
    Figure 4b tests the 1 June ammonium change against the removal arm’s own winter
    mean, while Figure 5 regresses June values on measured plot melt dates. The treatment
    groups and the sampled soil pools require distinct interpretations.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the plot-level field treatment, measured lipid and ammonium
    concentrations, seasonal comparisons and June associations with observed snowmelt
    timing.
  finding_ids:
  - F1
  acceptance_checks:
  - Check both frozen alpine-soil paths, plot replication, pooling and timing.
  - Recompute concentrations and melt dates from the original field archive.
  - Verify within-date treatment, within-arm winter and continuous melt-date tests
    separately, preserving all three other studies.
  target_ids:
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
limitations:
- Field treatment assignment supports comparison of snow regimes at this site. Regressions
  against observed melt-out dates use one pooled soil specimen per plot on 1 June.
  The extracted lipid and ammonium pools describe concentrations; they do not resolve
  rates of microbial growth or nitrogen transformation.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T175923Z-hohe-mut-alpine-soil-snowmelt
  relationship: Revisits the previously reported Hohe Mut biomass and ammonium comparison
    using the primary field measurements and their exact comparators.
```
