# Community diversity and solution chemistry across haloalkaline sulfur-removal reactors

- Review: 20261219T033610Z-haloalkaline-reactor-community-across-industry-samples
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T03:34:21.399293Z
- Finished UTC: 2026-12-19T03:36:10.882127Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Microbial community profiles differed across samples from haloalkaline industrial reactors. Alkalinity, sulfate and thiosulfate covaried with community composition. Thirty common sequence variants accounted for most of the reads in every sampled condition.

## Scope And Provenance

Eight full-scale sulfur-removal reactors and two sampling runs from a single pilot installation in a 2018 survey.

Selection: The native definition includes industrial reactors used for biodesulfurization under saline alkaline conditions. The later GOLD example at Richmond is a photobioreactor with a different purpose. This study supplies independent evidence for the sulfur-removal example in the definition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7038eb7dcc | data/habitats/engineered/high_salinity_high_ph.yaml | generated | haloalkaliphilic bioreactor |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7038eb7dcc | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7038eb7dcc | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7038eb7dcc | The native validation passed. |

## Scientific And Domain Assessments

### Community composition and physicochemical covariation across industrial haloalkaline bioreactors

evidence: supported. Targets: habitatmech:GOLD.7038eb7dcc.

Gupta and colleagues compared samples from eight full-scale haloalkaline biodesulfurization reactors with two runs from one pilot installation. They analyzed three DNA extractions per sample. Across the ten sampled site or run conditions, bacterial community profiles differed by Bray–Curtis distance (PERMANOVA F = 13.98, P = 0.001). Within-sample Shannon diversity also differed among the samples (Kruskal–Wallis P = 0.001). Of 444 observed amplicon sequence variants, 30 occurred in all sampled conditions. Together these variants accounted for 72–90% of the relative sequence abundance. The survey reported associations with alkalinity (R² = 0.46), sulfate (0.30) and thiosulfate (0.24), each P &lt; 0.05. These statistics describe covariation among samples in the redundancy analysis.

## Findings

### F1: The haloalkaliphilic bioreactor lacks an original-source comparison of sampled microbial communities

minor / open / confirmed; issue key: haloalkaline-reactor-community-across-industry-samples.

Gupta and colleagues compared samples from eight full-scale haloalkaline biodesulfurization reactors with two runs from one pilot installation. They analyzed three DNA extractions per sample. Across the ten sampled site or run conditions, bacterial community profiles differed by Bray–Curtis distance (PERMANOVA F = 13.98, P = 0.001). Within-sample Shannon diversity also differed among the samples (Kruskal–Wallis P = 0.001). Of 444 observed amplicon sequence variants, 30 occurred in all sampled conditions. Together these variants accounted for 72–90% of the relative sequence abundance. The survey reported associations with alkalinity (R² = 0.46), sulfate (0.30) and thiosulfate (0.24), each P &lt; 0.05. These statistics describe covariation among samples in the redundancy analysis.

## Recommended Actions And Acceptance Checks

### ACT1

Record the measured differences among samples, the shared community and the observed chemistry associations in the industrial sulfur-removal study.

- Verify the eight full-scale sites, two pilot runs and triplicate extractions in the original Methods.
- Check the shared sequence variant counts and the relative-read denominator in Figure 2.
- Check the reported RDA associations and sample-level PERMANOVA while preserving the observational design.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/high_salinity_high_ph.yaml; Native identity and source attestation | supports | The native definition includes industrial reactors used for biodesulfurization under saline alkaline conditions. The later GOLD example at Richmond is a photobioreactor with a different purpose. This study supplies independent evidence for the sulfur-removal example in the definition. |
| E2 | https://doi.org/10.1007/s00253-022-11771-y; Methods, study sites and sampling, and Table 1. | supports | Gupta and colleagues compared samples from eight full-scale haloalkaline biodesulfurization reactors with two runs from one pilot installation. They analyzed three DNA extractions per sample. |
| E3 | https://doi.org/10.1007/s00253-022-11771-y; Results, amplicon diversity analyses, and Figure 1. | supports | Across the ten sampled site or run conditions, bacterial community profiles differed by Bray–Curtis distance (PERMANOVA F = 13.98, P = 0.001). Within-sample Shannon diversity also differed among the samples (Kruskal–Wallis P = 0.001). |
| E4 | https://doi.org/10.1007/s00253-022-11771-y; Results, core community, and Figure 2A–B. | supports | Of 444 observed amplicon sequence variants, 30 occurred in all sampled conditions. Together these variants accounted for 72–90% of the relative sequence abundance. |
| E5 | https://doi.org/10.1007/s00253-022-11771-y; Results, physicochemical parameters and community composition, and Figure 6. | supports | The survey reported associations with alkalinity (R² = 0.46), sulfate (0.30) and thiosulfate (0.24), each P &lt; 0.05. These statistics describe covariation among samples in the redundancy analysis. |
| E6 | https://gold.jgi.doe.gov/download?mode=site_excel; Later specimen Gb0257555, node 7800 | supports | The exact later GOLD source path includes a Richmond photobioreactor. Its data are independent of the surveyed sulfur-removal facilities. |

