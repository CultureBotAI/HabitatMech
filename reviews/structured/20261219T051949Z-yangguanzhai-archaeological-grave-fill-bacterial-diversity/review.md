# Bacterial richness and diversity in the archaeological fill of Yangguanzhai grave M277

- Review: 20261219T051949Z-yangguanzhai-archaeological-grave-fill-bacterial-diversity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T05:18:01.253645Z
- Finished UTC: 2026-12-19T05:19:49.490457Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Three samples apiece from two levels of M277 grave fill yielded overlapping bacterial communities. Pooled sequence-cluster counts differed between the levels, while the authors reported no significant richness or diversity difference among the study sampling points.

## Scope And Provenance

Individual and pooled bacterial community measurements from two levels of excavated mineral fill in a single archaeological grave.

Selection: The native GOLD path explicitly maps to a sediment within a burial site. Table 1 documents material obtained from two levels of exposed tomb fill in one field excavation. The current record has geochemical and physical measurements but no field bacterial-community measurements on the fill.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c0d53f118ca0e81cac58db8eb879c24ca1e67d14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f2b3898665 | data/habitats/terrestrial/sediment__a0cc022c.yaml | generated | gravesite sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f2b3898665 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f2b3898665 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f2b3898665 | The native validation passed. |

## Scientific And Domain Assessments

### Bacterial richness and diversity in the archaeological fill of Yangguanzhai grave M277

evidence: supported. Targets: habitatmech:GOLD.f2b3898665.

At Yangguanzhai Cemetery in Shaanxi, Wei and colleagues sampled the earthen fill exposed during excavation of M277. Table 1 identifies three samples 20 cm from the burial opening and three at 30 cm. The cemetery dates to approximately 5,600–4,900 years ago. These six spatial samples belong to one archaeological deposit. The DNA measurements describe the fill at sampling, and do not date the organisms. In Table 2, observed bacterial operational taxonomic unit counts for M277.1 samples a, b and c at 20 cm were 987, 837 and 1,235. At 30 cm the M277.2 counts were 1,189, 1,066 and 1,102. The descriptive group means were 1,019.7 and 1,119.0 clusters per sample. The authors clustered sequence reads at 97% similarity. Chao1 estimated mean richness of 1,084.3 and 1,187.3 from the same samples. Shannon diversity for the 20 cm samples was 6.922, 7.512 and 7.697. At 30 cm it was 7.663, 6.880 and 7.256. The arithmetic means were 7.377 and 7.266. The Discussion reports no significant alpha-diversity or richness difference among sampling points across the study. It gives no separate P value or uncertainty interval for the two fill levels. Pooling the three samples at each depth, the authors reported 1,596 bacterial sequence clusters at 20 cm and 1,782 at 30 cm. The four overlapping regions of the two corresponding sets in Fig. 5 contain 144, 38, 364 and 734 clusters, summing to 1,280 shared between these fill levels. The pooled counts describe membership across samples and differ from mean within-sample richness. No test of this overlap is reported.

## Findings

### F1: No earlier graph measures the bacterial community in actual sampled gravesite sediment

minor / open / confirmed; issue key: yangguanzhai-archaeological-grave-fill-bacterial-diversity.

Three samples apiece from two levels of M277 grave fill yielded overlapping bacterial communities. Pooled sequence-cluster counts differed between the levels, while the authors reported no significant richness or diversity difference among the study sampling points.

## Recommended Actions And Acceptance Checks

### ACT1

Add within-sample richness and diversity plus between-level membership overlap for the sampled fill.

- Retain only the six M277 earthen-fill samples in the quantitative contrast.
- Distinguish the per-sample observed counts and Shannon indices from the pooled memberships.
- Keep the reported null at the overall scope of the publication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sediment__a0cc022c.yaml; GOLD ecosystem 6163, native definition and sediment parent; prior graphs | supports | The two preceding graphs address a burial-model response and the geochemistry of Gannì chamber fill. |
| E2 | https://doi.org/10.3389/fmicb.2022.845870; Sample Collection, Table 1, rows M277.1.a–c and M277.2.a–c, study locality and archaeological context | supports | At Yangguanzhai Cemetery in Shaanxi, Wei and colleagues sampled the earthen fill exposed during excavation of M277. Table 1 identifies three samples 20 cm from the burial opening and three at 30 cm. The cemetery dates to approximately 5,600–4,900 years ago. These six spatial samples belong to one archaeological deposit. The DNA measurements describe the fill at sampling, and do not date the organisms. |
| E3 | https://doi.org/10.3389/fmicb.2022.845870; Table 2, observed-species and Chao1 columns, six M277.1 and M277.2 fill samples; Data Analysis | supports | In Table 2, observed bacterial operational taxonomic unit counts for M277.1 samples a, b and c at 20 cm were 987, 837 and 1,235. At 30 cm the M277.2 counts were 1,189, 1,066 and 1,102. The descriptive group means were 1,019.7 and 1,119.0 clusters per sample. The authors clustered sequence reads at 97% similarity. Chao1 estimated mean richness of 1,084.3 and 1,187.3 from the same samples. |
| E4 | https://doi.org/10.3389/fmicb.2022.845870; Table 2, six M277.1 and M277.2 Shannon rows; Discussion, Difference Analysis of Bacteria in Different Positions of M277 | supports | Shannon diversity for the 20 cm samples was 6.922, 7.512 and 7.697. At 30 cm it was 7.663, 6.880 and 7.256. The arithmetic means were 7.377 and 7.266. The Discussion reports no significant alpha-diversity or richness difference among sampling points across the study. It gives no separate P value or uncertainty interval for the two fill levels. |
| E5 | https://doi.org/10.3389/fmicb.2022.845870; Fig. 5 and Operational Taxonomic Units Clustering Analysis, M277.1 and M277.2 pooled sets and their overlap | supports | Pooling the three samples at each depth, the authors reported 1,596 bacterial sequence clusters at 20 cm and 1,782 at 30 cm. The four overlapping regions of the two corresponding sets in Fig. 5 contain 144, 38, 364 and 734 clusters, summing to 1,280 shared between these fill levels. The pooled counts describe membership across samples and differ from mean within-sample richness. No test of this overlap is reported. |

