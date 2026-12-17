# Nitrogen addition changed tracer partitioning between boreal pine soil microbes and foliage

- Review: 20261217T223125Z-rosinedalsheden-boreal-soil-nitrogen-and-mycorrhizal-retention
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:27:42.480706Z
- Finished UTC: 2026-12-17T22:31:25.553934Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Näsholm and colleagues compared nitrogen-amended plots with paired unfertilized plots in a young Scots pine stand. Two pairs were labelled in June and two in August. Nitrate tracer was placed in the lower organic mor layer and tree canopies received labelled carbon dioxide. Nitrogen addition reduced excess tracer nitrogen recovered in soil microbial cytoplasm. The temporal-mean comparison was significant for the August labelling campaign (P &lt; 0.001). In the August cohort, sampled ectomycorrhizal root tips showed lower nitrogen tracer enrichment in fertilized plots. The authors compared treatment means across eight sampling times (P = 0.001). The June cohort had no significant difference.

## Scope And Provenance

Organic mor soil in a roughly fourteen-year-old Scots pine stand at Rosinedalsheden in northern Sweden. Soil samples, attached ectomycorrhizal root tips and needles were analysed as distinct compartments.

Selection: A forest soil located in a boreal forest.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 244260d5a76277f58d2546e6b72f7588bca35774.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a653b66a73 | data/habitats/terrestrial/boreal_forest_soil.yaml | generated | boreal forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.a653b66a73 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.a653b66a73 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.a653b66a73 | The native validation passed. |

## Scientific And Domain Assessments

### Soil microbial, ectomycorrhizal root-tip and foliage nitrogen in paired boreal pine plots

evidence: supported. Targets: habitatmech:GOLD.a653b66a73.

Näsholm and colleagues compared nitrogen-amended plots with paired unfertilized plots in a young Scots pine stand. Two pairs were labelled in June and two in August. Nitrate tracer was placed in the lower organic mor layer and tree canopies received labelled carbon dioxide. Nitrogen addition reduced excess tracer nitrogen recovered in soil microbial cytoplasm. The temporal-mean comparison was significant for the August labelling campaign (P &lt; 0.001). In the August cohort, sampled ectomycorrhizal root tips showed lower nitrogen tracer enrichment in fertilized plots. The authors compared treatment means across eight sampling times (P = 0.001). The June cohort had no significant difference. The authors found higher excess nitrogen tracer in current-year needles of fertilized trees in the comparison at two and four weeks (Figure 5). The microbial cytoplasm C:N ratio was 7 in controls and 5 in nitrogen-amended plots (paired test, P &lt; 0.009). Microbial cytoplasmic carbon alone did not differ significantly in June or August. Nitrogen addition did not significantly change labelling of soil microbial cytoplasm or the fungal lipid marker with canopy-derived carbon. The carbon labelling of both was more than threefold higher in August than June.

## Findings

### F1: Soil microbial, ectomycorrhizal root-tip and foliage nitrogen in paired boreal pine plots

minor / open / confirmed; issue key: rosinedalsheden-boreal-soil-nitrogen-and-mycorrhizal-retention.

Näsholm and colleagues compared nitrogen-amended plots with paired unfertilized plots in a young Scots pine stand. Two pairs were labelled in June and two in August. Nitrate tracer was placed in the lower organic mor layer and tree canopies received labelled carbon dioxide. Nitrogen addition reduced excess tracer nitrogen recovered in soil microbial cytoplasm. The temporal-mean comparison was significant for the August labelling campaign (P &lt; 0.001). In the August cohort, sampled ectomycorrhizal root tips showed lower nitrogen tracer enrichment in fertilized plots. The authors compared treatment means across eight sampling times (P = 0.001). The June cohort had no significant difference. The authors found higher excess nitrogen tracer in current-year needles of fertilized trees in the comparison at two and four weeks (Figure 5). The microbial cytoplasm C:N ratio was 7 in controls and 5 in nitrogen-amended plots (paired test, P &lt; 0.009). Microbial cytoplasmic carbon alone did not differ significantly in June or August. Nitrogen addition did not significantly change labelling of soil microbial cytoplasm or the fungal lipid marker with canopy-derived carbon. The carbon labelling of both was more than threefold higher in August than June.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured responses and retain the explicit depth, treatment and seasonal comparisons.

