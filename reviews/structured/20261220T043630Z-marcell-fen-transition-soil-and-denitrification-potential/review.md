# Denitrification potential in two peat horizons at a forest-to-fen transition

- Review: 20261220T043630Z-marcell-fen-transition-soil-and-denitrification-potential
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T04:31:40.992781Z
- Finished UTC: 2026-12-20T04:36:30.377198Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In both the acrotelm and the catotelm, mean denitrification activity in the soil assay was higher after glucose and nitrate were added together. Activity per gram of dry soil was greater in the shallower peat. The original reports treatment means for each horizon and an overall test across the study.

## Scope And Provenance

Peat horizons from the transition around the S3 fen at the Marcell Experimental Forest, tested in laboratory soil assays with or without added glucose and nitrate.

Selection: The study distinguishes the transition along upland-to-fen transects from the central fen and its neighbouring uplands. Two peat horizons beneath the living surface moss provide the soil measurements.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 019b0062af20b2b353b757971e249f069729a07e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7465227149 | data/habitats/terrestrial/wetland_upland_transition.yaml | generated | wetland-upland transition soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7465227149 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7465227149 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7465227149 | The native validation passed. |

## Scientific And Domain Assessments

### How did joint glucose and nitrate addition affect assayed denitrification activity in peat from the forest-to-fen transition?

evidence: supported. Targets: habitatmech:GOLD.7465227149.

In both the acrotelm and the catotelm, mean denitrification activity in the soil assay was higher after glucose and nitrate were added together. Activity per gram of dry soil was greater in the shallower peat. The original reports treatment means for each horizon and an overall test across the study.

## Findings

### F1: The transition soil record lacks the joint substrate-addition measurements from the Marcell S3 fen.

minor / open / confirmed; issue key: marcell-fen-transition-soil-and-denitrification-potential.

In both the acrotelm and the catotelm, mean denitrification activity in the soil assay was higher after glucose and nitrate were added together. Activity per gram of dry soil was greater in the shallower peat. The original reports treatment means for each horizon and an overall test across the study.

## Recommended Actions And Acceptance Checks

### ACT1

Add the joint glucose and nitrate comparison in peat from the Marcell fen transition and preserve the original design, site and assay limits.

- Match the transect and S3 transition site, three cores per visit and the nine seasonal visits to Methods 2.4; distinguish sampled peat from living surface moss.
- Check Table 4 horizon limits and Table 5 activity per dry soil mass, keeping the less-than sign and separating the two amendment conditions.
- Verify the gas measurement in Methods 2.5 and distinguish the pooled treatment comparison from any unreported horizon-specific contrast.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wetland_upland_transition.yaml; Native identity and source attestation | supports | The study distinguishes the transition along upland-to-fen transects from the central fen and its neighbouring uplands. Two peat horizons beneath the living surface moss provide the soil measurements. |
| E2 | https://doi.org/10.1016/j.scitotenv.2016.01.178; Methods 2.1 and 2.4–2.5, pp. 882–884, S3 fen and upland-to-fen transects, triplicate cores and assay; Table 4, p. 886. | supports | Hill and colleagues collected peat along a downslope transect through the transition between upland and the central S3 fen at the Marcell Experimental Forest in Minnesota. They collected three cores from the transition on each of nine visits during 2011–2013. They separated the living surface moss from the underlying fibric acrotelm and more decomposed catotelm. Fresh soil from each horizon was assayed in site water with either no added glucose or nitrate, or with both substrates added. Nitrous oxide accumulation under acetylene block provided the activity estimate. |
| E3 | https://doi.org/10.1016/j.scitotenv.2016.01.178; Table 4, p. 886, fen watershed Transitional Acrotelm; Table 5, p. 887, mass-based DN and DEA columns; Results 3.4. | supports | In the transition acrotelm, at a mean depth interval of 8–14 cm, mean assayed denitrification activity was 0.02 µmol per g dry soil per day without added glucose or nitrate and 0.65 with both added. Table 5 reports these dry-mass means separately from its rates per unit volume. The paper reports a significant amendment effect across the study and supplies no separate test for this horizon. |
| E4 | https://doi.org/10.1016/j.scitotenv.2016.01.178; Table 4, p. 886, fen watershed Transitional Catotelm; Table 5, p. 887, mass-based DN and DEA columns; Methods 2.5 and Results 3.4. | supports | In the transition catotelm below 14 cm, the corresponding mean activity was &lt;0.01 µmol per g dry soil per day without added glucose or nitrate and 0.07 with both added. These are estimates from headspace nitrous oxide in the laboratory assay. The study gives no within-horizon treatment test or direct field nitrogen gas flux for this comparison. |