## Limits And Additional Notes

- These two sets of three fill samples were recovered in the same excavated grave. The depth comparison is observational, and the date of the deposit does not date the measured DNA.
- The reported nonsignificant alpha-diversity and richness comparison covers the sampling points overall. No separate inference was supplied for these two depths.
- The results use clusters at 97% sequence similarity. Pooling increases the number of distinct observed clusters and gives a different denominator from counts per sample. The authors provided no environmental intervention in these fill samples.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T051949Z-yangguanzhai-archaeological-grave-fill-bacterial-diversity
kind: record
repository: CultureBotAI/HabitatMech
title: Bacterial richness and diversity in the archaeological fill of Yangguanzhai
  grave M277
started_at: '2026-12-19T05:18:01.253645Z'
finished_at: '2026-12-19T05:19:49.490457Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the six field sample identifiers and numerical
    measurements, the group-level null and the separate pooled counts. The overlap
    was recalculated from the original labeled figure.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Three samples apiece from two levels of M277 grave fill yielded overlapping
  bacterial communities. Pooled sequence-cluster counts differed between the levels,
  while the authors reported no significant richness or diversity difference among
  the study sampling points.
source:
  git_revision: c0d53f118ca0e81cac58db8eb879c24ca1e67d14
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sediment__a0cc022c.yaml
    sha256: dfa76d6731943c623a1fe62c32190242193739c8ef3087f2734dccbbb042e0c2
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T063857Z-ganni-gravesite-sediment-and-marl-carbonate/review.yaml
    sha256: 385326877b75330d265d887f7079811ca67c07d606df2f11a5e56fee608a170d
    role: context
targets:
- target_id: habitatmech:GOLD.f2b3898665
  label: gravesite sediment
  path: data/habitats/terrestrial/sediment__a0cc022c.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a0cc022c.yaml
    role: Authoritative study graph
