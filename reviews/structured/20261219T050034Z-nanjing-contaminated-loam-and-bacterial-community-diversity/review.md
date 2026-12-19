# Review the bacterial community response in the Nanjing contaminated-loam trial

- Review: 20261219T050034Z-nanjing-contaminated-loam-and-bacterial-community-diversity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:58:49.662629Z
- Finished UTC: 2026-12-19T05:00:34.166320Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In one field-collected loam experimentally contaminated with phenanthrene, nano-biochar affected the chemical disappearance estimate and the day-28 polyphenol oxidase assay. Bacterial diversity and distance from untreated soil showed no significant differences between nano-biochar and the phenanthrene-only arm at three sampling times. The tested small plain carbon nanotubes lowered bacterial diversity and increased compositional distance.

## Scope And Provenance

In one field-collected loam experimentally contaminated with phenanthrene, nano-biochar affected the chemical disappearance estimate and the day-28 polyphenol oxidase assay. Bacterial diversity and distance from untreated soil showed no significant differences between nano-biochar and the phenanthrene-only arm at three sampling times. The tested small plain carbon nanotubes lowered bacterial diversity and increased compositional distance.

Selection: The GOLD leaf represents contaminated soil of loam texture, with two organism assertions. The published Nanjing study used a single agricultural topsoil from 0–20 cm (49.6% silt, 34.9% sand, 15.5% clay) and imposed phenanthrene contamination in the laboratory. These community outcomes concern the same soil as the existing chemical and enzyme endpoints.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ff4b3437e75520052d1ead57e621ebc53b1d20e9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6df8395f3e | data/habitats/terrestrial/contaminated_loam_soil.yaml | generated | contaminated loam soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |

## Scientific And Domain Assessments

### Direct bacterial community measurements in treated loam

evidence: supported. Targets: habitatmech:GOLD.6df8395f3e.

Zhang et al., Fig. 4a, p. 15. At days 14, 28 and 60 the phenanthrene-only soil had mean bacterial Shannon indices of about 4.38, 4.44 and 4.50. Corresponding means with nano-biochar were 4.35, 4.44 and 4.43. At each visit the two arms shared significance letters (a/a, a/ab and a/ab). Bars show mean ± SD across three experimental units. These values measure within-sample community diversity. Zhang et al., Fig. 4b. On days 14, 28 and 60, the mean distances between P6 soil and untreated soil were approximately 0.59, 0.58 and 0.55. Distances from the same untreated material to the phenanthrene-only arm were 0.20, 0.22 and 0.21. The P6 means carried letter a at all three visits, distinct from c, bc and c for phenanthrene-only soil (P &lt; 0.05). This comparison concerns the magnitude of compositional change in one soil.

## Findings

### F1: The Nanjing soil graph omits experimentally measured changes and nulls in bacterial community indices

minor / open / confirmed; issue key: nanjing-contaminated-loam-and-bacterial-community-diversity.

The current graph retains chemical disappearance and an enzyme assay. Figure 4 reports two community indices in the same soil.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the existing Nanjing graph with the community indices for nano-biochar and the smallest plain carbon material.

- Retain the earlier three graph edges and both other loam studies.
- Compare two community indices at three times against their correct reference.
- Keep independent microcosms, donor soil and repeated measurements distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.6df8395f3e; GOLD source and Nanjing primary in the first of three graphs. | supports | The GOLD leaf represents contaminated soil of loam texture, with two organism assertions. The published Nanjing study used a single agricultural topsoil from 0–20 cm (49.6% silt, 34.9% sand, 15.5% clay) and imposed phenanthrene contamination in the laboratory. These community outcomes concern the same soil as the existing chemical and enzyme endpoints. |
| E2 | DOI:10.3390/agriculture16171861; Fig. 4a and 4b, p. 15, with soil sample, treatment design and statistical methods. | supports | Zhang et al., Fig. 4a, p. 15. At days 14, 28 and 60 the phenanthrene-only soil had mean bacterial Shannon indices of about 4.38, 4.44 and 4.50. Corresponding means with nano-biochar were 4.35, 4.44 and 4.43. At each visit the two arms shared significance letters (a/a, a/ab and a/ab). Bars show mean ± SD across three experimental units. These values measure within-sample community diversity. Zhang et al., Methods §2.6 and Fig. 4b. On days 14, 28 and 60, mean Bray–Curtis distances from untreated soil were approximately 0.20, 0.22 and 0.21 for the phenanthrene-only arm and 0.23, 0.19 and 0.21 with nano-biochar. The two arms shared letters at each time (c/bc, bc/c and c/bc). The raw-biochar arm had distances of about 0.28, 0.23 and 0.25, with letter b throughout. Raw and nano-biochar were separated by letters only at day 28. All distances are relative to the common untreated soil. |
| E3 | DOI:10.3390/agriculture16171861; Community indices and within-day comparison letters read from Fig. 4. Bar means digitized on the original axes. | supports | Zhang et al., Fig. 4a. Mean bacterial Shannon indices in P6 soil were approximately 4.18, 4.24 and 4.17 on days 14, 28 and 60, compared with 4.38, 4.44 and 4.50 in phenanthrene-only soil. The two means had different letters within each sampling time (b/a, c/a and c/a, P &lt; 0.05). The published SD describes variation among the three microcosms per arm. Zhang et al., Fig. 4b. On days 14, 28 and 60, the mean distances between P6 soil and untreated soil were approximately 0.59, 0.58 and 0.55. Distances from the same untreated material to the phenanthrene-only arm were 0.20, 0.22 and 0.21. The P6 means carried letter a at all three visits, distinct from c, bc and c for phenanthrene-only soil (P &lt; 0.05). This comparison concerns the magnitude of compositional change in one soil. |
| E4 | DOI:10.3390/agriculture16171861; Supporting PDF, Tables S1–S5 and Figs. S1–S5, including community composition and a separate ordination in Figs. S4–S5. | supports | The bar means are approximate readings of Fig. 4. The caption identifies SD and three replicates. The publisher supplementary archive contains one PDF with five tables and five figures, without a table of replicate Shannon or Bray–Curtis observations. |

