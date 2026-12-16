# Water stability of glacier forefield soil on two Stein Glacier moraines

- Review: 20261216T122349Z-stein-forefield-aggregate-stability
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T12:21:59.351939Z
- Finished UTC: 2026-12-16T12:23:49.918750Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In July 2018, Greinwald et al. sampled the top 10 cm of soil below the humus layer during three rain-free days at the Stein Glacier forefield, Susten Pass, Switzerland. On each moraine they selected three 4 × 6 m plots spanning low, intermediate and high vegetation complexity. For each plot they collected six cores nearby at randomly selected points within its two dominant vegetation strata. On the 30-year and 160-year moraines the mean aggregate stability coefficient was 0.33 ± 0.04 and 0.63 ± 0.04, respectively (mean ± SE, Table 3). Different Tukey groups (a and b) indicate a within-site difference at P &lt; 0.05. Each age corresponds to one moraine.

## Scope And Provenance

Check an independent comparison of surface-soil aggregate stability in a documented glacier forefield.

Selection: The frozen GOLD path places glacier forefield under soil and records two organism assertions and zero study rows. The independent Stein Glacier field study samples soil developed on siliceous glacial till in a deglaciated forefield. Its cores exemplify this material. The frozen inventory supplies no sample-level connection to the Swiss study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fa0932d6fe | data/habitats/terrestrial/glacier_forefield.yaml | generated | glacier forefield soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.fa0932d6fe | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.fa0932d6fe | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.fa0932d6fe | The native validation passed. |

## Scientific And Domain Assessments

### Aggregate stability of recovered forefield soil cores

evidence: supported. Targets: habitatmech:GOLD.fa0932d6fe.

On the 30-year and 160-year moraines the mean aggregate stability coefficient was 0.33 ± 0.04 and 0.63 ± 0.04, respectively (mean ± SE, Table 3). Different Tukey groups (a and b) indicate a within-site difference at P &lt; 0.05. Each age corresponds to one moraine. The coefficient is the dry-mass fraction retained on a 20 mm sieve after immersion, corrected for stones larger than 20 mm. Methods define a zero-to-one ratio. Table 3 prints a percent sign in its column header while reporting coefficients on that zero-to-one scale.

## Findings

### F1: Glacier forefield soil lacks a measured aggregate stability comparison

minor / open / confirmed; issue key: stein-forefield-aggregate-stability.

The two existing studies concern nitrogen-fixation potential and experimental nutrient limitation. This owner lacks direct evidence about stability of the sampled soil aggregates when wetted.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Stein Glacier comparison of water-stable soil aggregates between the 30-year and 160-year moraines.

- Verify the core depth, plot sampling, published coefficient scale, SE and within-site Tukey groups.
- Preserve both existing graphs, the habitat identity and prior history. Check canary reproduction, native schema and strict evidence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/glacier_forefield.yaml; Source gold.ecosystem:7974, parent soil, and the two nitrogen-related graphs | supports | The frozen GOLD path places glacier forefield under soil and records two organism assertions and zero study rows. The independent Stein Glacier field study samples soil developed on siliceous glacial till in a deglaciated forefield. Its cores exemplify this material. The frozen inventory supplies no sample-level connection to the Swiss study. The two existing studies concern nitrogen-fixation potential and experimental nutrient limitation. This owner lacks direct evidence about stability of the sampled soil aggregates when wetted. |
| E2 | DOI:10.1007/s11104-021-05111-8; Greinwald et al. 2021, pp. 442–445, Figure 3 and Methods | supports | In July 2018, Greinwald et al. sampled the top 10 cm of soil below the humus layer during three rain-free days at the Stein Glacier forefield, Susten Pass, Switzerland. On each moraine they selected three 4 × 6 m plots spanning low, intermediate and high vegetation complexity. For each plot they collected six cores nearby at randomly selected points within its two dominant vegetation strata. The coefficient is the dry-mass fraction retained on a 20 mm sieve after immersion, corrected for stones larger than 20 mm. Methods define a zero-to-one ratio. Table 3 prints a percent sign in its column header while reporting coefficients on that zero-to-one scale. |
| E3 | https://link.springer.com/article/10.1007/s11104-021-05111-8/tables/3; Publisher Table 3 and legend, p. 447, Stein Glacier 30-year and 160-year rows | supports | On the 30-year and 160-year moraines the mean aggregate stability coefficient was 0.33 ± 0.04 and 0.63 ± 0.04, respectively (mean ± SE, Table 3). Different Tukey groups (a and b) indicate a within-site difference at P &lt; 0.05. Each age corresponds to one moraine. Table 3 gives n = 6 per moraine for its reported means and standard errors. Field cores and vegetation strata are nested within the same moraine. Moraine age, vegetation and other site properties covary across the spatial chronosequence. Repeated measurements of an individual soil and direct observations of field erosion or slope failure are outside this design. |

