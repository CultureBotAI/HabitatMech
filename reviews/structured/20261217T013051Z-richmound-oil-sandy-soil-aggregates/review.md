# Field soil aggregation after incorporation of refinery waste in Richmound loamy sand

- Review: 20261217T013051Z-richmound-oil-sandy-soil-aggregates
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:29:01.801269Z
- Finished UTC: 2026-12-17T01:30:51.805077Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Five months after application, the dry-sieved fraction smaller than 0.84 mm was 10% lower in the 1% oil treatment and 13% lower in the 2% treatment, relative to the concurrent unamended soil. Five months after application, the wet-sieved water-stable aggregate fraction was 58% and 68% higher at 1% and 2% oil, respectively, relative to the concurrent unamended soil. At 23 months the corresponding differences were 42% and 67%.

## Scope And Provenance

Biederbeck and colleagues incorporated refinery waste containing heavy-oil hydrocarbons into the upper 10 cm of field plots near Richmound, Saskatchewan. The Hatton loamy sand averaged 84% sand, 9% silt and 7% clay near the surface.

Selection: The GOLD source is terrestrial sandy soil qualified by oil contamination. The 0–10 cm Hatton soil was 84% sand, 9% silt and 7% clay near the surface. The field trial compared different levels of mixed, hydrocarbon-bearing refinery waste in that soil, including an untreated soil group.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 99f9407e8eb41d94b63e06dcebc2e968a09297fd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b689001db7 | data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml | generated | oil-contaminated sandy soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |

## Scientific And Domain Assessments

### Measured dry-sieved and wet-sieved aggregate fractions of field-treated sandy soil

evidence: supported. Targets: habitatmech:GOLD.b689001db7.

The full design included 96 plots, with four replicates per cropping system, crop, oil level and fertilizer combination. Figure 1 groups observations by oil treatment. It does not state which plot strata contributed to each bar or give an uncertainty estimate. The amount of fertilizer in the fertilized treatment depended on oil dose. The reported percent differences compare treatment groups on the same sampling date. The source did not report measured sediment transport by wind or water, or a plot-specific estimate of erosion loss from the sieving results.

## Findings

### F1: The sandy soil record lacks a field amendment study measuring aggregate stability after oil-bearing waste incorporation

minor / open / confirmed; issue key: richmound-oil-sandy-soil-aggregates.

Biederbeck and colleagues incorporated refinery waste containing heavy-oil hydrocarbons into the upper 10 cm of field plots near Richmound, Saskatchewan. The Hatton loamy sand averaged 84% sand, 9% silt and 7% clay near the surface. The prior graphs describe carbon dioxide release from a diesel-soil incubation and wettability and storm infiltration in oil-contaminated Evrona channels. The Saskatchewan study directly compared field soil aggregate fractions after a planned waste amendment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured changes in aggregate fractions of the field-treated sandy soil at Richmound.