## Limits And Additional Notes

- All treatments used one homogenized field soil. Three separate portions per treatment were followed through time. This design measures responses to experimentally imposed contamination and amendment.
- Shannon indices summarize diversity within a sample. Bray–Curtis values are distances between each arm and the untreated soil at the same time. Neither measures biomass or carbon processing.
- The bar means are approximate readings of Fig. 4. The caption identifies SD and three replicates. The publisher supplementary archive contains one PDF with five tables and five figures, without a table of replicate Shannon or Bray–Curtis observations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T050034Z-nanjing-contaminated-loam-and-bacterial-community-diversity
kind: record
repository: CultureBotAI/HabitatMech
title: Review the bacterial community response in the Nanjing contaminated-loam trial
started_at: '2026-12-19T04:58:49.662629Z'
finished_at: '2026-12-19T05:00:34.166320Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Inspected the primary PDF, calculated bar heights, cross-checked
    the published letters with a separate reader, and examined the supplement inventory.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In one field-collected loam experimentally contaminated with phenanthrene,
  nano-biochar affected the chemical disappearance estimate and the day-28 polyphenol
  oxidase assay. Bacterial diversity and distance from untreated soil showed no significant
  differences between nano-biochar and the phenanthrene-only arm at three sampling
  times. The tested small plain carbon nanotubes lowered bacterial diversity and increased
  compositional distance.
source:
  git_revision: ff4b3437e75520052d1ead57e621ebc53b1d20e9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_loam_soil.yaml
    sha256: bb2b65e6c7517b3627e7dfce543aa74d1ee6b29cdd9f4b08f92c852e6e5e07d8
    role: target
  - path: reviews/structured/20261217T010527Z-huimanguillo-weathered-oil-loam-field/review.yaml
    sha256: 0eacbb916fb22266b126ab33ca8b01f157dcb82c3c5a92c2806a52fe19857869
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.6df8395f3e
  label: contaminated loam soil
  path: data/habitats/terrestrial/contaminated_loam_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