## Limits And Additional Notes

- The eight full-scale sites and two pilot runs differed in multiple respects. The design does not isolate the effect of any individual chemical variable.
- Triplicate DNA extractions are replicates of each sample. They do not increase the count of independent facilities. Sequence proportions do not measure cell numbers.
- The frozen GOLD path has zero direct assertions. Its later Richmond photobioreactor is a distinct installation. The survey did not sample the Richmond facility.
- The PMID and DOI in the existing definition notes do not establish this graph. Its scientific edges cite the original reactor survey.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T033610Z-haloalkaline-reactor-community-across-industry-samples
kind: record
repository: CultureBotAI/HabitatMech
title: Community diversity and solution chemistry across haloalkaline sulfur-removal
  reactors
started_at: '2026-12-19T03:34:21.399293Z'
finished_at: '2026-12-19T03:36:10.882127Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked Table 1 and Figures 1, 2 and 6, the eight sites and
    repeated pilot, the sample units, native class and later Richmond specimen.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Microbial community profiles differed across samples from haloalkaline industrial
  reactors. Alkalinity, sulfate and thiosulfate covaried with community composition.
  Thirty common sequence variants accounted for most of the reads in every sampled
  condition.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/high_salinity_high_ph.yaml
    sha256: dfead12334fbf1a7689329f651881d82728985c7643b307c48c15d17d261a39d
    role: target
  - path: reviews/structured/20261011T120143Z-high_salinity_high_ph/review.yaml
    sha256: 8deb23be353e578bbc3ad24a6c215f3943844b7591a714870502269113a948dc
    role: context
targets:
- target_id: habitatmech:GOLD.7038eb7dcc
  label: haloalkaliphilic bioreactor
  path: data/habitats/engineered/high_salinity_high_ph.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/high_salinity_high_ph.yaml
    role: Authoritative study graph
scope:
  description: Eight full-scale sulfur-removal reactors and two sampling runs from
    a single pilot installation in a 2018 survey.
  selection: The native definition includes industrial reactors used for biodesulfurization
    under saline alkaline conditions. The later GOLD example at Richmond is a photobioreactor
    with a different purpose. This study supplies independent evidence for the sulfur-removal
    example in the definition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7038eb7dcc
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/high_salinity_high_ph.yaml
  locator: Native identity and source attestation
  summary: The native definition includes industrial reactors used for biodesulfurization
    under saline alkaline conditions. The later GOLD example at Richmond is a photobioreactor
    with a different purpose. This study supplies independent evidence for the sulfur-removal
    example in the definition.
  snapshot_sha256: dfead12334fbf1a7689329f651881d82728985c7643b307c48c15d17d261a39d
  accessed_at: '2026-12-19T03:36:10.882127Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s00253-022-11771-y
  locator: Methods, study sites and sampling, and Table 1.
  summary: Gupta and colleagues compared samples from eight full-scale haloalkaline
    biodesulfurization reactors with two runs from one pilot installation. They analyzed
    three DNA extractions per sample.
  snapshot_sha256: 8c44f932828ee76a7bd70bdf5bee3397853ac4071d3459f629e38ca4d488e923
  accessed_at: '2026-12-19T03:36:10.882127Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s00253-022-11771-y
  locator: Results, amplicon diversity analyses, and Figure 1.
  summary: Across the ten sampled site or run conditions, bacterial community profiles
    differed by Bray–Curtis distance (PERMANOVA F = 13.98, P = 0.001). Within-sample
    Shannon diversity also differed among the samples (Kruskal–Wallis P = 0.001).
  snapshot_sha256: 8c44f932828ee76a7bd70bdf5bee3397853ac4071d3459f629e38ca4d488e923
  accessed_at: '2026-12-19T03:36:10.882127Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s00253-022-11771-y
  locator: Results, core community, and Figure 2A–B.
  summary: Of 444 observed amplicon sequence variants, 30 occurred in all sampled
    conditions. Together these variants accounted for 72–90% of the relative sequence
    abundance.
  snapshot_sha256: 8c44f932828ee76a7bd70bdf5bee3397853ac4071d3459f629e38ca4d488e923
  accessed_at: '2026-12-19T03:36:10.882127Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s00253-022-11771-y
  locator: Results, physicochemical parameters and community composition, and Figure
    6.
  summary: The survey reported associations with alkalinity (R² = 0.46), sulfate (0.30)
    and thiosulfate (0.24), each P < 0.05. These statistics describe covariation among
    samples in the redundancy analysis.
  snapshot_sha256: 8c44f932828ee76a7bd70bdf5bee3397853ac4071d3459f629e38ca4d488e923
  accessed_at: '2026-12-19T03:36:10.882127Z'
  support: supports
