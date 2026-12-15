# Seasonal measurements within Antarctic dry permafrost at University Valley

- Review: 20261215T220015Z-university-valley-dry-permafrost-vapour
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:56:12.753678Z
- Finished UTC: 2026-12-15T22:00:15.934349Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing amendment assay addresses an experimentally introduced isolate. The station profile and its archived field readings document an independent physical comparison within the dry layer.

## Scope And Provenance

One dry soil layer over an ice table at the University Valley main weather station.

Selection: One meteorological station at 1677 m elevation in University Valley, Antarctica, observed near-surface dry ground at approximately 1–3 cm and 20 cm within the dry soil. The underlying ice table was at 42 cm.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.52092cfbb2 | data/habitats/terrestrial/dry_permafrost.yaml | generated | dry permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.52092cfbb2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.52092cfbb2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.52092cfbb2 | The native validation passed. |

## Scientific And Domain Assessments

### Ground temperature, water vapour lag and seasonal vapour gradients in dry permafrost

evidence: supported. Targets: habitatmech:GOLD.52092cfbb2.

The calibrated HOBO data file for the main weather station gives mean 20 cm soil temperature of −10.10 °C in January 2010 (744 hourly readings) and −28.28 °C in April 2010 (720). Both values use complete calendar months at one sensor. Figure 5a–b and its adjoining Results describe about a three-day lag in 20 cm vapour density relative to the soil surface. The observed density ordering implies predominantly upward diffusion in April and downward diffusion during snowy December conditions. Brief reversals occurred.

## Findings

### F1: Dry permafrost lacks directly measured seasonal field evidence

minor / open / confirmed; issue key: university-valley-dry-permafrost-vapour.

The existing graph records a laboratory amendment. Calibrated soil temperature and field-based vapour profiles from a site with a dry layer above ice supply a separately attributable environmental observation.

## Recommended Actions And Acceptance Checks

### ACT1

Add the University Valley dry-layer station observations while preserving the historical isolate amendment graph and its scope.

- Verify the dry layer, 20 cm sensor and 42 cm ice boundary against the original environmental data and Figure 5.
- Reproduce the two monthly temperature summaries from the calibrated main-station file in Zenodo version 10553882. Separate measured inputs, calculated vapour density and inferred diffusion.
- Preserve the native label, historical source, hierarchy, existing graph and past events. Compare all native concept objects and assignments, force the owner canary and run scoped strict checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/dry_permafrost.yaml; Native definition, parent, frozen GOLD node 7967, one organism assertion, existing graph and events | supports | The material is permafrost lacking substantial ice cement. The historical graph concerns one selected laboratory amendment. Both remain intact. |
| E2 | reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml; Resolved F1 on the dry-permafrost definition citation | supports | The previous review resolved an unrelated definition-citation mismatch. Its resolved status remains intact. This review addresses the independent field-data gap. |
| E3 | https://doi.org/10.1017/S0954102025100448; Environmental data, Figure 5a–d and associated Results | supports | One meteorological station at 1677 m elevation in University Valley, Antarctica, observed near-surface dry ground at approximately 1–3 cm and 20 cm within the dry soil. The underlying ice table was at 42 cm. McKay et al. used field temperature and relative humidity to calculate vapour density in the dry layer. They used the temperature of the ice boundary and saturation with respect to ice for its vapour density. Figure 5a–b and its adjoining Results describe about a three-day lag in 20 cm vapour density relative to the soil surface. The observed density ordering implies predominantly upward diffusion in April and downward diffusion during snowy December conditions. Brief reversals occurred. |
| E4 | https://doi.org/10.5281/zenodo.10553882; UniversityV_09_10_Hobo_WeatherStation_data_good_only_calibrated.txt; DateTime and cm20_T fields, January and April 2010 | supports | The calibrated HOBO data file for the main weather station gives mean 20 cm soil temperature of −10.10 °C in January 2010 (744 hourly readings) and −28.28 °C in April 2010 (720). Both values use complete calendar months at one sensor. |

## Limits And Additional Notes

- The lag is the authors’ approximate reading of two time windows. Concentration gradients indicate possible diffusive direction. The study does not directly measure vapour flux. Modelled snow scenarios are separate from these field observations.
- These are repeated readings in one profile. January and April values summarize full specific calendar months. No independent treatment stations or causal snow effect are established.
- The frozen GOLD source has one organism assertion. This field profile has no demonstrated link to that individual or to the exact material used in the historical assay.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T220015Z-university-valley-dry-permafrost-vapour
kind: record
repository: CultureBotAI/HabitatMech
title: Seasonal measurements within Antarctic dry permafrost at University Valley
started_at: '2026-12-15T21:56:12.753678Z'
finished_at: '2026-12-15T22:00:15.934349Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher original and Figure 5, checked the native
    habitat against the site profile, verified the authors’ calibrated data against
    its Zenodo manifest and calculated full-month summaries. An independent reader
    checked Figure 5 and the distinction between measured temperature, calculated
    density and inferred transport.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The existing amendment assay addresses an experimentally introduced isolate.
  The station profile and its archived field readings document an independent physical
  comparison within the dry layer.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/dry_permafrost.yaml
    sha256: c3da85a33562c0faeab49e30cb13389ce138f6a5fe98306c0d2421f50d16cd28
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml
    sha256: 6f217e0d84d2f6df37369d9ae924b685010056dd5651a833def2be23ef560f07
    role: context
