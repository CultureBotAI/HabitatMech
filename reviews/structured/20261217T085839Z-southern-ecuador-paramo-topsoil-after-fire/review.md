# Soil potassium, ammonium and magnesium after a low-severity fire experiment in Ecuadorian páramo

- Review: 20261217T085839Z-southern-ecuador-paramo-topsoil-after-fire
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:56:16.830249Z
- Finished UTC: 2026-12-17T08:58:39.614293Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At a southern Ecuadorian páramo site, the change in soil exchangeable potassium between 24 hours and one year depended on burn treatment. Soil ammonium nitrogen and exchangeable magnesium increased over the same period across burned and unburned plots.

## Scope And Provenance

Exchangeable potassium and magnesium and soil ammonium nitrogen at 10 cm in one high-elevation herbaceous páramo in southern Ecuador.

Selection: The maintained GOLD concept identifies alpine páramo soil. The experiment sampled an Umbric Ferralsol beneath herbaceous páramo at a site with mean elevation 3050 m. These are independent field observations.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0f6e3708e621015a576c03a439e2c59f8872c34e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f792fe3780 | data/habitats/terrestrial/paramo_soil.yaml | generated | paramo soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |

## Scientific And Domain Assessments

### Post-fire soil nutrients in southern Ecuadorian páramo plots

evidence: supported. Targets: habitatmech:GOLD.f792fe3780.

The researchers compared nine plots of herbaceous páramo soil in southern Ecuador. Each of three blocks contained an uphill burn, a downhill burn and an unburned plot. Soil chemistry was measured at 10 cm after surface ash was removed, at 24 hours and one year. Exchangeable potassium decreased between the two post-burn samplings in burned plots. The authors reported no change over time in the unburned plots. The treatment-by-time interaction was significant (P = 0.006), while neither main effect was significant. Across treatments, including unburned controls, soil ammonium nitrogen was higher one year after the burn than at 24 hours (time P = 0.0384). The treatment-by-time test gave P = 0.3496. Exchangeable magnesium increased between sampling dates across all three treatments (time P = 0.015). The treatment-by-time test gave P = 0.7094. The shared temporal change cannot be attributed to burning.

## Findings

### F1: A replicated field experiment measured the time course of potassium in burned and control soil

minor / open / confirmed; issue key: southern-ecuador-paramo-topsoil-after-fire.

The researchers compared nine plots of herbaceous páramo soil in southern Ecuador. Each of three blocks contained an uphill burn, a downhill burn and an unburned plot. Soil chemistry was measured at 10 cm after surface ash was removed, at 24 hours and one year. Exchangeable potassium decreased between the two post-burn samplings in burned plots. The authors reported no change over time in the unburned plots. The treatment-by-time interaction was significant (P = 0.006), while neither main effect was significant. Across treatments, including unburned controls, soil ammonium nitrogen was higher one year after the burn than at 24 hours (time P = 0.0384). The treatment-by-time test gave P = 0.3496. Exchangeable magnesium increased between sampling dates across all three treatments (time P = 0.015). The treatment-by-time test gave P = 0.7094. The shared temporal change cannot be attributed to burning.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured potassium interaction and the sampling-date effects for ammonium nitrogen and exchangeable magnesium.

- Retain all three field groups and the distinction between subsamples and plots.
- Check the potassium interaction and distinguish shared temporal changes in soil ammonium and magnesium.
- Verify the two older graphs and the generated owner using the single-record canary, schema and evidence checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/paramo_soil.yaml; Native identity and source attestation | supports | The maintained GOLD concept identifies alpine páramo soil. The experiment sampled an Umbric Ferralsol beneath herbaceous páramo at a site with mean elevation 3050 m. These are independent field observations. |
| E2 | https://doi.org/10.3390/fire6120447; Sections 2.1–2.2, Figure 2 and section 2.5 | supports | The researchers compared nine plots of herbaceous páramo soil in southern Ecuador. Each of three blocks contained an uphill burn, a downhill burn and an unburned plot. Soil chemistry was measured at 10 cm after surface ash was removed, at 24 hours and one year. |
| E3 | https://doi.org/10.3390/fire6120447; Section 3.2, Table 3 and Figure 4j | supports | Exchangeable potassium decreased between the two post-burn samplings in burned plots. The authors reported no change over time in the unburned plots. The treatment-by-time interaction was significant (P = 0.006), while neither main effect was significant. |
| E4 | https://doi.org/10.3390/fire6120447; Section 3.2, Table 3 and Figure 4g | supports | Across treatments, including unburned controls, soil ammonium nitrogen was higher one year after the burn than at 24 hours (time P = 0.0384). The treatment-by-time test gave P = 0.3496. |
| E5 | https://doi.org/10.3390/fire6120447; Section 3.2, Table 3 and Figure 4h | supports | Exchangeable magnesium increased between sampling dates across all three treatments (time P = 0.015). The treatment-by-time test gave P = 0.7094. The shared temporal change cannot be attributed to burning. |

