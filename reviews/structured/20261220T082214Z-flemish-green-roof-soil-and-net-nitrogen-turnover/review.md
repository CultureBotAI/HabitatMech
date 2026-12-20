# Net nitrogen mineralization and nitrification in soil from twelve Flemish green roofs

- Review: 20261220T082214Z-flemish-green-roof-soil-and-net-nitrogen-turnover
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T08:18:22.757189Z
- Finished UTC: 2026-12-20T08:22:14.481245Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Extractable mineral nitrogen and nitrate increased on average in the 28-day assays of each roof's sampled substrate. Rates varied within and among roofs, and the published discussion reports that vegetation type did not explain that variation.

## Scope And Provenance

Steenaerts et al. measured changes in extractable inorganic nitrogen in sampled green roof soil under common aerobic laboratory conditions. Repeated field sampling furnished roof-level summaries for twelve established roofs in Antwerp, Ghent and Hasselt.

Selection: Steenaerts et al. sampled the upper 6 cm of substrate, or the available thickness on shallower roofs. They removed roots and compared subsamples before and after a 28-day aerobic incubation. Twelve established roofs were sampled across four seasons. In spring 2019 three plots per accessible roof were sampled and roof 11 was inaccessible. In summer, autumn and winter four plots per roof were sampled. Table 2 labels its within-roof means across seasons n = 16. That number does not agree with the sampling schedule.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f0ee0b885b904f7094b771f0a8a8250a5caca92d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5d6193a7b8 | data/habitats/terrestrial/green_roof.yaml | generated | green roof soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |

## Scientific And Domain Assessments

### How much extractable inorganic nitrogen and nitrate accumulated in the common assay of substrate from each established green roof?

evidence: supported. Targets: habitatmech:GOLD.5d6193a7b8.

Extractable mineral nitrogen and nitrate increased on average in the 28-day assays of each roof's sampled substrate. Rates varied within and among roofs, and the published discussion reports that vegetation type did not explain that variation.

## Findings

### F1: The five existing soil studies do not give net nitrogen mineralization and nitrification measured on these established Flemish roofs.

minor / open / confirmed; issue key: flemish-green-roof-soil-and-net-nitrogen-turnover.

The authors measured changes in extractable inorganic nitrogen in a common assay of roof soil. These outcomes provide a qualified measurement of substrate nitrogen turnover.

## Recommended Actions And Acceptance Checks

### ACT1

Add the sampled material, assay duration and separate net mineralization and nitrification observations, with the actual units and within-roof sampling limitations.

- Confirm original final published rows, units and standard deviations for the two separate mineral nitrogen outcomes, and retain the row-specific qualification.
- Verify roof counts, sites, sampled material, season and plot replication, model exclusion and availability of individual observations.
- Preserve the previously curated five graphs, raw-source attestations and all prior history while adding the qualified net nitrogen measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/green_roof.yaml; Habitat definition, source assertions and five previously curated studies | supports | Steenaerts et al. measured changes in extractable inorganic nitrogen in sampled green roof soil under common aerobic laboratory conditions. Repeated field sampling furnished roof-level summaries for twelve established roofs in Antwerp, Ghent and Hasselt. |
| E2 | https://doi.org/10.1007/s11252-025-01898-x; Materials and Methods, Study site and green roof characteristics and Sample collection and analyses, pp. 3–5; Table 1 and Table 2 caption, pp. 3 and 6 | supports | Steenaerts et al. sampled the upper 6 cm of substrate, or the available thickness on shallower roofs. They removed roots and compared subsamples before and after a 28-day aerobic incubation. Twelve established roofs were sampled across four seasons. In spring 2019 three plots per accessible roof were sampled and roof 11 was inaccessible. In summer, autumn and winter four plots per roof were sampled. Table 2 labels its within-roof means across seasons n = 16. That number does not agree with the sampling schedule. |
| E3 | https://doi.org/10.1007/s11252-025-01898-x; Materials and methods pp. 4–5, calculation of mineralization; Results p. 6, Table 2 N-mineralization column and note on the excluded roof p. 5 | supports | The change in extractable ammonium-N plus nitrate-N over 28 days provided net N mineralization. Table 2 gives means ± SD of 0.16 ± 0.29 for roof D-NF-2015-4 and 1.44 ± 1.18 for S-F-2014-10, in mg N per kg soil per day. D-F-2009-11 gave 2.00 ± 1.60 and appears in the descriptive table although the authors excluded that roof from modeling. The values summarize samples within individual roofs. |
| E4 | https://doi.org/10.1007/s11252-025-01898-x; Materials and methods pp. 4–5, nitrate calculation; Results p. 6, Table 2 Net nitrification column; Nitrogen and phosphorus discussion p. 8 | supports | Net nitrate-N accumulation was 0.18 ± 0.28 at D-NF-2015-4 and 1.53 ± 1.25 at S-F-2014-10 in mg N per kg soil per day (mean ± SD, Table 2). The excluded D-F-2009-11 row gives 2.10 ± 1.60. The Results give 1.45 as an upper value, while two retained rows exceed it. The authors report that vegetation type did not explain the variation in either net rate. The assay did not partition gross nitrogen production and consumption or identify microbial contributors. |