scope:
  description: Individual and pooled bacterial community measurements from two levels
    of excavated mineral fill in a single archaeological grave.
  selection: The native GOLD path explicitly maps to a sediment within a burial site.
    Table 1 documents material obtained from two levels of exposed tomb fill in one
    field excavation. The current record has geochemical and physical measurements
    but no field bacterial-community measurements on the fill.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f2b3898665
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sediment__a0cc022c.yaml
  locator: GOLD ecosystem 6163, native definition and sediment parent; prior graphs
  summary: The two preceding graphs address a burial-model response and the geochemistry
    of Gannì chamber fill.
  snapshot_sha256: dfa76d6731943c623a1fe62c32190242193739c8ef3087f2734dccbbb042e0c2
  accessed_at: '2026-12-19T05:19:49.490457Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2022.845870
  locator: Sample Collection, Table 1, rows M277.1.a–c and M277.2.a–c, study locality
    and archaeological context
  summary: At Yangguanzhai Cemetery in Shaanxi, Wei and colleagues sampled the earthen
    fill exposed during excavation of M277. Table 1 identifies three samples 20 cm
    from the burial opening and three at 30 cm. The cemetery dates to approximately
    5,600–4,900 years ago. These six spatial samples belong to one archaeological
    deposit. The DNA measurements describe the fill at sampling, and do not date the
    organisms.
  snapshot_sha256: 06f375d9d4c327379df29bb43f2391ddf3681702150ce2048f7d0d7029a8acd8
  accessed_at: '2026-12-19T05:19:49.490457Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2022.845870
  locator: Table 2, observed-species and Chao1 columns, six M277.1 and M277.2 fill
    samples; Data Analysis
  summary: In Table 2, observed bacterial operational taxonomic unit counts for M277.1
    samples a, b and c at 20 cm were 987, 837 and 1,235. At 30 cm the M277.2 counts
    were 1,189, 1,066 and 1,102. The descriptive group means were 1,019.7 and 1,119.0
    clusters per sample. The authors clustered sequence reads at 97% similarity. Chao1
    estimated mean richness of 1,084.3 and 1,187.3 from the same samples.
  snapshot_sha256: 6e2fe5e511432d7da4acc5015404141bde38a6169b23460975b1fd7e78e63b63
  accessed_at: '2026-12-19T05:19:49.490457Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2022.845870
  locator: Table 2, six M277.1 and M277.2 Shannon rows; Discussion, Difference Analysis
    of Bacteria in Different Positions of M277
  summary: Shannon diversity for the 20 cm samples was 6.922, 7.512 and 7.697. At
    30 cm it was 7.663, 6.880 and 7.256. The arithmetic means were 7.377 and 7.266.
    The Discussion reports no significant alpha-diversity or richness difference among
    sampling points across the study. It gives no separate P value or uncertainty
    interval for the two fill levels.
  snapshot_sha256: 6e2fe5e511432d7da4acc5015404141bde38a6169b23460975b1fd7e78e63b63
  accessed_at: '2026-12-19T05:19:49.490457Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2022.845870
  locator: Fig. 5 and Operational Taxonomic Units Clustering Analysis, M277.1 and
    M277.2 pooled sets and their overlap
  summary: Pooling the three samples at each depth, the authors reported 1,596 bacterial
    sequence clusters at 20 cm and 1,782 at 30 cm. The four overlapping regions of
    the two corresponding sets in Fig. 5 contain 144, 38, 364 and 734 clusters, summing
    to 1,280 shared between these fill levels. The pooled counts describe membership
    across samples and differ from mean within-sample richness. No test of this overlap
    is reported.
  snapshot_sha256: 06f375d9d4c327379df29bb43f2391ddf3681702150ce2048f7d0d7029a8acd8
  accessed_at: '2026-12-19T05:19:49.490457Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sediment__a0cc022c.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f2b3898665
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/yangguanzhai-archaeological-grave-fill-bacterial-diversity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f2b3898665
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/yangguanzhai-archaeological-grave-fill-bacterial-diversity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/yangguanzhai-archaeological-grave-fill-bacterial-diversity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f2b3898665
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bacterial richness and diversity in the archaeological fill of Yangguanzhai
    grave M277
  outcome: supported
  summary: At Yangguanzhai Cemetery in Shaanxi, Wei and colleagues sampled the earthen
    fill exposed during excavation of M277. Table 1 identifies three samples 20 cm
    from the burial opening and three at 30 cm. The cemetery dates to approximately
    5,600–4,900 years ago. These six spatial samples belong to one archaeological
    deposit. The DNA measurements describe the fill at sampling, and do not date the
    organisms. In Table 2, observed bacterial operational taxonomic unit counts for
    M277.1 samples a, b and c at 20 cm were 987, 837 and 1,235. At 30 cm the M277.2
    counts were 1,189, 1,066 and 1,102. The descriptive group means were 1,019.7 and
    1,119.0 clusters per sample. The authors clustered sequence reads at 97% similarity.
    Chao1 estimated mean richness of 1,084.3 and 1,187.3 from the same samples. Shannon
    diversity for the 20 cm samples was 6.922, 7.512 and 7.697. At 30 cm it was 7.663,
    6.880 and 7.256. The arithmetic means were 7.377 and 7.266. The Discussion reports
    no significant alpha-diversity or richness difference among sampling points across
    the study. It gives no separate P value or uncertainty interval for the two fill
    levels. Pooling the three samples at each depth, the authors reported 1,596 bacterial
    sequence clusters at 20 cm and 1,782 at 30 cm. The four overlapping regions of
    the two corresponding sets in Fig. 5 contain 144, 38, 364 and 734 clusters, summing
    to 1,280 shared between these fill levels. The pooled counts describe membership
    across samples and differ from mean within-sample richness. No test of this overlap
    is reported.
  target_ids:
  - habitatmech:GOLD.f2b3898665
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: yangguanzhai-archaeological-grave-fill-bacterial-diversity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: No earlier graph measures the bacterial community in actual sampled gravesite
    sediment
  description: Three samples apiece from two levels of M277 grave fill yielded overlapping
    bacterial communities. Pooled sequence-cluster counts differed between the levels,
    while the authors reported no significant richness or diversity difference among
    the study sampling points.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.f2b3898665
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a0cc022c.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add within-sample richness and diversity plus between-level membership
    overlap for the sampled fill.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain only the six M277 earthen-fill samples in the quantitative contrast.
  - Distinguish the per-sample observed counts and Shannon indices from the pooled
    memberships.
  - Keep the reported null at the overall scope of the publication.
  target_ids:
  - habitatmech:GOLD.f2b3898665
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a0cc022c.yaml
    role: Authoritative study graph
limitations:
- These two sets of three fill samples were recovered in the same excavated grave.
  The depth comparison is observational, and the date of the deposit does not date
  the measured DNA.
- The reported nonsignificant alpha-diversity and richness comparison covers the sampling
  points overall. No separate inference was supplied for these two depths.
- The results use clusters at 97% sequence similarity. Pooling increases the number
  of distinct observed clusters and gives a different denominator from counts per
  sample. The authors provided no environmental intervention in these fill samples.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T063857Z-ganni-gravesite-sediment-and-marl-carbonate
  relationship: follows_up
```