## Limits And Additional Notes

- Table 3 gives n = 6 per moraine for its reported means and standard errors. Field cores and vegetation strata are nested within the same moraine. Moraine age, vegetation and other site properties covary across the spatial chronosequence. Repeated measurements of an individual soil and direct observations of field erosion or slope failure are outside this design.
- The frozen GOLD path places glacier forefield under soil and records two organism assertions and zero study rows. The independent Stein Glacier field study samples soil developed on siliceous glacial till in a deglaciated forefield. Its cores exemplify this material. The frozen inventory supplies no sample-level connection to the Swiss study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T122349Z-stein-forefield-aggregate-stability
kind: record
repository: CultureBotAI/HabitatMech
title: Water stability of glacier forefield soil on two Stein Glacier moraines
started_at: '2026-12-16T12:21:59.351939Z'
finished_at: '2026-12-16T12:23:49.918750Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original PDF and publisher Table 3, verified
    the native habitat identity and compared the existing graphs. A second reader
    independently checked the table and sampling design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In July 2018, Greinwald et al. sampled the top 10 cm of soil below the humus
  layer during three rain-free days at the Stein Glacier forefield, Susten Pass, Switzerland.
  On each moraine they selected three 4 × 6 m plots spanning low, intermediate and
  high vegetation complexity. For each plot they collected six cores nearby at randomly
  selected points within its two dominant vegetation strata. On the 30-year and 160-year
  moraines the mean aggregate stability coefficient was 0.33 ± 0.04 and 0.63 ± 0.04,
  respectively (mean ± SE, Table 3). Different Tukey groups (a and b) indicate a within-site
  difference at P < 0.05. Each age corresponds to one moraine.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/glacier_forefield.yaml
    sha256: f2227e2afd71f736d30d1f366ad750daca6ae7b64a8cf8aed74afb4ad544f53f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T111655Z-glacier-front-three-current-applied-followup/review.yaml
    sha256: d390ef115fb3205a09d36cd8abdfeed537032ce543abf43bcb1f75c9a3c71111
    role: context
targets:
- target_id: habitatmech:GOLD.fa0932d6fe
  label: glacier forefield soil
  path: data/habitats/terrestrial/glacier_forefield.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: Authoritative study graph