## Limits And Additional Notes

- The twelve roofs were independent field settings; sampling dates and plots within a roof contributed to its mean. Vegetation, substrate composition and maintenance history differed among roofs without a randomized treatment.
- The net rates use changes in extractable nitrogen divided by incubation time. They do not measure gross microbial transformation or external field nitrogen losses.
- Table 2 prints a general n of 16 per roof. The Methods imply at most 15 sampled plots on the eleven roofs accessible in spring and 12 on the remaining one. The original reports no separate sample count for each tabulated rate.
- Table 2 includes the high D-F-2009-11 values despite the modeling exclusion. The reported maximum net nitrification in the Results is smaller than two retained table means.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T082214Z-flemish-green-roof-soil-and-net-nitrogen-turnover
kind: record
repository: CultureBotAI/HabitatMech
title: Net nitrogen mineralization and nitrification in soil from twelve Flemish green
  roofs
started_at: '2026-12-20T08:18:22.757189Z'
finished_at: '2026-12-20T08:22:14.481245Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published article deposited at the University of Liège.
    Checked the field sampling schedule, incubation calculations, stated data availability
    and reported analytes separately. Transcribed both nitrogen rate columns in Table
    2 and compared the summary ranges and model inclusion with those rows.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Extractable mineral nitrogen and nitrate increased on average in the 28-day
  assays of each roof's sampled substrate. Rates varied within and among roofs, and
  the published discussion reports that vegetation type did not explain that variation.
source:
  git_revision: f0ee0b885b904f7094b771f0a8a8250a5caca92d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/green_roof.yaml
    sha256: 8afa3ff043881ed49e832885f1bd1b3b5aa754bd9b342a59b016af41ec530441
    role: target
  - path: reviews/structured/20261219T162456Z-paris-roof-soil-material-comparison/review.yaml
    sha256: 72b3976de3322043188ed6292680f61df79de2a284def95bc84a4b055ab8da81
    role: context
targets:
- target_id: habitatmech:GOLD.5d6193a7b8
  label: green roof soil
  path: data/habitats/terrestrial/green_roof.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
