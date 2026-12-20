# Respiration per unit microbial biomass and lignite-derived CO₂ in Lusatian surface mine spoil

- Review: 20261220T093857Z-lusatian-surface-mine-overburden-and-microbial-carbon-turnover
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T09:37:17.786939Z
- Finished UTC: 2026-12-20T09:38:57.465848Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In ash-amended and fertilized fresh overburden, respiration per unit microbial biomass C declined from 123.5 to 7.9 mg CO₂-C g⁻¹ microbial biomass C d⁻¹. Natural radiocarbon in trapped CO₂ gave estimated lignite-derived shares of 60.7%, 50.5% and 26.7% at months 6, 12 and 16.

## Scope And Provenance

Two reports of one 16-month incubation examined fresh lignite-bearing regolith collected from a Lusatian open-cast spoil bank. Ratios of respiration to extracted microbial biomass and estimates of the source of carbon in trapped CO₂ used different measurements and denominators.

Selection: The authors sampled freshly deposited lignite-bearing overburden at a Lusatian open-cast mine spoil bank. They incubated the acidic material untreated or with combined ash and fertilizer for 16 months. The 14- and 37-year forested mine soils were separate materials. The study reports laboratory replicates and gives no number of independently sampled spoil banks.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f381e0bcdcc1808f8ec6cea72a1a103f723bd5c6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6dcf5c1705 | data/habitats/terrestrial/surface_mine.yaml | generated | surface mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |

## Scientific And Domain Assessments

### How did respiration per unit microbial biomass and the estimated lignite contribution to trapped CO₂ change in freshly deposited spoil?

evidence: supported. Targets: habitatmech:GOLD.6dcf5c1705.

In ash-amended and fertilized fresh overburden, respiration per unit microbial biomass C declined from 123.5 to 7.9 mg CO₂-C g⁻¹ microbial biomass C d⁻¹. Natural radiocarbon in trapped CO₂ gave estimated lignite-derived shares of 60.7%, 50.5% and 26.7% at months 6, 12 and 16.

## Findings

### F1: The four earlier surface mine studies omit this fresh-overburden respiration and natural-radiocarbon comparison.

minor / open / confirmed; issue key: lusatian-surface-mine-overburden-and-microbial-carbon-turnover.

Open-cast spoil bank regolith matches the native definition. The reported gas-to-biomass ratio and the two-endmember carbon-source estimates are separately measured or derived properties of the same incubation.

## Recommended Actions And Acceptance Checks

### ACT1

Add the within-material incubation time course for respiration per unit biomass and the separate gas-source estimates.

- Verify fresh regolith identity, source and the retained untreated control.
- Check first and last biomass-normalized quotient and Table 2 natural-radiocarbon estimates, time, uncertainty and respective carbon denominators.
- Verify retention of four existing graphs, all frozen attestations, other fields and existing history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/surface_mine.yaml; Habitat definition, source assertions and four previously curated studies | supports | Two reports of one 16-month incubation examined fresh lignite-bearing regolith collected from a Lusatian open-cast spoil bank. Ratios of respiration to extracted microbial biomass and estimates of the source of carbon in trapped CO₂ used different measurements and denominators. |
| E2 | https://doi.org/10.1016/j.soilbio.2003.08.020; Rumpel and Kögel-Knabner 2004, sections 2.1 and 2.4, 3.2–3.3, Fig. 4 | supports | The authors sampled freshly deposited lignite-bearing overburden at a Lusatian open-cast mine spoil bank. They incubated the acidic material untreated or with combined ash and fertilizer for 16 months. The 14- and 37-year forested mine soils were separate materials. The study reports laboratory replicates and gives no number of independently sampled spoil banks. |
| E3 | https://doi.org/10.1016/S0146-6380(01)00169-3; Rumpel and Kögel-Knabner 2002, sections 2.4–2.5 and 3.2–3.3, Table 2, Parent substrate | supports | For the amended parent substrate, the authors estimated that 60.7 ± 0.1%, 50.5 ± 0.2% and 26.7 ± 0.3% of trapped CO₂ carbon came from lignite at months 6, 12 and 16. Table 2 applies a two-source calculation to natural gas radiocarbon activity, assuming fossil carbon has zero activity and recent carbon has 115 percent modern carbon. These standard deviations reflect radiocarbon measurement uncertainty. Retained atmospheric carbon in pore air could lower the estimated lignite share. |
| E4 | https://doi.org/10.1016/j.soilbio.2003.08.020; Rumpel and Kögel-Knabner 2004, sections 2.4 and 3.2–3.3, Fig. 4 | supports | In ash-amended and fertilized fresh spoil, CO₂-C release per gram microbial biomass C per day was 123.5 mg on the first sampling date and 7.9 mg on the last. Untreated spoil also showed a decline. Figure 4 presents standard deviations for three laboratory replicates. The ratio uses measured gas release and fumigation-extraction biomass. It cannot isolate the biological share of the gas or separate the contributions of the two amendments. |
| E5 | https://doi.org/10.1016/S0146-6380(01)00169-3; Rumpel and Kögel-Knabner 2002, Table 2, Parent substrate, and sections 2.5 and 3.3 | supports | At 6, 12 and 16 months the amended parent substrate gave estimated rates of 24.5 ± 7.2, 13.6 ± 7.6 and 9.9 ± 4.2 µg lignite-derived CO₂-C g⁻¹ lignite C d⁻¹ (Table 2). These rates combine the estimated lignite share of trapped gas with CO₂ production and the original lignite carbon stock. They do not quantify incorporation of lignite carbon into cells. |