scope:
  description: In one field-collected loam experimentally contaminated with phenanthrene,
    nano-biochar affected the chemical disappearance estimate and the day-28 polyphenol
    oxidase assay. Bacterial diversity and distance from untreated soil showed no
    significant differences between nano-biochar and the phenanthrene-only arm at
    three sampling times. The tested small plain carbon nanotubes lowered bacterial
    diversity and increased compositional distance.
  selection: The GOLD leaf represents contaminated soil of loam texture, with two
    organism assertions. The published Nanjing study used a single agricultural topsoil
    from 0–20 cm (49.6% silt, 34.9% sand, 15.5% clay) and imposed phenanthrene contamination
    in the laboratory. These community outcomes concern the same soil as the existing
    chemical and enzyme endpoints.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6df8395f3e
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.6df8395f3e
  locator: GOLD source and Nanjing primary in the first of three graphs.
  summary: The GOLD leaf represents contaminated soil of loam texture, with two organism
    assertions. The published Nanjing study used a single agricultural topsoil from
    0–20 cm (49.6% silt, 34.9% sand, 15.5% clay) and imposed phenanthrene contamination
    in the laboratory. These community outcomes concern the same soil as the existing
    chemical and enzyme endpoints.
  snapshot_sha256: bb2b65e6c7517b3627e7dfce543aa74d1ee6b29cdd9f4b08f92c852e6e5e07d8
  accessed_at: '2026-12-19T05:00:34.166320Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3390/agriculture16171861
  locator: Fig. 4a and 4b, p. 15, with soil sample, treatment design and statistical
    methods.
  summary: Zhang et al., Fig. 4a, p. 15. At days 14, 28 and 60 the phenanthrene-only
    soil had mean bacterial Shannon indices of about 4.38, 4.44 and 4.50. Corresponding
    means with nano-biochar were 4.35, 4.44 and 4.43. At each visit the two arms shared
    significance letters (a/a, a/ab and a/ab). Bars show mean ± SD across three experimental
    units. These values measure within-sample community diversity. Zhang et al., Methods
    §2.6 and Fig. 4b. On days 14, 28 and 60, mean Bray–Curtis distances from untreated
    soil were approximately 0.20, 0.22 and 0.21 for the phenanthrene-only arm and
    0.23, 0.19 and 0.21 with nano-biochar. The two arms shared letters at each time
    (c/bc, bc/c and c/bc). The raw-biochar arm had distances of about 0.28, 0.23 and
    0.25, with letter b throughout. Raw and nano-biochar were separated by letters
    only at day 28. All distances are relative to the common untreated soil.
  snapshot_sha256: 031714acdc3e6e339a6cf71ab564ab7245cbcf462d23838b7cc1a953b4b9e698
  accessed_at: '2026-12-19T05:00:34.166320Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3390/agriculture16171861
  locator: Community indices and within-day comparison letters read from Fig. 4. Bar
    means digitized on the original axes.
  summary: Zhang et al., Fig. 4a. Mean bacterial Shannon indices in P6 soil were approximately
    4.18, 4.24 and 4.17 on days 14, 28 and 60, compared with 4.38, 4.44 and 4.50 in
    phenanthrene-only soil. The two means had different letters within each sampling
    time (b/a, c/a and c/a, P < 0.05). The published SD describes variation among
    the three microcosms per arm. Zhang et al., Fig. 4b. On days 14, 28 and 60, the
    mean distances between P6 soil and untreated soil were approximately 0.59, 0.58
    and 0.55. Distances from the same untreated material to the phenanthrene-only
    arm were 0.20, 0.22 and 0.21. The P6 means carried letter a at all three visits,
    distinct from c, bc and c for phenanthrene-only soil (P < 0.05). This comparison
    concerns the magnitude of compositional change in one soil.
  snapshot_sha256: 0fa1d7d71e034963cdfb08de4e6b6fe98f2328d51c6fd5b48b42e90c4518f4c4
  accessed_at: '2026-12-19T05:00:34.166320Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.3390/agriculture16171861
  locator: Supporting PDF, Tables S1–S5 and Figs. S1–S5, including community composition
    and a separate ordination in Figs. S4–S5.
  summary: The bar means are approximate readings of Fig. 4. The caption identifies
    SD and three replicates. The publisher supplementary archive contains one PDF
    with five tables and five figures, without a table of replicate Shannon or Bray–Curtis
    observations.
  snapshot_sha256: b22574f8803aaf712467f73ce5f8b4fa6e0584acaaa60a1ff2d66c2633a1d36a
  accessed_at: '2026-12-19T05:00:34.166320Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_loam_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/nanjing-contaminated-loam-and-bacterial-community-diversity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/nanjing-contaminated-loam-and-bacterial-community-diversity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/nanjing-contaminated-loam-and-bacterial-community-diversity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Direct bacterial community measurements in treated loam
  outcome: supported
  summary: Zhang et al., Fig. 4a, p. 15. At days 14, 28 and 60 the phenanthrene-only
    soil had mean bacterial Shannon indices of about 4.38, 4.44 and 4.50. Corresponding
    means with nano-biochar were 4.35, 4.44 and 4.43. At each visit the two arms shared
    significance letters (a/a, a/ab and a/ab). Bars show mean ± SD across three experimental
    units. These values measure within-sample community diversity. Zhang et al., Fig.
    4b. On days 14, 28 and 60, the mean distances between P6 soil and untreated soil
    were approximately 0.59, 0.58 and 0.55. Distances from the same untreated material
    to the phenanthrene-only arm were 0.20, 0.22 and 0.21. The P6 means carried letter
    a at all three visits, distinct from c, bc and c for phenanthrene-only soil (P
    < 0.05). This comparison concerns the magnitude of compositional change in one
    soil.
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: nanjing-contaminated-loam-and-bacterial-community-diversity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Nanjing soil graph omits experimentally measured changes and nulls in
    bacterial community indices
  description: The current graph retains chemical disappearance and an enzyme assay.
    Figure 4 reports two community indices in the same soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the existing Nanjing graph with the community indices for nano-biochar
    and the smallest plain carbon material.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the earlier three graph edges and both other loam studies.
  - Compare two community indices at three times against their correct reference.
  - Keep independent microcosms, donor soil and repeated measurements distinct.
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
limitations:
- All treatments used one homogenized field soil. Three separate portions per treatment
  were followed through time. This design measures responses to experimentally imposed
  contamination and amendment.
- Shannon indices summarize diversity within a sample. Bray–Curtis values are distances
  between each arm and the untreated soil at the same time. Neither measures biomass
  or carbon processing.
- The bar means are approximate readings of Fig. 4. The caption identifies SD and
  three replicates. The publisher supplementary archive contains one PDF with five
  tables and five figures, without a table of replicate Shannon or Bray–Curtis observations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T010527Z-huimanguillo-weathered-oil-loam-field
  relationship: The previous review concerns weathered oil in a separate loam. This
    revision addresses the already recorded Nanjing study.
```