scope:
  description: Steenaerts et al. measured changes in extractable inorganic nitrogen
    in sampled green roof soil under common aerobic laboratory conditions. Repeated
    field sampling furnished roof-level summaries for twelve established roofs in
    Antwerp, Ghent and Hasselt.
  selection: Steenaerts et al. sampled the upper 6 cm of substrate, or the available
    thickness on shallower roofs. They removed roots and compared subsamples before
    and after a 28-day aerobic incubation. Twelve established roofs were sampled across
    four seasons. In spring 2019 three plots per accessible roof were sampled and
    roof 11 was inaccessible. In summer, autumn and winter four plots per roof were
    sampled. Table 2 labels its within-roof means across seasons n = 16. That number
    does not agree with the sampling schedule.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5d6193a7b8
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/green_roof.yaml
  locator: Habitat definition, source assertions and five previously curated studies
  summary: Steenaerts et al. measured changes in extractable inorganic nitrogen in
    sampled green roof soil under common aerobic laboratory conditions. Repeated field
    sampling furnished roof-level summaries for twelve established roofs in Antwerp,
    Ghent and Hasselt.
  snapshot_sha256: 8afa3ff043881ed49e832885f1bd1b3b5aa754bd9b342a59b016af41ec530441
  accessed_at: '2026-12-20T08:22:14.481245Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s11252-025-01898-x
  locator: Materials and Methods, Study site and green roof characteristics and Sample
    collection and analyses, pp. 3–5; Table 1 and Table 2 caption, pp. 3 and 6
  summary: Steenaerts et al. sampled the upper 6 cm of substrate, or the available
    thickness on shallower roofs. They removed roots and compared subsamples before
    and after a 28-day aerobic incubation. Twelve established roofs were sampled across
    four seasons. In spring 2019 three plots per accessible roof were sampled and
    roof 11 was inaccessible. In summer, autumn and winter four plots per roof were
    sampled. Table 2 labels its within-roof means across seasons n = 16. That number
    does not agree with the sampling schedule.
  snapshot_sha256: b81bb0d152abb6d2c8a313f96a6c39c0042006901ce87adb3441e772a84d5457
  accessed_at: '2026-12-20T08:22:14.481245Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11252-025-01898-x
  locator: Materials and methods pp. 4–5, calculation of mineralization; Results p.
    6, Table 2 N-mineralization column and note on the excluded roof p. 5
  summary: The change in extractable ammonium-N plus nitrate-N over 28 days provided
    net N mineralization. Table 2 gives means ± SD of 0.16 ± 0.29 for roof D-NF-2015-4
    and 1.44 ± 1.18 for S-F-2014-10, in mg N per kg soil per day. D-F-2009-11 gave
    2.00 ± 1.60 and appears in the descriptive table although the authors excluded
    that roof from modeling. The values summarize samples within individual roofs.
  snapshot_sha256: 4e0697f18e79f83d213e90f55a0a29333a77f6862ce0ac5c4045e2b6c7fb6e4c
  accessed_at: '2026-12-20T08:22:14.481245Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s11252-025-01898-x
  locator: Materials and methods pp. 4–5, nitrate calculation; Results p. 6, Table
    2 Net nitrification column; Nitrogen and phosphorus discussion p. 8
  summary: Net nitrate-N accumulation was 0.18 ± 0.28 at D-NF-2015-4 and 1.53 ± 1.25
    at S-F-2014-10 in mg N per kg soil per day (mean ± SD, Table 2). The excluded
    D-F-2009-11 row gives 2.10 ± 1.60. The Results give 1.45 as an upper value, while
    two retained rows exceed it. The authors report that vegetation type did not explain
    the variation in either net rate. The assay did not partition gross nitrogen production
    and consumption or identify microbial contributors.
  snapshot_sha256: 4e0697f18e79f83d213e90f55a0a29333a77f6862ce0ac5c4045e2b6c7fb6e4c
  accessed_at: '2026-12-20T08:22:14.481245Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/green_roof.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/flemish-green-roof-soil-and-net-nitrogen-turnover/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/flemish-green-roof-soil-and-net-nitrogen-turnover/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/flemish-green-roof-soil-and-net-nitrogen-turnover/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How much extractable inorganic nitrogen and nitrate accumulated in the common
    assay of substrate from each established green roof?
  outcome: supported
  summary: Extractable mineral nitrogen and nitrate increased on average in the 28-day
    assays of each roof's sampled substrate. Rates varied within and among roofs,
    and the published discussion reports that vegetation type did not explain that
    variation.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: flemish-green-roof-soil-and-net-nitrogen-turnover
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The five existing soil studies do not give net nitrogen mineralization and
    nitrification measured on these established Flemish roofs.
  description: The authors measured changes in extractable inorganic nitrogen in a
    common assay of roof soil. These outcomes provide a qualified measurement of substrate
    nitrogen turnover.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the sampled material, assay duration and separate net mineralization
    and nitrification observations, with the actual units and within-roof sampling
    limitations.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm original final published rows, units and standard deviations for the two
    separate mineral nitrogen outcomes, and retain the row-specific qualification.
  - Verify roof counts, sites, sampled material, season and plot replication, model
    exclusion and availability of individual observations.
  - Preserve the previously curated five graphs, raw-source attestations and all prior
    history while adding the qualified net nitrogen measurements.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
limitations:
- The twelve roofs were independent field settings; sampling dates and plots within
  a roof contributed to its mean. Vegetation, substrate composition and maintenance
  history differed among roofs without a randomized treatment.
- The net rates use changes in extractable nitrogen divided by incubation time. They
  do not measure gross microbial transformation or external field nitrogen losses.
- Table 2 prints a general n of 16 per roof. The Methods imply at most 15 sampled
  plots on the eleven roofs accessible in spring and 12 on the remaining one. The
  original reports no separate sample count for each tabulated rate.
- Table 2 includes the high D-F-2009-11 values despite the modeling exclusion. The
  reported maximum net nitrification in the Results is smaller than two retained table
  means.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T162456Z-paris-roof-soil-material-comparison
  relationship: follows_up
```