## Limits And Additional Notes

- This was one site with three blocks and a fixed within-block treatment order. The authors measured soil 24 hours and one year after the burns. They report no pre-burn soil chemistry for these plots.
- The analyses describe soil after surface ash removal. Neither nutrient flux nor an ash contribution was independently measured.
- Table 3 and the prose disagree on the direction of the pH time effect. The graph uses the potassium, ammonium and magnesium results for which the tests and direction can be reconciled.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T085839Z-southern-ecuador-paramo-topsoil-after-fire
kind: record
repository: CultureBotAI/HabitatMech
title: Soil potassium, ammonium and magnesium after a low-severity fire experiment
  in Ecuadorian páramo
started_at: '2026-12-17T08:56:16.830249Z'
finished_at: '2026-12-17T08:58:39.614293Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the authors’ methods, compared the directions in section
    3.2 with the Figure 4 panels, and verified the main and interaction tests in their
    Table 3.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At a southern Ecuadorian páramo site, the change in soil exchangeable potassium
  between 24 hours and one year depended on burn treatment. Soil ammonium nitrogen
  and exchangeable magnesium increased over the same period across burned and unburned
  plots.
source:
  git_revision: 0f6e3708e621015a576c03a439e2c59f8872c34e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/paramo_soil.yaml
    sha256: 6f9358376a755b618544f29a487d1a309e47e956599e0e47a9b9d7833c372e7b
    role: target
  - path: reviews/structured/20261216T084839Z-queseras-paramo-soil-water-retention/review.yaml
    sha256: d92f753efaf9b8b74ddf1efd0c37e07eea5ca9489c879c757b7049b44e9b5d36
    role: context
targets:
- target_id: habitatmech:GOLD.f792fe3780
  label: paramo soil
  path: data/habitats/terrestrial/paramo_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