## Limits And Additional Notes

- One transition zone in the S3 fen was sampled on nine visits. The cores, horizon subsamples and repeated headspace measurements have different sampling units. The study does not report the number of usable determinations for each Table 5 cell.
- The experiment added glucose and nitrate together. It does not separate the contribution of each amendment. The reported overall difference between conditions has no transition-horizon-specific significance test or uncertainty estimate.
- Acetylene-blocked nitrous oxide accumulation measures denitrification activity under anaerobic assay conditions. The separately estimated field nitrogen budget and the assay with no acetylene do not enter these soil-rate comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T043630Z-marcell-fen-transition-soil-and-denitrification-potential
kind: record
repository: CultureBotAI/HabitatMech
title: Denitrification potential in two peat horizons at a forest-to-fen transition
started_at: '2026-12-20T04:31:40.992781Z'
finished_at: '2026-12-20T04:36:30.377198Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the primary article, Tables 4 and 5, and
    Methods 2.4–2.5, distinguishing the two soil horizons from the surface moss.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In both the acrotelm and the catotelm, mean denitrification activity in the
  soil assay was higher after glucose and nitrate were added together. Activity per
  gram of dry soil was greater in the shallower peat. The original reports treatment
  means for each horizon and an overall test across the study.
source:
  git_revision: 019b0062af20b2b353b757971e249f069729a07e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_upland_transition.yaml
    sha256: 5614f72dbf17215ff36333091012887f4d2bd2a4784c95dd2263bb32b58fce4e
    role: target
  - path: reviews/structured/20261219T151109Z-emiquon-floodplain-transition-soil-and-nitrification/review.yaml
    sha256: 8b82aa5daa7fa9d216c131a90143a4379a72adc5ae555ff4f70d1ddc78243f12
    role: context
targets:
- target_id: habitatmech:GOLD.7465227149
  label: wetland-upland transition soil
  path: data/habitats/terrestrial/wetland_upland_transition.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Authoritative study graph