scope:
  description: Check an independent comparison of surface-soil aggregate stability
    in a documented glacier forefield.
  selection: The frozen GOLD path places glacier forefield under soil and records
    two organism assertions and zero study rows. The independent Stein Glacier field
    study samples soil developed on siliceous glacial till in a deglaciated forefield.
    Its cores exemplify this material. The frozen inventory supplies no sample-level
    connection to the Swiss study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fa0932d6fe
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/glacier_forefield.yaml
  locator: Source gold.ecosystem:7974, parent soil, and the two nitrogen-related graphs
  summary: The frozen GOLD path places glacier forefield under soil and records two
    organism assertions and zero study rows. The independent Stein Glacier field study
    samples soil developed on siliceous glacial till in a deglaciated forefield. Its
    cores exemplify this material. The frozen inventory supplies no sample-level connection
    to the Swiss study. The two existing studies concern nitrogen-fixation potential
    and experimental nutrient limitation. This owner lacks direct evidence about stability
    of the sampled soil aggregates when wetted.
  snapshot_sha256: f2227e2afd71f736d30d1f366ad750daca6ae7b64a8cf8aed74afb4ad544f53f
  accessed_at: '2026-12-16T12:23:49.918750Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s11104-021-05111-8
  locator: Greinwald et al. 2021, pp. 442–445, Figure 3 and Methods
  summary: In July 2018, Greinwald et al. sampled the top 10 cm of soil below the
    humus layer during three rain-free days at the Stein Glacier forefield, Susten
    Pass, Switzerland. On each moraine they selected three 4 × 6 m plots spanning
    low, intermediate and high vegetation complexity. For each plot they collected
    six cores nearby at randomly selected points within its two dominant vegetation
    strata. The coefficient is the dry-mass fraction retained on a 20 mm sieve after
    immersion, corrected for stones larger than 20 mm. Methods define a zero-to-one
    ratio. Table 3 prints a percent sign in its column header while reporting coefficients
    on that zero-to-one scale.
  snapshot_sha256: e57aba1aa58dec88bfd64af3cba941550cbc29ec31e973a5d0fb004377381c73
  accessed_at: '2026-12-16T12:23:49.918750Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://link.springer.com/article/10.1007/s11104-021-05111-8/tables/3
  locator: Publisher Table 3 and legend, p. 447, Stein Glacier 30-year and 160-year
    rows
  summary: On the 30-year and 160-year moraines the mean aggregate stability coefficient
    was 0.33 ± 0.04 and 0.63 ± 0.04, respectively (mean ± SE, Table 3). Different
    Tukey groups (a and b) indicate a within-site difference at P < 0.05. Each age
    corresponds to one moraine. Table 3 gives n = 6 per moraine for its reported means
    and standard errors. Field cores and vegetation strata are nested within the same
    moraine. Moraine age, vegetation and other site properties covary across the spatial
    chronosequence. Repeated measurements of an individual soil and direct observations
    of field erosion or slope failure are outside this design.
  snapshot_sha256: 88730260d6fa65d25f216e3474bf564efb6761c665c71de74f901d19caf1102b
  accessed_at: '2026-12-16T12:23:49.918750Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/glacier_forefield.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/stein-forefield-aggregate-stability/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/stein-forefield-aggregate-stability/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/stein-forefield-aggregate-stability/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Aggregate stability of recovered forefield soil cores
  outcome: supported
  summary: On the 30-year and 160-year moraines the mean aggregate stability coefficient
    was 0.33 ± 0.04 and 0.63 ± 0.04, respectively (mean ± SE, Table 3). Different
    Tukey groups (a and b) indicate a within-site difference at P < 0.05. Each age
    corresponds to one moraine. The coefficient is the dry-mass fraction retained
    on a 20 mm sieve after immersion, corrected for stones larger than 20 mm. Methods
    define a zero-to-one ratio. Table 3 prints a percent sign in its column header
    while reporting coefficients on that zero-to-one scale.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: stein-forefield-aggregate-stability
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Glacier forefield soil lacks a measured aggregate stability comparison
  description: The two existing studies concern nitrogen-fixation potential and experimental
    nutrient limitation. This owner lacks direct evidence about stability of the sampled
    soil aggregates when wetted.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Stein Glacier comparison of water-stable soil aggregates between
    the 30-year and 160-year moraines.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the core depth, plot sampling, published coefficient scale, SE and within-site
    Tukey groups.
  - Preserve both existing graphs, the habitat identity and prior history. Check canary
    reproduction, native schema and strict evidence.
  target_ids:
  - habitatmech:GOLD.fa0932d6fe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_forefield.yaml
    role: Authoritative study graph
limitations:
- Table 3 gives n = 6 per moraine for its reported means and standard errors. Field
  cores and vegetation strata are nested within the same moraine. Moraine age, vegetation
  and other site properties covary across the spatial chronosequence. Repeated measurements
  of an individual soil and direct observations of field erosion or slope failure
  are outside this design.
- The frozen GOLD path places glacier forefield under soil and records two organism
  assertions and zero study rows. The independent Stein Glacier field study samples
  soil developed on siliceous glacial till in a deglaciated forefield. Its cores exemplify
  this material. The frozen inventory supplies no sample-level connection to the Swiss
  study.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T111655Z-glacier-front-three-current-applied-followup
  relationship: Additional independent soil physical evidence for this owner after
    the three-record nitrogen evidence review.
```
