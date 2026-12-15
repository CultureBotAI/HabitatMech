# Grassland soil carbon stocks along the Hengill geothermal warming gradients

- Review: 20261215T152117Z-hengill-grassland-soil-carbon-stocks
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T15:13:06.500567Z
- Finished UTC: 2026-12-15T15:21:17.269057Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Mass-corrected topsoil carbon stocks declined along the geothermal warming gradients in two Hengill grasslands. Deeper cores were available at one of the sites.

## Scope And Provenance

Organic carbon stocks across two depth intervals and two field sampling campaigns at the Icelandic ForHot site.

Selection: The primary study measured material explicitly identified as soil in unmanaged grassland.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005750 | data/habitats/terrestrial/grassland_soil.yaml | generated | grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-grassland_soil | passed | True | ENVO:00005750 | The committed record passed closed-schema validation. |
| candidate-grassland_soil | passed | True | ENVO:00005750 | The overlay with both independent studies passed native validation. |
| projected-strict | passed | True | ENVO:00005750 | The regenerated candidate passed strict validation. |

## Scientific And Domain Assessments

### Depth, warming gradient and mass correction

evidence: supported. Targets: ENVO:00005750.

The two warming durations contributed topsoil measurements. Comparing the same mass of soil accounts for warming-related changes in bulk density.

## Findings

### F1: Geothermal warming and bulk topsoil carbon stocks are unrepresented

minor / open / confirmed; issue key: grassland-soil-hengill-field-warming-carbon-stocks.

The Hengill study measured organic carbon stocks on replicated natural warming gradients in two Icelandic grasslands. The existing drought experiment concerns another exposure and another carbon measurement.

## Recommended Actions And Acceptance Checks

### ACT1

Add the natural warming observations as a second graph on grassland soil.

- Check Figure 1 against the archived stock column, units, depth and number of usable observations. Preserve the four existing drought edges and their evidence.
- Validate both graphs, inspect a forced one-record canary and validate the append-only history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/grassland_soil.yaml; Existing mechanism and source attestations | supports | The reviewed grassland soil has a drought mesocosm graph. Its earlier study measures extractable carbon and tracer uptake. |
| E2 | https://doi.org/10.5194/bg-19-3381-2022; Appendix A, study site and soil methods | supports | Two areas of unmanaged grassland in the Hengill geothermal area had soils classified as brown Andosols. Only the area with decades of warming had soil deep enough to sample the full 10–30 cm interval. |
| E3 | https://doi.org/10.5194/bg-19-3381-2022; Figure 1a–b, sections 2–3 and Figure B8 | supports | A mixed-effects analysis of the upper 10 cm estimated a decrease of 3.0 ± 0.4 tonnes of carbon per hectare per degree Celsius of warming. The authors corrected for differences in bulk density. They found no significant association in the sampled deeper layer. |
| E4 | https://doi.org/10.5281/zenodo.4745479; stocks_data.csv and metadata.txt | supports | The archived observations identify sampling depth, locality, year, warming and corrected carbon stock. Restricting complete records to the study range recovers the 78 topsoil and 40 subsoil observations reported in Figure 1. |
| E5 | reviews/structured/20261212T112413Z-grassland-current-applied-followup/review.yaml; Previously resolved source-scope and endpoint findings | supports | The previous follow-up resolved two findings concerning the drought graph. Its source and endpoint interpretations remain intact. |

## Limits And Additional Notes

- The cited slope comes from the authors’ mixed-effects analysis. A descriptive fit to the archived topsoil observations provides a separate check on direction.
- Smaller changes in deeper soil may have gone undetected. Medium-term plots supplied topsoil observations only.
- The field study did not assign temperatures randomly. It does not identify a unique biological process responsible for the observed stock gradient.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T152117Z-hengill-grassland-soil-carbon-stocks
kind: record
repository: CultureBotAI/HabitatMech
title: Grassland soil carbon stocks along the Hengill geothermal warming gradients
started_at: '2026-12-15T15:13:06.500567Z'
finished_at: '2026-12-15T15:21:17.269057Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the published figure against the archived
    CSV and data dictionary and verified the archive checksums.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Mass-corrected topsoil carbon stocks declined along the geothermal warming
  gradients in two Hengill grasslands. Deeper cores were available at one of the sites.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/grassland_soil.yaml
    sha256: 1594df62b9ef53897a67759d3910305b57c39165733cbf6551859f1337a0458f
    role: target
  - path: reviews/structured/20261212T112413Z-grassland-current-applied-followup/review.yaml
    sha256: 63d366e8dace4e8cc1d41f5a5a6744e74dfa525caa78561b7f6decaca954fe02
    role: context