scope:
  description: Exchangeable potassium and magnesium and soil ammonium nitrogen at
    10 cm in one high-elevation herbaceous páramo in southern Ecuador.
  selection: The maintained GOLD concept identifies alpine páramo soil. The experiment
    sampled an Umbric Ferralsol beneath herbaceous páramo at a site with mean elevation
    3050 m. These are independent field observations.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f792fe3780
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/paramo_soil.yaml
  locator: Native identity and source attestation
  summary: The maintained GOLD concept identifies alpine páramo soil. The experiment
    sampled an Umbric Ferralsol beneath herbaceous páramo at a site with mean elevation
    3050 m. These are independent field observations.
  snapshot_sha256: 6f9358376a755b618544f29a487d1a309e47e956599e0e47a9b9d7833c372e7b
  accessed_at: '2026-12-17T08:58:39.614293Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/fire6120447
  locator: Sections 2.1–2.2, Figure 2 and section 2.5
  summary: The researchers compared nine plots of herbaceous páramo soil in southern
    Ecuador. Each of three blocks contained an uphill burn, a downhill burn and an
    unburned plot. Soil chemistry was measured at 10 cm after surface ash was removed,
    at 24 hours and one year.
  snapshot_sha256: 3863d23c3e2bbb8c225fdf72c7cea323be8f90ae66d8aa26161fa663727386eb
  accessed_at: '2026-12-17T08:58:39.614293Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/fire6120447
  locator: Section 3.2, Table 3 and Figure 4j
  summary: Exchangeable potassium decreased between the two post-burn samplings in
    burned plots. The authors reported no change over time in the unburned plots.
    The treatment-by-time interaction was significant (P = 0.006), while neither main
    effect was significant.
  snapshot_sha256: 3863d23c3e2bbb8c225fdf72c7cea323be8f90ae66d8aa26161fa663727386eb
  accessed_at: '2026-12-17T08:58:39.614293Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/fire6120447
  locator: Section 3.2, Table 3 and Figure 4g
  summary: Across treatments, including unburned controls, soil ammonium nitrogen
    was higher one year after the burn than at 24 hours (time P = 0.0384). The treatment-by-time
    test gave P = 0.3496.
  snapshot_sha256: 3863d23c3e2bbb8c225fdf72c7cea323be8f90ae66d8aa26161fa663727386eb
  accessed_at: '2026-12-17T08:58:39.614293Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/fire6120447
  locator: Section 3.2, Table 3 and Figure 4h
  summary: Exchangeable magnesium increased between sampling dates across all three
    treatments (time P = 0.015). The treatment-by-time test gave P = 0.7094. The shared
    temporal change cannot be attributed to burning.
  snapshot_sha256: 3863d23c3e2bbb8c225fdf72c7cea323be8f90ae66d8aa26161fa663727386eb
  accessed_at: '2026-12-17T08:58:39.614293Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/paramo_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/southern-ecuador-paramo-topsoil-after-fire/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/southern-ecuador-paramo-topsoil-after-fire/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/southern-ecuador-paramo-topsoil-after-fire/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Post-fire soil nutrients in southern Ecuadorian páramo plots
  outcome: supported
  summary: The researchers compared nine plots of herbaceous páramo soil in southern
    Ecuador. Each of three blocks contained an uphill burn, a downhill burn and an
    unburned plot. Soil chemistry was measured at 10 cm after surface ash was removed,
    at 24 hours and one year. Exchangeable potassium decreased between the two post-burn
    samplings in burned plots. The authors reported no change over time in the unburned
    plots. The treatment-by-time interaction was significant (P = 0.006), while neither
    main effect was significant. Across treatments, including unburned controls, soil
    ammonium nitrogen was higher one year after the burn than at 24 hours (time P
    = 0.0384). The treatment-by-time test gave P = 0.3496. Exchangeable magnesium
    increased between sampling dates across all three treatments (time P = 0.015).
    The treatment-by-time test gave P = 0.7094. The shared temporal change cannot
    be attributed to burning.
  target_ids:
  - habitatmech:GOLD.f792fe3780
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: southern-ecuador-paramo-topsoil-after-fire
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A replicated field experiment measured the time course of potassium in burned
    and control soil
  description: The researchers compared nine plots of herbaceous páramo soil in southern
    Ecuador. Each of three blocks contained an uphill burn, a downhill burn and an
    unburned plot. Soil chemistry was measured at 10 cm after surface ash was removed,
    at 24 hours and one year. Exchangeable potassium decreased between the two post-burn
    samplings in burned plots. The authors reported no change over time in the unburned
    plots. The treatment-by-time interaction was significant (P = 0.006), while neither
    main effect was significant. Across treatments, including unburned controls, soil
    ammonium nitrogen was higher one year after the burn than at 24 hours (time P
    = 0.0384). The treatment-by-time test gave P = 0.3496. Exchangeable magnesium
    increased between sampling dates across all three treatments (time P = 0.015).
    The treatment-by-time test gave P = 0.7094. The shared temporal change cannot
    be attributed to burning.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.f792fe3780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured potassium interaction and the sampling-date effects
    for ammonium nitrogen and exchangeable magnesium.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain all three field groups and the distinction between subsamples and plots.
  - Check the potassium interaction and distinguish shared temporal changes in soil
    ammonium and magnesium.
  - Verify the two older graphs and the generated owner using the single-record canary,
    schema and evidence checks.
  target_ids:
  - habitatmech:GOLD.f792fe3780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
limitations:
- This was one site with three blocks and a fixed within-block treatment order. The
  authors measured soil 24 hours and one year after the burns. They report no pre-burn
  soil chemistry for these plots.
- The analyses describe soil after surface ash removal. Neither nutrient flux nor
  an ash contribution was independently measured.
- Table 3 and the prose disagree on the direction of the pH time effect. The graph
  uses the potassium, ammonium and magnesium results for which the tests and direction
  can be reconciled.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T084839Z-queseras-paramo-soil-water-retention
  relationship: The earlier studies concern warming and soil water retention. This
    experiment measured the time course of soil nutrient concentrations after field
    burning.
```