- Preserve the earlier incubation and Evrona observations, authoritative source rows and prior history.
- Identify the whole waste mixture, plot management and texture of the field substrate.
- Use the concurrent controls and reported sampling intervals. Separate physical sieve endpoints from erosion rates and independent hydrocarbon effects.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; GOLD 4204, Environmental &gt; Terrestrial &gt; Soil &gt; Sand &gt; Oil-contaminated | supports | The GOLD source is terrestrial sandy soil qualified by oil contamination. The 0–10 cm Hatton soil was 84% sand, 9% silt and 7% clay near the surface. The field trial compared different levels of mixed, hydrocarbon-bearing refinery waste in that soil, including an untreated soil group. |
| E2 | reviews/structured/20261216T100649Z-evrona-sandy-soil-wettability/review.yaml; Earlier Evrona scientific review and two preserved graphs | supports | The prior graphs describe carbon dioxide release from a diesel-soil incubation and wettability and storm infiltration in oil-contaminated Evrona channels. The Saskatchewan study directly compared field soil aggregate fractions after a planned waste amendment. |
| E3 | https://hdl.handle.net/10388/9971; Methods, field material, treatment composition, plot design and soil sampling | supports | Biederbeck and colleagues incorporated refinery waste containing heavy-oil hydrocarbons into the upper 10 cm of field plots near Richmound, Saskatchewan. The Hatton loamy sand averaged 84% sand, 9% silt and 7% clay near the surface. On 5 November 1997, researchers incorporated waste into the field plots at rates targeting 1% or 2% soil oil by weight. Other plots received no waste. The material contained 31% hydrocarbons, 61% water and 8% clay solids. The soil texture describes the field substrate. The full design included 96 plots, with four replicates per cropping system, crop, oil level and fertilizer combination. Figure 1 groups observations by oil treatment. It does not state which plot strata contributed to each bar or give an uncertainty estimate. The amount of fertilizer in the fertilized treatment depended on oil dose. |
| E4 | https://hdl.handle.net/10388/9971; Results and Figure 1a, five-month dry-sieved wind-erodible mass fraction | supports | Five months after application, the dry-sieved fraction smaller than 0.84 mm was 10% lower in the 1% oil treatment and 13% lower in the 2% treatment, relative to the concurrent unamended soil. The reported percent differences compare treatment groups on the same sampling date. The source did not report measured sediment transport by wind or water, or a plot-specific estimate of erosion loss from the sieving results. |
| E5 | https://hdl.handle.net/10388/9971; Results and Figure 1b, wet-sieved aggregate fraction at five and 23 months | supports | Five months after application, the wet-sieved water-stable aggregate fraction was 58% and 68% higher at 1% and 2% oil, respectively, relative to the concurrent unamended soil. At 23 months the corresponding differences were 42% and 67%. The field treatment used a mixture of oil, water and solids. The comparisons show responses to the applied waste under the reported management conditions. Independent effects of petroleum alone and the individual co-applied constituents were not resolved. |
| E6 | https://www.cclmportal.ca/sites/default/files/2026-07/Jarvis%20et%20al.pdf; Jarvis et al. 1999, pp. 68–69, same experiment in an earlier report | supports | Jarvis and colleagues’ 1999 interim account (p. 69) gives a 9% decrease for the lower dose dry-sieve measurement and a 65% increase for the higher dose wet-sieve measurement in spring 1998. Biederbeck and colleagues’ 2000 report gives 10% and 68%. The later report supplies all quoted graph values and extends the follow-up to fall 1999. |

## Limits And Additional Notes

- The full design included 96 plots, with four replicates per cropping system, crop, oil level and fertilizer combination. Figure 1 groups observations by oil treatment. It does not state which plot strata contributed to each bar or give an uncertainty estimate. The amount of fertilizer in the fertilized treatment depended on oil dose.
- The reported percent differences compare treatment groups on the same sampling date. The source did not report measured sediment transport by wind or water, or a plot-specific estimate of erosion loss from the sieving results.
- The field treatment used a mixture of oil, water and solids. The comparisons show responses to the applied waste under the reported management conditions. Independent effects of petroleum alone and the individual co-applied constituents were not resolved.
- Jarvis and colleagues’ 1999 interim account (p. 69) gives a 9% decrease for the lower dose dry-sieve measurement and a 65% increase for the higher dose wet-sieve measurement in spring 1998. Biederbeck and colleagues’ 2000 report gives 10% and 68%. The later report supplies all quoted graph values and extends the follow-up to fall 1999.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T013051Z-richmound-oil-sandy-soil-aggregates
kind: record
repository: CultureBotAI/HabitatMech
title: Field soil aggregation after incorporation of refinery waste in Richmound loamy
  sand
started_at: '2026-12-17T01:29:01.801269Z'
finished_at: '2026-12-17T01:30:51.805077Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the original field materials, trial structure and
    sampling intervals against the report, and the printed changes against the two
    Figure 1 endpoints. A second reader confirmed the sieving measurements, percentage
    denominators and replication limits.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Five months after application, the dry-sieved fraction smaller than 0.84
  mm was 10% lower in the 1% oil treatment and 13% lower in the 2% treatment, relative
  to the concurrent unamended soil. Five months after application, the wet-sieved
  water-stable aggregate fraction was 58% and 68% higher at 1% and 2% oil, respectively,
  relative to the concurrent unamended soil. At 23 months the corresponding differences
  were 42% and 67%.
