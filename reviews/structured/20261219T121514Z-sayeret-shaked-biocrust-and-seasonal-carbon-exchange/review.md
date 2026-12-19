# Winter carbon dioxide uptake and spring release by soil biocrust at Sayeret Shaked

- Review: 20261219T121514Z-sayeret-shaked-biocrust-and-seasonal-carbon-exchange
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T12:12:59.442235Z
- Finished UTC: 2026-12-19T12:15:14.332496Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Mixed soil crust in the northern Negev took up carbon dioxide on wet January days. The crust-associated flux switched to net release on the February to May sampling dates. The authors estimated exchange from the difference between crusted soil and nearby reference plots.

## Scope And Provenance

Mixed soil crust at one northern Negev site during ten weather-targeted visits.

Selection: The two GOLD paths specify biological soil crust. This surface assemblage grew directly on arid soil and provides an independent studied example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1510860584cec7f920dfdc948b7ac98615bffe95.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000910 | data/habitats/terrestrial/soil_biocrust.yaml | generated | soil biocrust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000910 | The native validation passed. |
| overlay | passed | True | ENVO:01000910 | The native validation passed. |
| strict | passed | True | ENVO:01000910 | The native validation passed. |

## Scientific And Domain Assessments

### Winter carbon dioxide uptake and spring release by soil biocrust at Sayeret Shaked

evidence: supported. Targets: ENVO:01000910.

Mixed soil crust in the northern Negev took up carbon dioxide on wet January days. The crust-associated flux switched to net release on the February to May sampling dates. The authors estimated exchange from the difference between crusted soil and nearby reference plots.

## Findings

### F1: Northern Negev soil biocrust has a measured field carbon balance during naturally wet and dry periods

minor / open / confirmed; issue key: sayeret-shaked-biocrust-and-seasonal-carbon-exchange.

Mixed soil crust in the northern Negev took up carbon dioxide on wet January days. The crust-associated flux switched to net release on the February to May sampling dates. The authors estimated exchange from the difference between crusted soil and nearby reference plots.

## Recommended Actions And Acceptance Checks

### ACT1

Add the January and spring fluxes and the authors’ field carbon budget.

- Verify January flux signs, water sources and the 15-hour window against Table 1.
- Recalculate the cover-adjusted 20-day offset and identify it as a sampling-period estimate.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_biocrust.yaml; Native identity and source attestation | supports | The two GOLD paths specify biological soil crust. This surface assemblage grew directly on arid soil and provides an independent studied example. |
| E2 | https://doi.org/10.5194/bg-5-1411-2008; Abstract and Methods 2.1–2.3. Bibliographic identity and author abstract in Crossref. | supports | Cyanobacteria, cyanolichens and mosses grew on soil at Sayeret Shaked. The researchers returned for ten campaigns from November 2001 to May 2002, scheduling visits around forecast precipitation. |
| E3 | https://doi.org/10.5194/bg-5-1411-2008; Methods 2.3.1–2.3.3 and Figure 1. Final publisher PDF examined in the web reader. Local file is a numerical transcription. | supports | Gas exchange above intact crust was compared with nearby soil whose surface had been disturbed to prevent crust development. Negative differential flux denotes net uptake by the crusted surface under this comparison. The contrast includes effects of disturbing the reference surface. |
| E4 | https://doi.org/10.5194/bg-5-1411-2008; Table 1, 14 and 15 January 2002. Final publisher PDF examined in the web reader. Local file is a numerical transcription. | supports | On 14 and 15 January the authors recorded 0.5 mm of dew each day, with upper-soil water contents of 102 and 98 mg/g. Crust-associated 15-hour net fluxes were −16.16 and −11.31 mmol CO₂/m². The table includes gap filling. |
| E5 | https://doi.org/10.5194/bg-5-1411-2008; Table 1, 21 January 2002. Final publisher PDF examined in the web reader. Local file is a numerical transcription. | supports | On 21 January the site received 4 mm of rain. Upper-soil water content was 141 mg/g, and the 15-hour crust-associated net flux was −17.56 mmol CO₂/m². |
| E6 | https://doi.org/10.5194/bg-5-1411-2008; Results 3.1 and Table 1, February to May. Final publisher PDF examined in the web reader. Local file is a numerical transcription. | supports | On the sampled days after January the crust-associated net exchange was positive. On 18 February, a dew day, and on 7 May the 15-hour values were +9.72 and +0.18 mmol CO₂/m². Dew alone did not consistently predict uptake across seasons. |
| E7 | https://doi.org/10.5194/bg-5-1411-2008; Table 1, columns BSC60 and Soil, 24-hour totals. Final publisher PDF examined in the web reader. Local file is a numerical transcription. | supports | After scaling crust flux to 60% cover and extrapolating to full days, the November–January values were −30.2 mmol CO₂/m² for crust and +25.2 for soil. The February–May values were +26.9 and +101.9. Across the 20 sampled days crust uptake offset about 2.6% of estimated soil efflux (3.3/127.1). |