targets:
- target_id: habitatmech:GOLD.52092cfbb2
  label: dry permafrost
  path: data/habitats/terrestrial/dry_permafrost.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_permafrost.yaml
    role: Authoritative study graph
scope:
  description: One dry soil layer over an ice table at the University Valley main
    weather station.
  selection: One meteorological station at 1677 m elevation in University Valley,
    Antarctica, observed near-surface dry ground at approximately 1–3 cm and 20 cm
    within the dry soil. The underlying ice table was at 42 cm.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.52092cfbb2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/dry_permafrost.yaml
  locator: Native definition, parent, frozen GOLD node 7967, one organism assertion,
    existing graph and events
  summary: The material is permafrost lacking substantial ice cement. The historical
    graph concerns one selected laboratory amendment. Both remain intact.
  snapshot_sha256: c3da85a33562c0faeab49e30cb13389ce138f6a5fe98306c0d2421f50d16cd28
  accessed_at: '2026-12-15T22:00:15.934349Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml
  locator: Resolved F1 on the dry-permafrost definition citation
  summary: The previous review resolved an unrelated definition-citation mismatch.
    Its resolved status remains intact. This review addresses the independent field-data
    gap.
  snapshot_sha256: 6f217e0d84d2f6df37369d9ae924b685010056dd5651a833def2be23ef560f07
  accessed_at: '2026-12-15T22:00:15.934349Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1017/S0954102025100448
  locator: Environmental data, Figure 5a–d and associated Results
  summary: One meteorological station at 1677 m elevation in University Valley, Antarctica,
    observed near-surface dry ground at approximately 1–3 cm and 20 cm within the
    dry soil. The underlying ice table was at 42 cm. McKay et al. used field temperature
    and relative humidity to calculate vapour density in the dry layer. They used
    the temperature of the ice boundary and saturation with respect to ice for its
    vapour density. Figure 5a–b and its adjoining Results describe about a three-day
    lag in 20 cm vapour density relative to the soil surface. The observed density
    ordering implies predominantly upward diffusion in April and downward diffusion
    during snowy December conditions. Brief reversals occurred.
  snapshot_sha256: 749416df3b1c3de64dacf02040817382ba05e711469f9dd4a386230b16cb9915
  accessed_at: '2026-12-15T22:00:15.934349Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5281/zenodo.10553882
  locator: UniversityV_09_10_Hobo_WeatherStation_data_good_only_calibrated.txt; DateTime
    and cm20_T fields, January and April 2010
  summary: The calibrated HOBO data file for the main weather station gives mean 20
    cm soil temperature of −10.10 °C in January 2010 (744 hourly readings) and −28.28
    °C in April 2010 (720). Both values use complete calendar months at one sensor.
  snapshot_sha256: dc85d4a15723193044c909f761f10cf8e1272912073b378300bdcf5832ccab0c
  accessed_at: '2026-12-15T22:00:15.934349Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/dry_permafrost.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/university-valley-dry-permafrost-vapour/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/university-valley-dry-permafrost-vapour/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/university-valley-dry-permafrost-vapour/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Ground temperature, water vapour lag and seasonal vapour gradients in dry
    permafrost
  outcome: supported
  summary: The calibrated HOBO data file for the main weather station gives mean 20
    cm soil temperature of −10.10 °C in January 2010 (744 hourly readings) and −28.28
    °C in April 2010 (720). Both values use complete calendar months at one sensor.
    Figure 5a–b and its adjoining Results describe about a three-day lag in 20 cm
    vapour density relative to the soil surface. The observed density ordering implies
    predominantly upward diffusion in April and downward diffusion during snowy December
    conditions. Brief reversals occurred.
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: university-valley-dry-permafrost-vapour
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Dry permafrost lacks directly measured seasonal field evidence
  description: The existing graph records a laboratory amendment. Calibrated soil
    temperature and field-based vapour profiles from a site with a dry layer above
    ice supply a separately attributable environmental observation.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_permafrost.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the University Valley dry-layer station observations while preserving
    the historical isolate amendment graph and its scope.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the dry layer, 20 cm sensor and 42 cm ice boundary against the original
    environmental data and Figure 5.
  - Reproduce the two monthly temperature summaries from the calibrated main-station
    file in Zenodo version 10553882. Separate measured inputs, calculated vapour density
    and inferred diffusion.
  - Preserve the native label, historical source, hierarchy, existing graph and past
    events. Compare all native concept objects and assignments, force the owner canary
    and run scoped strict checks.
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_permafrost.yaml
    role: Authoritative study graph
limitations:
- The lag is the authors’ approximate reading of two time windows. Concentration gradients
  indicate possible diffusive direction. The study does not directly measure vapour
  flux. Modelled snow scenarios are separate from these field observations.
- These are repeated readings in one profile. January and April values summarize full
  specific calendar months. No independent treatment stations or causal snow effect
  are established.
- The frozen GOLD source has one organism assertion. This field profile has no demonstrated
  link to that individual or to the exact material used in the historical assay.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T115342Z-permafrost-variants-current-applied-followup
  relationship: The previous review resolved an unrelated definition-citation mismatch.
    Its resolved status remains intact. This review addresses the independent field-data
    gap.
```