- Distinguish mixed soil microbial biomass and the fungal lipid proxy from picked ectomycorrhizal root tips.
- Treat two replicated plots per treatment and season as the field sample size. Repeated samplings are not additional plots.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/boreal_forest_soil.yaml; Native identity and source attestation | supports | A forest soil located in a boreal forest. |
| E2 | https://doi.org/10.1111/nph.12139; Materials and Methods, study site, isotope labelling and sampling | supports | Näsholm and colleagues compared nitrogen-amended plots with paired unfertilized plots in a young Scots pine stand. Two pairs were labelled in June and two in August. Nitrate tracer was placed in the lower organic mor layer and tree canopies received labelled carbon dioxide. |
| E3 | https://doi.org/10.1111/nph.12139; Results and Figure 1, temporal mean for microbial cytoplasm | supports | Nitrogen addition reduced excess tracer nitrogen recovered in soil microbial cytoplasm. The temporal-mean comparison was significant for the August labelling campaign (P &lt; 0.001). |
| E4 | https://doi.org/10.1111/nph.12139; Figure 3 and caption, root tip tracer enrichment | supports | In the August cohort, sampled ectomycorrhizal root tips showed lower nitrogen tracer enrichment in fertilized plots. The authors compared treatment means across eight sampling times (P = 0.001). The June cohort had no significant difference. |
| E5 | https://doi.org/10.1111/nph.12139; Figure 5 and caption, two- and four-week foliar measurements | supports | The authors found higher excess nitrogen tracer in current-year needles of fertilized trees in the comparison at two and four weeks (Figure 5). |
| E6 | https://doi.org/10.1111/nph.12139; Results, microbial cytoplasm C:N and carbon comparison | supports | The microbial cytoplasm C:N ratio was 7 in controls and 5 in nitrogen-amended plots (paired test, P &lt; 0.009). Microbial cytoplasmic carbon alone did not differ significantly in June or August. |
| E7 | https://doi.org/10.1111/nph.12139; Results and Figures 1 and S3, seasonal carbon labelling of cytoplasm and PLFA | supports | Nitrogen addition did not significantly change labelling of soil microbial cytoplasm or the fungal lipid marker with canopy-derived carbon. The carbon labelling of both was more than threefold higher in August than June. |

## Limits And Additional Notes

- Separate plot cohorts received the June and August tracers. Seasonal contrasts also include differences between those plots.
- The microbial cytoplasm represents multiple organisms. The fungal lipid marker does not identify an individual fungal taxon.
- Tracer enrichment does not directly measure a net nitrogen transfer rate between a specific fungus and its host.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T223125Z-rosinedalsheden-boreal-soil-nitrogen-and-mycorrhizal-retention
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogen addition changed tracer partitioning between boreal pine soil microbes
  and foliage
started_at: '2026-12-17T22:27:42.480706Z'
finished_at: '2026-12-17T22:31:25.553934Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the article, methods, sample identities, treatment
    comparisons and figure captions against the scope of the soil owner.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Näsholm and colleagues compared nitrogen-amended plots with paired unfertilized
  plots in a young Scots pine stand. Two pairs were labelled in June and two in August.
  Nitrate tracer was placed in the lower organic mor layer and tree canopies received
  labelled carbon dioxide. Nitrogen addition reduced excess tracer nitrogen recovered
  in soil microbial cytoplasm. The temporal-mean comparison was significant for the
  August labelling campaign (P < 0.001). In the August cohort, sampled ectomycorrhizal
  root tips showed lower nitrogen tracer enrichment in fertilized plots. The authors
  compared treatment means across eight sampling times (P = 0.001). The June cohort
  had no significant difference.
