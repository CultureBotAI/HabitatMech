# Fate of ammonium and nitrate tracers in Swiss Prealps forest bulk soil

- Review: 20261219T141427Z-swiss-prealps-temperate-forest-bulk-soil-nitrogen-tracer
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T14:13:00.295269Z
- Finished UTC: 2026-12-19T14:14:27.239404Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Following separate applications of labelled ammonium and nitrate in a temperate alluvial forest, extractable tracer declined during the first day. Recovery in microbial biomass showed little change over those hours. Over the following year, more of each tracer was recovered in the soil nitrogen fraction remaining after extractable and microbial nitrogen were subtracted.

## Scope And Provenance

Bulk soil in the 0–25 cm organo-mineral horizon of one calcareous Swiss Prealps alluvial forest.

Selection: The GOLD path and habitat definition identify temperate forest bulk soil. The authors separated roots and gravel from composited forest soil cores and explicitly used the measured bulk-soil pool to calculate tracer immobilization.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0d7a8b78b13ffc927df427a5842e015fc51d14ff.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.452b64e218 | data/habitats/terrestrial/bulk_soil__0af1a50e.yaml | generated | temperate forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.452b64e218 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.452b64e218 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.452b64e218 | The native validation passed. |

## Scientific And Domain Assessments

### Fate of ammonium and nitrate tracers in Swiss Prealps forest bulk soil

evidence: supported. Targets: habitatmech:GOLD.452b64e218.

Following separate applications of labelled ammonium and nitrate in a temperate alluvial forest, extractable tracer declined during the first day. Recovery in microbial biomass showed little change over those hours. Over the following year, more of each tracer was recovered in the soil nitrogen fraction remaining after extractable and microbial nitrogen were subtracted.

## Findings

### F1: Swiss Prealps field plots resolve the changing contributions of bulk-soil nitrogen pools

minor / open / confirmed; issue key: swiss-prealps-temperate-forest-bulk-soil-nitrogen-tracer.

Following separate applications of labelled ammonium and nitrate in a temperate alluvial forest, extractable tracer declined during the first day. Recovery in microbial biomass showed little change over those hours. Over the following year, more of each tracer was recovered in the soil nitrogen fraction remaining after extractable and microbial nitrogen were subtracted.

## Recommended Actions And Acceptance Checks

### ACT1

Add the replicated soil-pool tracer results with separate time windows and the operational definition of immobilization.

- Verify the two isotope forms, three plot replicates, layer and units.
- Preserve the high early variability and the limits of the calculated immobilized pool.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__0af1a50e.yaml; Native identity and source attestation | supports | The GOLD path and habitat definition identify temperate forest bulk soil. The authors separated roots and gravel from composited forest soil cores and explicitly used the measured bulk-soil pool to calculate tracer immobilization. |
| E2 | https://doi.org/10.2134/jeq2007.0563; Field Experiment and Laboratory Analyses, pp. 2013–2014 | supports | At 750 m in the Swiss Prealps, three plots each received labelled ammonium, labelled nitrate, or water. Each tracer supplied 1.25 kg N/ha in a single application. Three cores per plot and visit were composited by layer. Roots and gravel were sorted from the soil. The 0–25 cm organo-mineral horizon supplied the bulk-soil pools. |
| E3 | https://doi.org/10.2134/jeq2007.0563; First-day recovery and Figure 2, pp. 2015–2016 | supports | From hour 1 to hour 24, the extractable nitrogen pool fell from 50% to 5% of the applied ammonium label and from 60% to 12% of the applied nitrate label. Extraction covered ammonium, nitrate and dissolved organic nitrogen. Spatial variability was high and the estimated recovery across all sampled pools at hour 1 was about 150%. |
| E4 | https://doi.org/10.2134/jeq2007.0563; First-day recovery, Figure 2 and Table 3 | supports | At hour 1, microbial biomass contained 6% of the applied ammonium tracer and 13% of the nitrate tracer. The authors detected no overall time effect on microbial tracer recovery over the first day (P = 0.58). These pool measurements do not resolve turnover within the microbial community. |
| E5 | https://doi.org/10.2134/jeq2007.0563; First-day recovery, p. 2015 and Figure 2 | supports | In plots receiving labelled ammonium, 9% of the applied label appeared in extractable nitrate by hour 1 and 3% remained in that pool at hour 24. The labelled product supports nitrification. The experiment did not partition production and subsequent nitrate loss into separate rates. |
| E6 | https://doi.org/10.2134/jeq2007.0563; First-day recovery, p. 2016, Figure 2 and Table 3 | supports | The authors calculated immobilized soil nitrogen by subtracting extractable and microbial nitrogen from bulk soil nitrogen. Recovery in this residual fell from 57% to 11% of the applied ammonium tracer and from 53% to 14% of the applied nitrate tracer during the first day (time effect P = 0.03). |
| E7 | https://doi.org/10.2134/jeq2007.0563; Yearly recovery, pp. 2016–2017, Figure 5 and Table 3 | supports | Between day 1 and day 372, the calculated immobilized fraction increased from 11% to 37% of applied ammonium label and from 14% to 38% of nitrate label. Its calculation does not identify individual minerals, organic molecules or binding mechanisms. |
| E8 | https://doi.org/10.2134/jeq2007.0563; Yearly recovery and Figure 4, p. 2017 | supports | After one year, the 0–5 cm subhorizon held 34% of the applied ammonium tracer and 32% of the nitrate tracer. Recovery at 5–25 cm was 6% and 9%, respectively. These are percentages of the initial application from three replicate plots per tracer. |