source:
  git_revision: 99f9407e8eb41d94b63e06dcebc2e968a09297fd
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
    sha256: e46045dedc8f8621db4ed7f24e910548cdfd33160488605e0e80ee450ccc3964
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T100649Z-evrona-sandy-soil-wettability/review.yaml
    sha256: b47b8c71a0bac00242ea581637bee2d90067e4488761ce15d94213568fb17117
    role: context
targets:
- target_id: habitatmech:GOLD.b689001db7
  label: oil-contaminated sandy soil
  path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
scope:
  description: Biederbeck and colleagues incorporated refinery waste containing heavy-oil
    hydrocarbons into the upper 10 cm of field plots near Richmound, Saskatchewan.
    The Hatton loamy sand averaged 84% sand, 9% silt and 7% clay near the surface.
  selection: The GOLD source is terrestrial sandy soil qualified by oil contamination.
    The 0–10 cm Hatton soil was 84% sand, 9% silt and 7% clay near the surface. The
    field trial compared different levels of mixed, hydrocarbon-bearing refinery waste
    in that soil, including an untreated soil group.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b689001db7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD 4204, Environmental > Terrestrial > Soil > Sand > Oil-contaminated
  summary: The GOLD source is terrestrial sandy soil qualified by oil contamination.
    The 0–10 cm Hatton soil was 84% sand, 9% silt and 7% clay near the surface. The
    field trial compared different levels of mixed, hydrocarbon-bearing refinery waste
    in that soil, including an untreated soil group.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T01:30:51.805077Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261216T100649Z-evrona-sandy-soil-wettability/review.yaml
  locator: Earlier Evrona scientific review and two preserved graphs
  summary: The prior graphs describe carbon dioxide release from a diesel-soil incubation
    and wettability and storm infiltration in oil-contaminated Evrona channels. The
    Saskatchewan study directly compared field soil aggregate fractions after a planned
    waste amendment.
  snapshot_sha256: b47b8c71a0bac00242ea581637bee2d90067e4488761ce15d94213568fb17117
  accessed_at: '2026-12-17T01:30:51.805077Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://hdl.handle.net/10388/9971
  locator: Methods, field material, treatment composition, plot design and soil sampling
  summary: Biederbeck and colleagues incorporated refinery waste containing heavy-oil
    hydrocarbons into the upper 10 cm of field plots near Richmound, Saskatchewan.
    The Hatton loamy sand averaged 84% sand, 9% silt and 7% clay near the surface.
    On 5 November 1997, researchers incorporated waste into the field plots at rates
    targeting 1% or 2% soil oil by weight. Other plots received no waste. The material
    contained 31% hydrocarbons, 61% water and 8% clay solids. The soil texture describes
    the field substrate. The full design included 96 plots, with four replicates per
    cropping system, crop, oil level and fertilizer combination. Figure 1 groups observations
    by oil treatment. It does not state which plot strata contributed to each bar
    or give an uncertainty estimate. The amount of fertilizer in the fertilized treatment
    depended on oil dose.
  snapshot_sha256: 878758fb3c99cbca0ff700d9934e458ea4a723b7909ca00524a2db8a60d51248
  accessed_at: '2026-12-17T01:30:51.805077Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://hdl.handle.net/10388/9971
  locator: Results and Figure 1a, five-month dry-sieved wind-erodible mass fraction
  summary: Five months after application, the dry-sieved fraction smaller than 0.84
    mm was 10% lower in the 1% oil treatment and 13% lower in the 2% treatment, relative
    to the concurrent unamended soil. The reported percent differences compare treatment
    groups on the same sampling date. The source did not report measured sediment
    transport by wind or water, or a plot-specific estimate of erosion loss from the
    sieving results.
  snapshot_sha256: 878758fb3c99cbca0ff700d9934e458ea4a723b7909ca00524a2db8a60d51248
  accessed_at: '2026-12-17T01:30:51.805077Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://hdl.handle.net/10388/9971
  locator: Results and Figure 1b, wet-sieved aggregate fraction at five and 23 months
  summary: Five months after application, the wet-sieved water-stable aggregate fraction
    was 58% and 68% higher at 1% and 2% oil, respectively, relative to the concurrent
    unamended soil. At 23 months the corresponding differences were 42% and 67%. The
    field treatment used a mixture of oil, water and solids. The comparisons show
    responses to the applied waste under the reported management conditions. Independent
    effects of petroleum alone and the individual co-applied constituents were not
    resolved.
  snapshot_sha256: 878758fb3c99cbca0ff700d9934e458ea4a723b7909ca00524a2db8a60d51248
  accessed_at: '2026-12-17T01:30:51.805077Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://www.cclmportal.ca/sites/default/files/2026-07/Jarvis%20et%20al.pdf
  locator: Jarvis et al. 1999, pp. 68–69, same experiment in an earlier report
  summary: Jarvis and colleagues’ 1999 interim account (p. 69) gives a 9% decrease
    for the lower dose dry-sieve measurement and a 65% increase for the higher dose
    wet-sieve measurement in spring 1998. Biederbeck and colleagues’ 2000 report gives
    10% and 68%. The later report supplies all quoted graph values and extends the
    follow-up to fall 1999.
  snapshot_sha256: 847837625ed2dbe68382888b15ee63e5ced6817d4f54d8aff8740ef16ee45837
  accessed_at: '2026-12-17T01:30:51.805077Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/richmound-oil-sandy-soil-aggregates/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/richmound-oil-sandy-soil-aggregates/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/richmound-oil-sandy-soil-aggregates/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured dry-sieved and wet-sieved aggregate fractions of field-treated sandy
    soil
  outcome: supported
  summary: The full design included 96 plots, with four replicates per cropping system,
    crop, oil level and fertilizer combination. Figure 1 groups observations by oil
    treatment. It does not state which plot strata contributed to each bar or give
    an uncertainty estimate. The amount of fertilizer in the fertilized treatment
    depended on oil dose. The reported percent differences compare treatment groups
    on the same sampling date. The source did not report measured sediment transport
    by wind or water, or a plot-specific estimate of erosion loss from the sieving
    results.
  target_ids:
  - habitatmech:GOLD.b689001db7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: richmound-oil-sandy-soil-aggregates
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The sandy soil record lacks a field amendment study measuring aggregate stability
    after oil-bearing waste incorporation
  description: Biederbeck and colleagues incorporated refinery waste containing heavy-oil
    hydrocarbons into the upper 10 cm of field plots near Richmound, Saskatchewan.
    The Hatton loamy sand averaged 84% sand, 9% silt and 7% clay near the surface.
    The prior graphs describe carbon dioxide release from a diesel-soil incubation
    and wettability and storm infiltration in oil-contaminated Evrona channels. The
    Saskatchewan study directly compared field soil aggregate fractions after a planned
    waste amendment.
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
  - habitatmech:GOLD.b689001db7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured changes in aggregate fractions of the field-treated
    sandy soil at Richmound.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the earlier incubation and Evrona observations, authoritative source
    rows and prior history.
  - Identify the whole waste mixture, plot management and texture of the field substrate.
  - Use the concurrent controls and reported sampling intervals. Separate physical
    sieve endpoints from erosion rates and independent hydrocarbon effects.
  target_ids:
  - habitatmech:GOLD.b689001db7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
limitations:
- The full design included 96 plots, with four replicates per cropping system, crop,
  oil level and fertilizer combination. Figure 1 groups observations by oil treatment.
  It does not state which plot strata contributed to each bar or give an uncertainty
  estimate. The amount of fertilizer in the fertilized treatment depended on oil dose.
- The reported percent differences compare treatment groups on the same sampling date.
  The source did not report measured sediment transport by wind or water, or a plot-specific
  estimate of erosion loss from the sieving results.
- The field treatment used a mixture of oil, water and solids. The comparisons show
  responses to the applied waste under the reported management conditions. Independent
  effects of petroleum alone and the individual co-applied constituents were not resolved.
- Jarvis and colleagues’ 1999 interim account (p. 69) gives a 9% decrease for the
  lower dose dry-sieve measurement and a 65% increase for the higher dose wet-sieve
  measurement in spring 1998. Biederbeck and colleagues’ 2000 report gives 10% and
  68%. The later report supplies all quoted graph values and extends the follow-up
  to fall 1999.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T100649Z-evrona-sandy-soil-wettability
  relationship: follows_up
```