## Limits And Additional Notes

- The fresh overburden represented disturbed on-site regolith. The 14- and 37-year forested mine soils are separate field materials. Field-bank replication was unspecified.
- Ash addition and fertilization formed one combined treatment. The authors separately retained untreated fresh overburden. The quotient describes the time course within a treatment.
- The gas radiocarbon calculation separates two substrate sources under endmember assumptions. It cannot separate biological from abiotic gas production. Retained atmospheric pore air could contribute modern carbon.
- Biomass was an independently measured denominator. Radiocarbon measurements on microbial extracts from older stands do not establish incorporation into biomass of the fresh spoil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T093857Z-lusatian-surface-mine-overburden-and-microbial-carbon-turnover
kind: record
repository: CultureBotAI/HabitatMech
title: Respiration per unit microbial biomass and lignite-derived CO₂ in Lusatian
  surface mine spoil
started_at: '2026-12-20T09:37:17.786939Z'
finished_at: '2026-12-20T09:38:57.465848Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original 2004 Methods and Fig. 4 Results with the
    2002 Table 2 source, time points, carbon denominators, sample identity and uncertainty.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In ash-amended and fertilized fresh overburden, respiration per unit microbial
  biomass C declined from 123.5 to 7.9 mg CO₂-C g⁻¹ microbial biomass C d⁻¹. Natural
  radiocarbon in trapped CO₂ gave estimated lignite-derived shares of 60.7%, 50.5%
  and 26.7% at months 6, 12 and 16.
source:
  git_revision: f381e0bcdcc1808f8ec6cea72a1a103f723bd5c6
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/surface_mine.yaml
    sha256: 061946a5e69b5ea06ccd2ae20cb0bc5476ea621d29dfb4193d2f1ede95e7f247
    role: target
  - path: reviews/structured/20261218T071805Z-touro-surface-mine-soil-seed-bank-and-grass-establishment/review.yaml
    sha256: 3309a120ae6322a6886dde6fcadcf9176637a6624e9b67438147e1e4d6ba1321
    role: context
targets:
- target_id: habitatmech:GOLD.6dcf5c1705
  label: surface mine soil
  path: data/habitats/terrestrial/surface_mine.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