source:
  git_revision: 244260d5a76277f58d2546e6b72f7588bca35774
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/boreal_forest_soil.yaml
    sha256: 0f808cf3a5756ddb5809e61b94c487fac238c2571801b7215a31fd59e673a7fc
    role: target
  - path: reviews/structured/20261217T042106Z-flakaliden-boreal-soil-surface-respiration/review.yaml
    sha256: 74fd28d53707b4f02d35f7e273023aefd82946eaa66084a2703a661551d473ab
    role: context
targets:
- target_id: habitatmech:GOLD.a653b66a73
  label: boreal forest soil
  path: data/habitats/terrestrial/boreal_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: Organic mor soil in a roughly fourteen-year-old Scots pine stand at
    Rosinedalsheden in northern Sweden. Soil samples, attached ectomycorrhizal root
    tips and needles were analysed as distinct compartments.
  selection: A forest soil located in a boreal forest.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a653b66a73
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/boreal_forest_soil.yaml
  locator: Native identity and source attestation
  summary: A forest soil located in a boreal forest.
  snapshot_sha256: 0f808cf3a5756ddb5809e61b94c487fac238c2571801b7215a31fd59e673a7fc
  accessed_at: '2026-12-17T22:31:25.553934Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/nph.12139
  locator: Materials and Methods, study site, isotope labelling and sampling
  summary: Näsholm and colleagues compared nitrogen-amended plots with paired unfertilized
    plots in a young Scots pine stand. Two pairs were labelled in June and two in
    August. Nitrate tracer was placed in the lower organic mor layer and tree canopies
    received labelled carbon dioxide.
  snapshot_sha256: be828c06aa6d7589ad9d018074875d8e41d9bd2c6a039d85c17d2a6520221938
  accessed_at: '2026-12-17T22:31:25.553934Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/nph.12139
  locator: Results and Figure 1, temporal mean for microbial cytoplasm
  summary: Nitrogen addition reduced excess tracer nitrogen recovered in soil microbial
    cytoplasm. The temporal-mean comparison was significant for the August labelling
    campaign (P < 0.001).
  snapshot_sha256: be828c06aa6d7589ad9d018074875d8e41d9bd2c6a039d85c17d2a6520221938
  accessed_at: '2026-12-17T22:31:25.553934Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/nph.12139
  locator: Figure 3 and caption, root tip tracer enrichment
  summary: In the August cohort, sampled ectomycorrhizal root tips showed lower nitrogen
    tracer enrichment in fertilized plots. The authors compared treatment means across
    eight sampling times (P = 0.001). The June cohort had no significant difference.
  snapshot_sha256: be828c06aa6d7589ad9d018074875d8e41d9bd2c6a039d85c17d2a6520221938
  accessed_at: '2026-12-17T22:31:25.553934Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/nph.12139
  locator: Figure 5 and caption, two- and four-week foliar measurements
  summary: The authors found higher excess nitrogen tracer in current-year needles
    of fertilized trees in the comparison at two and four weeks (Figure 5).
  snapshot_sha256: be828c06aa6d7589ad9d018074875d8e41d9bd2c6a039d85c17d2a6520221938
  accessed_at: '2026-12-17T22:31:25.553934Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/nph.12139
  locator: Results, microbial cytoplasm C:N and carbon comparison
  summary: The microbial cytoplasm C:N ratio was 7 in controls and 5 in nitrogen-amended
    plots (paired test, P < 0.009). Microbial cytoplasmic carbon alone did not differ
    significantly in June or August.
  snapshot_sha256: be828c06aa6d7589ad9d018074875d8e41d9bd2c6a039d85c17d2a6520221938
  accessed_at: '2026-12-17T22:31:25.553934Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1111/nph.12139
  locator: Results and Figures 1 and S3, seasonal carbon labelling of cytoplasm and
    PLFA
  summary: Nitrogen addition did not significantly change labelling of soil microbial
    cytoplasm or the fungal lipid marker with canopy-derived carbon. The carbon labelling
    of both was more than threefold higher in August than June.
  snapshot_sha256: be828c06aa6d7589ad9d018074875d8e41d9bd2c6a039d85c17d2a6520221938
  accessed_at: '2026-12-17T22:31:25.553934Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/boreal_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a653b66a73
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/rosinedalsheden-boreal-soil-nitrogen-and-mycorrhizal-retention/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a653b66a73
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/rosinedalsheden-boreal-soil-nitrogen-and-mycorrhizal-retention/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/rosinedalsheden-boreal-soil-nitrogen-and-mycorrhizal-retention/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a653b66a73
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil microbial, ectomycorrhizal root-tip and foliage nitrogen in paired boreal
    pine plots
  outcome: supported
  summary: Näsholm and colleagues compared nitrogen-amended plots with paired unfertilized
    plots in a young Scots pine stand. Two pairs were labelled in June and two in
    August. Nitrate tracer was placed in the lower organic mor layer and tree canopies
    received labelled carbon dioxide. Nitrogen addition reduced excess tracer nitrogen
    recovered in soil microbial cytoplasm. The temporal-mean comparison was significant
    for the August labelling campaign (P < 0.001). In the August cohort, sampled ectomycorrhizal
    root tips showed lower nitrogen tracer enrichment in fertilized plots. The authors
    compared treatment means across eight sampling times (P = 0.001). The June cohort
    had no significant difference. The authors found higher excess nitrogen tracer
    in current-year needles of fertilized trees in the comparison at two and four
    weeks (Figure 5). The microbial cytoplasm C:N ratio was 7 in controls and 5 in
    nitrogen-amended plots (paired test, P < 0.009). Microbial cytoplasmic carbon
    alone did not differ significantly in June or August. Nitrogen addition did not
    significantly change labelling of soil microbial cytoplasm or the fungal lipid
    marker with canopy-derived carbon. The carbon labelling of both was more than
    threefold higher in August than June.
  target_ids:
  - habitatmech:GOLD.a653b66a73
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: rosinedalsheden-boreal-soil-nitrogen-and-mycorrhizal-retention
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Soil microbial, ectomycorrhizal root-tip and foliage nitrogen in paired boreal
    pine plots
  description: Näsholm and colleagues compared nitrogen-amended plots with paired
    unfertilized plots in a young Scots pine stand. Two pairs were labelled in June
    and two in August. Nitrate tracer was placed in the lower organic mor layer and
    tree canopies received labelled carbon dioxide. Nitrogen addition reduced excess
    tracer nitrogen recovered in soil microbial cytoplasm. The temporal-mean comparison
    was significant for the August labelling campaign (P < 0.001). In the August cohort,
    sampled ectomycorrhizal root tips showed lower nitrogen tracer enrichment in fertilized
    plots. The authors compared treatment means across eight sampling times (P = 0.001).
    The June cohort had no significant difference. The authors found higher excess
    nitrogen tracer in current-year needles of fertilized trees in the comparison
    at two and four weeks (Figure 5). The microbial cytoplasm C:N ratio was 7 in controls
    and 5 in nitrogen-amended plots (paired test, P < 0.009). Microbial cytoplasmic
    carbon alone did not differ significantly in June or August. Nitrogen addition
    did not significantly change labelling of soil microbial cytoplasm or the fungal
    lipid marker with canopy-derived carbon. The carbon labelling of both was more
    than threefold higher in August than June.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - habitatmech:GOLD.a653b66a73
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured responses and retain the explicit depth, treatment
    and seasonal comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Distinguish mixed soil microbial biomass and the fungal lipid proxy from picked
    ectomycorrhizal root tips.
  - Treat two replicated plots per treatment and season as the field sample size.
    Repeated samplings are not additional plots.
  target_ids:
  - habitatmech:GOLD.a653b66a73
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil.yaml
    role: Authoritative study graph
limitations:
- Separate plot cohorts received the June and August tracers. Seasonal contrasts also
  include differences between those plots.
- The microbial cytoplasm represents multiple organisms. The fungal lipid marker does
  not identify an individual fungal taxon.
- Tracer enrichment does not directly measure a net nitrogen transfer rate between
  a specific fungus and its host.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T042106Z-flakaliden-boreal-soil-surface-respiration
  relationship: The earlier boreal forest soil graphs cover soil respiration, snow
    and dissolved carbon. This experiment tested whether fertilizer altered tracer
    allocation among soil microbes, root tips and foliage.
```