## Limits And Additional Notes

- First-hour recovery across all measured pools exceeded the input estimate. Published recovery fractions have substantial spatial uncertainty.
- The immobilized pool is a difference calculation. The tracer study does not resolve its molecular or mineral forms.
- The site lies in one alluvial forest. Three cores per visit were combined within each plot.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T141427Z-swiss-prealps-temperate-forest-bulk-soil-nitrogen-tracer
kind: record
repository: CultureBotAI/HabitatMech
title: Fate of ammonium and nitrate tracers in Swiss Prealps forest bulk soil
started_at: '2026-12-19T14:13:00.295269Z'
finished_at: '2026-12-19T14:14:27.239404Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the source PDF against the experimental design, the
    first-day and year-long observations, Figures 2, 4 and 5, and the repeated-measures
    tests in Table 3.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Following separate applications of labelled ammonium and nitrate in a temperate
  alluvial forest, extractable tracer declined during the first day. Recovery in microbial
  biomass showed little change over those hours. Over the following year, more of
  each tracer was recovered in the soil nitrogen fraction remaining after extractable
  and microbial nitrogen were subtracted.
source:
  git_revision: 0d7a8b78b13ffc927df427a5842e015fc51d14ff
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
    sha256: 2b31c90ebec911877490e48dbb2cae865387bec65d27f0da72d2bd27f00d31ef
    role: target
  - path: reviews/structured/20261218T061702Z-zhaotuan-temperate-forest-bulk-soil-biomass/review.yaml
    sha256: 47affa5275731f634b9e5ace26e3d2d8aa401e230e7ff8e2c2fdcbf35a3cfecd
    role: context
targets:
- target_id: habitatmech:GOLD.452b64e218
  label: temperate forest bulk soil
  path: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Authoritative study graph