## Limits And Additional Notes

- Reference soil was disturbed to suppress crust. The differential flux describes this paired-surface comparison.
- The twenty sampled days across ten weather-targeted visits do not establish an annual carbon budget. Published daily values include gap filling.
- Water supply, temperature and soil moisture covaried. The study did not partition flux among individual organisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T121514Z-sayeret-shaked-biocrust-and-seasonal-carbon-exchange
kind: record
repository: CultureBotAI/HabitatMech
title: Winter carbon dioxide uptake and spring release by soil biocrust at Sayeret
  Shaked
started_at: '2026-12-19T12:12:59.442235Z'
finished_at: '2026-12-19T12:15:14.332496Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the final publisher article and checked five Table 1 rows,
    the sign convention, reference surface, weather-targeted dates and period totals.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Mixed soil crust in the northern Negev took up carbon dioxide on wet January
  days. The crust-associated flux switched to net release on the February to May sampling
  dates. The authors estimated exchange from the difference between crusted soil and
  nearby reference plots.
source:
  git_revision: 1510860584cec7f920dfdc948b7ac98615bffe95
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil_biocrust.yaml
    sha256: 035011887574a254f83f6e53a2863a568fb4b59db996d1fb598cdea911d29c85
    role: target
  - path: reviews/structured/20261219T081552Z-el-espartal-biocrust-watering-and-carbon-exchange/review.yaml
    sha256: 6cb6e9988106529ce3d5f6d9c32dd2c7a4f455a25b6472d4215bcc489618e6a0
    role: context
targets:
- target_id: ENVO:01000910
  label: soil biocrust
  path: data/habitats/terrestrial/soil_biocrust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