scope:
  description: Peat horizons from the transition around the S3 fen at the Marcell
    Experimental Forest, tested in laboratory soil assays with or without added glucose
    and nitrate.
  selection: The study distinguishes the transition along upland-to-fen transects
    from the central fen and its neighbouring uplands. Two peat horizons beneath the
    living surface moss provide the soil measurements.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7465227149
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wetland_upland_transition.yaml
  locator: Native identity and source attestation
  summary: The study distinguishes the transition along upland-to-fen transects from
    the central fen and its neighbouring uplands. Two peat horizons beneath the living
    surface moss provide the soil measurements.
  snapshot_sha256: 5614f72dbf17215ff36333091012887f4d2bd2a4784c95dd2263bb32b58fce4e
  accessed_at: '2026-12-20T04:36:30.377198Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2016.01.178
  locator: Methods 2.1 and 2.4–2.5, pp. 882–884, S3 fen and upland-to-fen transects,
    triplicate cores and assay; Table 4, p. 886.
  summary: Hill and colleagues collected peat along a downslope transect through the
    transition between upland and the central S3 fen at the Marcell Experimental Forest
    in Minnesota. They collected three cores from the transition on each of nine visits
    during 2011–2013. They separated the living surface moss from the underlying fibric
    acrotelm and more decomposed catotelm. Fresh soil from each horizon was assayed
    in site water with either no added glucose or nitrate, or with both substrates
    added. Nitrous oxide accumulation under acetylene block provided the activity
    estimate.
  snapshot_sha256: 4e818d51dc6bf8a312b68cd1d6da96ac4501f1c47453dde7da025085bd7632ae
  accessed_at: '2026-12-20T04:36:30.377198Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2016.01.178
  locator: Table 4, p. 886, fen watershed Transitional Acrotelm; Table 5, p. 887,
    mass-based DN and DEA columns; Results 3.4.
  summary: In the transition acrotelm, at a mean depth interval of 8–14 cm, mean assayed
    denitrification activity was 0.02 µmol per g dry soil per day without added glucose
    or nitrate and 0.65 with both added. Table 5 reports these dry-mass means separately
    from its rates per unit volume. The paper reports a significant amendment effect
    across the study and supplies no separate test for this horizon.
  snapshot_sha256: 4e818d51dc6bf8a312b68cd1d6da96ac4501f1c47453dde7da025085bd7632ae
  accessed_at: '2026-12-20T04:36:30.377198Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2016.01.178
  locator: Table 4, p. 886, fen watershed Transitional Catotelm; Table 5, p. 887,
    mass-based DN and DEA columns; Methods 2.5 and Results 3.4.
  summary: In the transition catotelm below 14 cm, the corresponding mean activity
    was <0.01 µmol per g dry soil per day without added glucose or nitrate and 0.07
    with both added. These are estimates from headspace nitrous oxide in the laboratory
    assay. The study gives no within-horizon treatment test or direct field nitrogen
    gas flux for this comparison.
  snapshot_sha256: 4e818d51dc6bf8a312b68cd1d6da96ac4501f1c47453dde7da025085bd7632ae
  accessed_at: '2026-12-20T04:36:30.377198Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_upland_transition.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/marcell-fen-transition-soil-and-denitrification-potential/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/marcell-fen-transition-soil-and-denitrification-potential/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/marcell-fen-transition-soil-and-denitrification-potential/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did joint glucose and nitrate addition affect assayed denitrification
    activity in peat from the forest-to-fen transition?
  outcome: supported
  summary: In both the acrotelm and the catotelm, mean denitrification activity in
    the soil assay was higher after glucose and nitrate were added together. Activity
    per gram of dry soil was greater in the shallower peat. The original reports treatment
    means for each horizon and an overall test across the study.
  target_ids:
  - habitatmech:GOLD.7465227149
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: marcell-fen-transition-soil-and-denitrification-potential
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The transition soil record lacks the joint substrate-addition measurements
    from the Marcell S3 fen.
  description: In both the acrotelm and the catotelm, mean denitrification activity
    in the soil assay was higher after glucose and nitrate were added together. Activity
    per gram of dry soil was greater in the shallower peat. The original reports treatment
    means for each horizon and an overall test across the study.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.7465227149
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the joint glucose and nitrate comparison in peat from the Marcell
    fen transition and preserve the original design, site and assay limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the transect and S3 transition site, three cores per visit and the nine
    seasonal visits to Methods 2.4; distinguish sampled peat from living surface moss.
  - Check Table 4 horizon limits and Table 5 activity per dry soil mass, keeping the
    less-than sign and separating the two amendment conditions.
  - Verify the gas measurement in Methods 2.5 and distinguish the pooled treatment
    comparison from any unreported horizon-specific contrast.
  target_ids:
  - habitatmech:GOLD.7465227149
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Authoritative study graph
limitations:
- One transition zone in the S3 fen was sampled on nine visits. The cores, horizon
  subsamples and repeated headspace measurements have different sampling units. The
  study does not report the number of usable determinations for each Table 5 cell.
- The experiment added glucose and nitrate together. It does not separate the contribution
  of each amendment. The reported overall difference between conditions has no transition-horizon-specific
  significance test or uncertainty estimate.
- Acetylene-blocked nitrous oxide accumulation measures denitrification activity under
  anaerobic assay conditions. The separately estimated field nitrogen budget and the
  assay with no acetylene do not enter these soil-rate comparisons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T151109Z-emiquon-floodplain-transition-soil-and-nitrification
  relationship: follows_up
```