scope:
  description: Bulk soil in the 0–25 cm organo-mineral horizon of one calcareous Swiss
    Prealps alluvial forest.
  selection: The GOLD path and habitat definition identify temperate forest bulk soil.
    The authors separated roots and gravel from composited forest soil cores and explicitly
    used the measured bulk-soil pool to calculate tracer immobilization.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.452b64e218
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
  locator: Native identity and source attestation
  summary: The GOLD path and habitat definition identify temperate forest bulk soil.
    The authors separated roots and gravel from composited forest soil cores and explicitly
    used the measured bulk-soil pool to calculate tracer immobilization.
  snapshot_sha256: 2b31c90ebec911877490e48dbb2cae865387bec65d27f0da72d2bd27f00d31ef
  accessed_at: '2026-12-19T14:14:27.239404Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2007.0563
  locator: Field Experiment and Laboratory Analyses, pp. 2013–2014
  summary: At 750 m in the Swiss Prealps, three plots each received labelled ammonium,
    labelled nitrate, or water. Each tracer supplied 1.25 kg N/ha in a single application.
    Three cores per plot and visit were composited by layer. Roots and gravel were
    sorted from the soil. The 0–25 cm organo-mineral horizon supplied the bulk-soil
    pools.
  snapshot_sha256: 03225edfa93f4a90fca2c45cec18ac34e3718c9b3a3e47186b7b451c293667dd
  accessed_at: '2026-12-19T14:14:27.239404Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2007.0563
  locator: First-day recovery and Figure 2, pp. 2015–2016
  summary: From hour 1 to hour 24, the extractable nitrogen pool fell from 50% to
    5% of the applied ammonium label and from 60% to 12% of the applied nitrate label.
    Extraction covered ammonium, nitrate and dissolved organic nitrogen. Spatial variability
    was high and the estimated recovery across all sampled pools at hour 1 was about
    150%.
  snapshot_sha256: 03225edfa93f4a90fca2c45cec18ac34e3718c9b3a3e47186b7b451c293667dd
  accessed_at: '2026-12-19T14:14:27.239404Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2007.0563
  locator: First-day recovery, Figure 2 and Table 3
  summary: At hour 1, microbial biomass contained 6% of the applied ammonium tracer
    and 13% of the nitrate tracer. The authors detected no overall time effect on
    microbial tracer recovery over the first day (P = 0.58). These pool measurements
    do not resolve turnover within the microbial community.
  snapshot_sha256: 03225edfa93f4a90fca2c45cec18ac34e3718c9b3a3e47186b7b451c293667dd
  accessed_at: '2026-12-19T14:14:27.239404Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2007.0563
  locator: First-day recovery, p. 2015 and Figure 2
  summary: In plots receiving labelled ammonium, 9% of the applied label appeared
    in extractable nitrate by hour 1 and 3% remained in that pool at hour 24. The
    labelled product supports nitrification. The experiment did not partition production
    and subsequent nitrate loss into separate rates.
  snapshot_sha256: 03225edfa93f4a90fca2c45cec18ac34e3718c9b3a3e47186b7b451c293667dd
  accessed_at: '2026-12-19T14:14:27.239404Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2007.0563
  locator: First-day recovery, p. 2016, Figure 2 and Table 3
  summary: The authors calculated immobilized soil nitrogen by subtracting extractable
    and microbial nitrogen from bulk soil nitrogen. Recovery in this residual fell
    from 57% to 11% of the applied ammonium tracer and from 53% to 14% of the applied
    nitrate tracer during the first day (time effect P = 0.03).
  snapshot_sha256: 03225edfa93f4a90fca2c45cec18ac34e3718c9b3a3e47186b7b451c293667dd
  accessed_at: '2026-12-19T14:14:27.239404Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2007.0563
  locator: Yearly recovery, pp. 2016–2017, Figure 5 and Table 3
  summary: Between day 1 and day 372, the calculated immobilized fraction increased
    from 11% to 37% of applied ammonium label and from 14% to 38% of nitrate label.
    Its calculation does not identify individual minerals, organic molecules or binding
    mechanisms.
  snapshot_sha256: 03225edfa93f4a90fca2c45cec18ac34e3718c9b3a3e47186b7b451c293667dd
  accessed_at: '2026-12-19T14:14:27.239404Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.2134/jeq2007.0563
  locator: Yearly recovery and Figure 4, p. 2017
  summary: After one year, the 0–5 cm subhorizon held 34% of the applied ammonium
    tracer and 32% of the nitrate tracer. Recovery at 5–25 cm was 6% and 9%, respectively.
    These are percentages of the initial application from three replicate plots per
    tracer.
  snapshot_sha256: 03225edfa93f4a90fca2c45cec18ac34e3718c9b3a3e47186b7b451c293667dd
  accessed_at: '2026-12-19T14:14:27.239404Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.452b64e218
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/swiss-prealps-temperate-forest-bulk-soil-nitrogen-tracer/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.452b64e218
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/swiss-prealps-temperate-forest-bulk-soil-nitrogen-tracer/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/swiss-prealps-temperate-forest-bulk-soil-nitrogen-tracer/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.452b64e218
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Fate of ammonium and nitrate tracers in Swiss Prealps forest bulk soil
  outcome: supported
  summary: Following separate applications of labelled ammonium and nitrate in a temperate
    alluvial forest, extractable tracer declined during the first day. Recovery in
    microbial biomass showed little change over those hours. Over the following year,
    more of each tracer was recovered in the soil nitrogen fraction remaining after
    extractable and microbial nitrogen were subtracted.
  target_ids:
  - habitatmech:GOLD.452b64e218
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: swiss-prealps-temperate-forest-bulk-soil-nitrogen-tracer
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Swiss Prealps field plots resolve the changing contributions of bulk-soil
    nitrogen pools
  description: Following separate applications of labelled ammonium and nitrate in
    a temperate alluvial forest, extractable tracer declined during the first day.
    Recovery in microbial biomass showed little change over those hours. Over the
    following year, more of each tracer was recovered in the soil nitrogen fraction
    remaining after extractable and microbial nitrogen were subtracted.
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
  - E8
  target_ids:
  - habitatmech:GOLD.452b64e218
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the replicated soil-pool tracer results with separate time windows
    and the operational definition of immobilization.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the two isotope forms, three plot replicates, layer and units.
  - Preserve the high early variability and the limits of the calculated immobilized
    pool.
  target_ids:
  - habitatmech:GOLD.452b64e218
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Authoritative study graph
limitations:
- First-hour recovery across all measured pools exceeded the input estimate. Published
  recovery fractions have substantial spatial uncertainty.
- The immobilized pool is a difference calculation. The tracer study does not resolve
  its molecular or mineral forms.
- The site lies in one alluvial forest. Three cores per visit were combined within
  each plot.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T061702Z-zhaotuan-temperate-forest-bulk-soil-biomass
  relationship: The existing evidence for this owner concerns independent forest gap,
    carbon dioxide and tree-girdling studies.
```