scope:
  description: Mixed soil crust at one northern Negev site during ten weather-targeted
    visits.
  selection: The two GOLD paths specify biological soil crust. This surface assemblage
    grew directly on arid soil and provides an independent studied example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000910
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_biocrust.yaml
  locator: Native identity and source attestation
  summary: The two GOLD paths specify biological soil crust. This surface assemblage
    grew directly on arid soil and provides an independent studied example.
  snapshot_sha256: 035011887574a254f83f6e53a2863a568fb4b59db996d1fb598cdea911d29c85
  accessed_at: '2026-12-19T12:15:14.332496Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/bg-5-1411-2008
  locator: Abstract and Methods 2.1–2.3. Bibliographic identity and author abstract
    in Crossref.
  summary: Cyanobacteria, cyanolichens and mosses grew on soil at Sayeret Shaked.
    The researchers returned for ten campaigns from November 2001 to May 2002, scheduling
    visits around forecast precipitation.
  snapshot_sha256: 0e3969e477b30445b86011c182951deba844cc58a2a49269dfebcfe6ab322088
  accessed_at: '2026-12-19T12:15:14.332496Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/bg-5-1411-2008
  locator: Methods 2.3.1–2.3.3 and Figure 1. Final publisher PDF examined in the web
    reader. Local file is a numerical transcription.
  summary: Gas exchange above intact crust was compared with nearby soil whose surface
    had been disturbed to prevent crust development. Negative differential flux denotes
    net uptake by the crusted surface under this comparison. The contrast includes
    effects of disturbing the reference surface.
  snapshot_sha256: 333b3cac803500e890cfc3d3903189e88b7c59db155c166c6b0b4764d162a62c
  accessed_at: '2026-12-19T12:15:14.332496Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/bg-5-1411-2008
  locator: Table 1, 14 and 15 January 2002. Final publisher PDF examined in the web
    reader. Local file is a numerical transcription.
  summary: On 14 and 15 January the authors recorded 0.5 mm of dew each day, with
    upper-soil water contents of 102 and 98 mg/g. Crust-associated 15-hour net fluxes
    were −16.16 and −11.31 mmol CO₂/m². The table includes gap filling.
  snapshot_sha256: 333b3cac803500e890cfc3d3903189e88b7c59db155c166c6b0b4764d162a62c
  accessed_at: '2026-12-19T12:15:14.332496Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5194/bg-5-1411-2008
  locator: Table 1, 21 January 2002. Final publisher PDF examined in the web reader.
    Local file is a numerical transcription.
  summary: On 21 January the site received 4 mm of rain. Upper-soil water content
    was 141 mg/g, and the 15-hour crust-associated net flux was −17.56 mmol CO₂/m².
  snapshot_sha256: 333b3cac803500e890cfc3d3903189e88b7c59db155c166c6b0b4764d162a62c
  accessed_at: '2026-12-19T12:15:14.332496Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.5194/bg-5-1411-2008
  locator: Results 3.1 and Table 1, February to May. Final publisher PDF examined
    in the web reader. Local file is a numerical transcription.
  summary: On the sampled days after January the crust-associated net exchange was
    positive. On 18 February, a dew day, and on 7 May the 15-hour values were +9.72
    and +0.18 mmol CO₂/m². Dew alone did not consistently predict uptake across seasons.
  snapshot_sha256: 333b3cac803500e890cfc3d3903189e88b7c59db155c166c6b0b4764d162a62c
  accessed_at: '2026-12-19T12:15:14.332496Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.5194/bg-5-1411-2008
  locator: Table 1, columns BSC60 and Soil, 24-hour totals. Final publisher PDF examined
    in the web reader. Local file is a numerical transcription.
  summary: After scaling crust flux to 60% cover and extrapolating to full days, the
    November–January values were −30.2 mmol CO₂/m² for crust and +25.2 for soil. The
    February–May values were +26.9 and +101.9. Across the 20 sampled days crust uptake
    offset about 2.6% of estimated soil efflux (3.3/127.1).
  snapshot_sha256: 333b3cac803500e890cfc3d3903189e88b7c59db155c166c6b0b4764d162a62c
  accessed_at: '2026-12-19T12:15:14.332496Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil_biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-avignon-tomato-puree-c384/.temp/sayeret-shaked-biocrust-and-seasonal-carbon-exchange/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-avignon-tomato-puree-c384/.temp/sayeret-shaked-biocrust-and-seasonal-carbon-exchange/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-avignon-tomato-puree-c384/.temp/sayeret-shaked-biocrust-and-seasonal-carbon-exchange/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Winter carbon dioxide uptake and spring release by soil biocrust at Sayeret
    Shaked
  outcome: supported
  summary: Mixed soil crust in the northern Negev took up carbon dioxide on wet January
    days. The crust-associated flux switched to net release on the February to May
    sampling dates. The authors estimated exchange from the difference between crusted
    soil and nearby reference plots.
  target_ids:
  - ENVO:01000910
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
  issue_key: sayeret-shaked-biocrust-and-seasonal-carbon-exchange
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Northern Negev soil biocrust has a measured field carbon balance during naturally
    wet and dry periods
  description: Mixed soil crust in the northern Negev took up carbon dioxide on wet
    January days. The crust-associated flux switched to net release on the February
    to May sampling dates. The authors estimated exchange from the difference between
    crusted soil and nearby reference plots.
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
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the January and spring fluxes and the authors’ field carbon budget.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify January flux signs, water sources and the 15-hour window against Table
    1.
  - Recalculate the cover-adjusted 20-day offset and identify it as a sampling-period
    estimate.
  target_ids:
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
limitations:
- Reference soil was disturbed to suppress crust. The differential flux describes
  this paired-surface comparison.
- The twenty sampled days across ten weather-targeted visits do not establish an annual
  carbon budget. Published daily values include gap filling.
- Water supply, temperature and soil moisture covaried. The study did not partition
  flux among individual organisms.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T081552Z-el-espartal-biocrust-watering-and-carbon-exchange
  relationship: The El Espartal study manipulated irrigation frequency on cores. Sayeret
    Shaked measured natural precipitation and fluxes in the field.
```