scope:
  description: Two reports of one 16-month incubation examined fresh lignite-bearing
    regolith collected from a Lusatian open-cast spoil bank. Ratios of respiration
    to extracted microbial biomass and estimates of the source of carbon in trapped
    CO₂ used different measurements and denominators.
  selection: The authors sampled freshly deposited lignite-bearing overburden at a
    Lusatian open-cast mine spoil bank. They incubated the acidic material untreated
    or with combined ash and fertilizer for 16 months. The 14- and 37-year forested
    mine soils were separate materials. The study reports laboratory replicates and
    gives no number of independently sampled spoil banks.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6dcf5c1705
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/surface_mine.yaml
  locator: Habitat definition, source assertions and four previously curated studies
  summary: Two reports of one 16-month incubation examined fresh lignite-bearing regolith
    collected from a Lusatian open-cast spoil bank. Ratios of respiration to extracted
    microbial biomass and estimates of the source of carbon in trapped CO₂ used different
    measurements and denominators.
  snapshot_sha256: 061946a5e69b5ea06ccd2ae20cb0bc5476ea621d29dfb4193d2f1ede95e7f247
  accessed_at: '2026-12-20T09:38:57.465848Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2003.08.020
  locator: Rumpel and Kögel-Knabner 2004, sections 2.1 and 2.4, 3.2–3.3, Fig. 4
  summary: The authors sampled freshly deposited lignite-bearing overburden at a Lusatian
    open-cast mine spoil bank. They incubated the acidic material untreated or with
    combined ash and fertilizer for 16 months. The 14- and 37-year forested mine soils
    were separate materials. The study reports laboratory replicates and gives no
    number of independently sampled spoil banks.
  snapshot_sha256: 59481e00ce441e39c7855ada1c5a7159cdff41c6480543f770885680a00a6ea1
  accessed_at: '2026-12-20T09:38:57.465848Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/S0146-6380(01)00169-3
  locator: Rumpel and Kögel-Knabner 2002, sections 2.4–2.5 and 3.2–3.3, Table 2, Parent
    substrate
  summary: For the amended parent substrate, the authors estimated that 60.7 ± 0.1%,
    50.5 ± 0.2% and 26.7 ± 0.3% of trapped CO₂ carbon came from lignite at months
    6, 12 and 16. Table 2 applies a two-source calculation to natural gas radiocarbon
    activity, assuming fossil carbon has zero activity and recent carbon has 115 percent
    modern carbon. These standard deviations reflect radiocarbon measurement uncertainty.
    Retained atmospheric carbon in pore air could lower the estimated lignite share.
  snapshot_sha256: aecc7e855d6e8e6ad9a14a953058b3d39f76a9056a7db861137393862460820f
  accessed_at: '2026-12-20T09:38:57.465848Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2003.08.020
  locator: Rumpel and Kögel-Knabner 2004, sections 2.4 and 3.2–3.3, Fig. 4
  summary: In ash-amended and fertilized fresh spoil, CO₂-C release per gram microbial
    biomass C per day was 123.5 mg on the first sampling date and 7.9 mg on the last.
    Untreated spoil also showed a decline. Figure 4 presents standard deviations for
    three laboratory replicates. The ratio uses measured gas release and fumigation-extraction
    biomass. It cannot isolate the biological share of the gas or separate the contributions
    of the two amendments.
  snapshot_sha256: 59481e00ce441e39c7855ada1c5a7159cdff41c6480543f770885680a00a6ea1
  accessed_at: '2026-12-20T09:38:57.465848Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/S0146-6380(01)00169-3
  locator: Rumpel and Kögel-Knabner 2002, Table 2, Parent substrate, and sections
    2.5 and 3.3
  summary: At 6, 12 and 16 months the amended parent substrate gave estimated rates
    of 24.5 ± 7.2, 13.6 ± 7.6 and 9.9 ± 4.2 µg lignite-derived CO₂-C g⁻¹ lignite C
    d⁻¹ (Table 2). These rates combine the estimated lignite share of trapped gas
    with CO₂ production and the original lignite carbon stock. They do not quantify
    incorporation of lignite carbon into cells.
  snapshot_sha256: aecc7e855d6e8e6ad9a14a953058b3d39f76a9056a7db861137393862460820f
  accessed_at: '2026-12-20T09:38:57.465848Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/surface_mine.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/lusatian-surface-mine-overburden-and-microbial-carbon-turnover/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/lusatian-surface-mine-overburden-and-microbial-carbon-turnover/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/lusatian-surface-mine-overburden-and-microbial-carbon-turnover/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did respiration per unit microbial biomass and the estimated lignite
    contribution to trapped CO₂ change in freshly deposited spoil?
  outcome: supported
  summary: In ash-amended and fertilized fresh overburden, respiration per unit microbial
    biomass C declined from 123.5 to 7.9 mg CO₂-C g⁻¹ microbial biomass C d⁻¹. Natural
    radiocarbon in trapped CO₂ gave estimated lignite-derived shares of 60.7%, 50.5%
    and 26.7% at months 6, 12 and 16.
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: lusatian-surface-mine-overburden-and-microbial-carbon-turnover
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The four earlier surface mine studies omit this fresh-overburden respiration
    and natural-radiocarbon comparison.
  description: Open-cast spoil bank regolith matches the native definition. The reported
    gas-to-biomass ratio and the two-endmember carbon-source estimates are separately
    measured or derived properties of the same incubation.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the within-material incubation time course for respiration per
    unit biomass and the separate gas-source estimates.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify fresh regolith identity, source and the retained untreated control.
  - Check first and last biomass-normalized quotient and Table 2 natural-radiocarbon
    estimates, time, uncertainty and respective carbon denominators.
  - Verify retention of four existing graphs, all frozen attestations, other fields
    and existing history.
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
limitations:
- The fresh overburden represented disturbed on-site regolith. The 14- and 37-year
  forested mine soils are separate field materials. Field-bank replication was unspecified.
- Ash addition and fertilization formed one combined treatment. The authors separately
  retained untreated fresh overburden. The quotient describes the time course within
  a treatment.
- The gas radiocarbon calculation separates two substrate sources under endmember
  assumptions. It cannot separate biological from abiotic gas production. Retained
  atmospheric pore air could contribute modern carbon.
- Biomass was an independently measured denominator. Radiocarbon measurements on microbial
  extracts from older stands do not establish incorporation into biomass of the fresh
  spoil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T071805Z-touro-surface-mine-soil-seed-bank-and-grass-establishment
  relationship: follows_up
```