targets:
- target_id: ENVO:00005750
  label: grassland soil
  kind: generated
  path: data/habitats/terrestrial/grassland_soil.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: Grassland soil mechanism overlay
scope:
  description: Organic carbon stocks across two depth intervals and two field sampling
    campaigns at the Icelandic ForHot site.
  selection: The primary study measured material explicitly identified as soil in
    unmanaged grassland.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005750
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/grassland_soil.yaml
  locator: Existing mechanism and source attestations
  summary: The reviewed grassland soil has a drought mesocosm graph. Its earlier study
    measures extractable carbon and tracer uptake.
  accessed_at: '2026-12-15T15:21:17.269057Z'
  support: supports
  snapshot_sha256: 1594df62b9ef53897a67759d3910305b57c39165733cbf6551859f1337a0458f
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/bg-19-3381-2022
  locator: Appendix A, study site and soil methods
  summary: Two areas of unmanaged grassland in the Hengill geothermal area had soils
    classified as brown Andosols. Only the area with decades of warming had soil deep
    enough to sample the full 10–30 cm interval.
  accessed_at: '2026-12-15T15:21:17.269057Z'
  support: supports
  snapshot_sha256: 2dd38cb3ec62e7e8caf260628622a67afd7f22be11665e1efa6b9753e3aabdeb
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/bg-19-3381-2022
  locator: Figure 1a–b, sections 2–3 and Figure B8
  summary: A mixed-effects analysis of the upper 10 cm estimated a decrease of 3.0
    ± 0.4 tonnes of carbon per hectare per degree Celsius of warming. The authors
    corrected for differences in bulk density. They found no significant association
    in the sampled deeper layer.
  accessed_at: '2026-12-15T15:21:17.269057Z'
  support: supports
  snapshot_sha256: 2dd38cb3ec62e7e8caf260628622a67afd7f22be11665e1efa6b9753e3aabdeb
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5281/zenodo.4745479
  locator: stocks_data.csv and metadata.txt
  summary: The archived observations identify sampling depth, locality, year, warming
    and corrected carbon stock. Restricting complete records to the study range recovers
    the 78 topsoil and 40 subsoil observations reported in Figure 1.
  accessed_at: '2026-12-15T15:21:17.269057Z'
  support: supports
  snapshot_sha256: df4b1e2957442d7446fb9bc222e248452b7f79f155514a49e4ea1679b7e26c53
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261212T112413Z-grassland-current-applied-followup/review.yaml
  locator: Previously resolved source-scope and endpoint findings
  summary: The previous follow-up resolved two findings concerning the drought graph.
    Its source and endpoint interpretations remain intact.
  accessed_at: '2026-12-15T15:21:17.269057Z'
  support: supports
  snapshot_sha256: 63d366e8dace4e8cc1d41f5a5a6744e74dfa525caa78561b7f6decaca954fe02
checks:
- check_id: C1
  name: baseline-grassland_soil
  command: just validate data/habitats/terrestrial/grassland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: The committed record passed closed-schema validation.
- check_id: C2
  name: candidate-grassland_soil
  command: just validate-causal .temp/hengill-grassland/grassland_soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: The overlay with both independent studies passed native validation.
- check_id: C3
  name: projected-strict
  command: just validate-strict .temp/hengill-grassland/grassland_soil-projected.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: The regenerated candidate passed strict validation.
assessments:
- assessment_id: A1
  area: evidence
  topic: Depth, warming gradient and mass correction
  outcome: supported
  summary: The two warming durations contributed topsoil measurements. Comparing the
    same mass of soil accounts for warming-related changes in bulk density.
  target_ids:
  - ENVO:00005750
  evidence_ids:
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: grassland-soil-hengill-field-warming-carbon-stocks
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Geothermal warming and bulk topsoil carbon stocks are unrepresented
  description: The Hengill study measured organic carbon stocks on replicated natural
    warming gradients in two Icelandic grasslands. The existing drought experiment
    concerns another exposure and another carbon measurement.
  target_ids:
  - ENVO:00005750
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: Grassland soil mechanism overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: ACT1
  description: Add the natural warming observations as a second graph on grassland
    soil.
  target_ids:
  - ENVO:00005750
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: Grassland soil mechanism overlay
  acceptance_checks:
  - Check Figure 1 against the archived stock column, units, depth and number of usable
    observations. Preserve the four existing drought edges and their evidence.
  - Validate both graphs, inspect a forced one-record canary and validate the append-only
    history.
limitations:
- The cited slope comes from the authors’ mixed-effects analysis. A descriptive fit
  to the archived topsoil observations provides a separate check on direction.
- Smaller changes in deeper soil may have gone undetected. Medium-term plots supplied
  topsoil observations only.
- The field study did not assign temperatures randomly. It does not identify a unique
  biological process responsible for the observed stock gradient.
```