- evidence_id: E6
  kind: database
  reference: https://gold.jgi.doe.gov/download?mode=site_excel
  locator: Later specimen Gb0257555, node 7800
  summary: The exact later GOLD source path includes a Richmond photobioreactor. Its
    data are independent of the surveyed sulfur-removal facilities.
  snapshot_sha256: d6da577d1608dbd9b87b542ac4c53d905fb33af872b597ca7330ec9ddd59858c
  accessed_at: '2026-12-19T03:36:10.882127Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/high_salinity_high_ph.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7038eb7dcc
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/haloalkaline-reactor-community-across-industry-samples/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7038eb7dcc
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/haloalkaline-reactor-community-across-industry-samples/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/haloalkaline-reactor-community-across-industry-samples/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7038eb7dcc
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Community composition and physicochemical covariation across industrial haloalkaline
    bioreactors
  outcome: supported
  summary: Gupta and colleagues compared samples from eight full-scale haloalkaline
    biodesulfurization reactors with two runs from one pilot installation. They analyzed
    three DNA extractions per sample. Across the ten sampled site or run conditions,
    bacterial community profiles differed by Bray–Curtis distance (PERMANOVA F = 13.98,
    P = 0.001). Within-sample Shannon diversity also differed among the samples (Kruskal–Wallis
    P = 0.001). Of 444 observed amplicon sequence variants, 30 occurred in all sampled
    conditions. Together these variants accounted for 72–90% of the relative sequence
    abundance. The survey reported associations with alkalinity (R² = 0.46), sulfate
    (0.30) and thiosulfate (0.24), each P < 0.05. These statistics describe covariation
    among samples in the redundancy analysis.
  target_ids:
  - habitatmech:GOLD.7038eb7dcc
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: haloalkaline-reactor-community-across-industry-samples
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The haloalkaliphilic bioreactor lacks an original-source comparison of sampled
    microbial communities
  description: Gupta and colleagues compared samples from eight full-scale haloalkaline
    biodesulfurization reactors with two runs from one pilot installation. They analyzed
    three DNA extractions per sample. Across the ten sampled site or run conditions,
    bacterial community profiles differed by Bray–Curtis distance (PERMANOVA F = 13.98,
    P = 0.001). Within-sample Shannon diversity also differed among the samples (Kruskal–Wallis
    P = 0.001). Of 444 observed amplicon sequence variants, 30 occurred in all sampled
    conditions. Together these variants accounted for 72–90% of the relative sequence
    abundance. The survey reported associations with alkalinity (R² = 0.46), sulfate
    (0.30) and thiosulfate (0.24), each P < 0.05. These statistics describe covariation
    among samples in the redundancy analysis.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.7038eb7dcc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/high_salinity_high_ph.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the measured differences among samples, the shared community
    and the observed chemistry associations in the industrial sulfur-removal study.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the eight full-scale sites, two pilot runs and triplicate extractions in
    the original Methods.
  - Check the shared sequence variant counts and the relative-read denominator in
    Figure 2.
  - Check the reported RDA associations and sample-level PERMANOVA while preserving
    the observational design.
  target_ids:
  - habitatmech:GOLD.7038eb7dcc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/high_salinity_high_ph.yaml
    role: Authoritative study graph
limitations:
- The eight full-scale sites and two pilot runs differed in multiple respects. The
  design does not isolate the effect of any individual chemical variable.
- Triplicate DNA extractions are replicates of each sample. They do not increase the
  count of independent facilities. Sequence proportions do not measure cell numbers.
- The frozen GOLD path has zero direct assertions. Its later Richmond photobioreactor
  is a distinct installation. The survey did not sample the Richmond facility.
- The PMID and DOI in the existing definition notes do not establish this graph. Its
  scientific edges cite the original reactor survey.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T120143Z-high_salinity_high_ph
  relationship: follows_up
```
