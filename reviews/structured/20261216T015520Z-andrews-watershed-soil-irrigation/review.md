# Soil wetting and drainage on an irrigated hillslope in Watershed 10

- Review: 20261216T015520Z-andrews-watershed-soil-irrigation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:53:42.335381Z
- Finished UTC: 2026-12-16T01:55:20.714539Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After sprinkling began, the upper 0.6 m wetted within 30 minutes and sensors below 0.9 m responded after 150 minutes. Profile-average volumetric water content declined from 21.5% at shutoff to 14.4% ten days later.

## Scope And Provenance

A 172 m² hillslope plot irrigated for 24.4 days in summer 2005 in Watershed 10 of the H. J. Andrews Experimental Forest, Oregon.

Selection: The probes measured soil in a named catchment, providing a field example of the watershed soil material. The footprint of the measurements was the irrigated hillslope plot.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2b005cd432 | data/habitats/terrestrial/watershed_soil.yaml | generated | watershed soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.2b005cd432 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.2b005cd432 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.2b005cd432 | The native validation passed. |

## Scientific And Domain Assessments

### Depth-specific wetting and profile drainage in watershed soil during field irrigation

evidence: supported. Targets: habitatmech:GOLD.2b005cd432.

Time domain reflectometry measured water content within the plot. The paper calculated storage and deep seepage separately from the moisture measurements.

## Findings

### F1: Depth-specific wetting and profile drainage in watershed soil during field irrigation has direct field evidence

minor / open / confirmed; issue key: andrews-watershed-soil-irrigation.

Time domain reflectometry measured water content within the plot. The paper calculated storage and deep seepage separately from the moisture measurements.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured soil wetting by depth and the post-irrigation soil-moisture recession to watershed soil.

- Retain the hillslope footprint and soil depths assigned to each wetting response.
- Keep time domain reflectometry measurements distinct from derived water-budget terms.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/watershed_soil.yaml; Native identity and source attestation | supports | The probes measured soil in a named catchment, providing a field example of the watershed soil material. The footprint of the measurements was the irrigated hillslope plot. |
| E2 | https://doi.org/10.1002/hyp.7788; Graham et al. (2010), Soil moisture methods and Change in storage—soil moisture results, Figure 6. | supports | An in-place soil profile array tracked wetting after sprinklers started and drying after they stopped. The report gives average profile water content and the fraction of working sensor segments. |

## Limits And Additional Notes

- This experiment covered one hillslope plot in summer 2005. Fifty-seven of 120 sensor segments yielded consistent measurements.
- The study used factory calibration. The post-irrigation values summarize the monitored profile.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T015520Z-andrews-watershed-soil-irrigation
kind: record
repository: CultureBotAI/HabitatMech
title: Soil wetting and drainage on an irrigated hillslope in Watershed 10
started_at: '2026-12-16T01:53:42.335381Z'
finished_at: '2026-12-16T01:55:20.714539Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study results and checked their site, compartment
    and comparison against the generated record and prior review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After sprinkling began, the upper 0.6 m wetted within 30 minutes and sensors
  below 0.9 m responded after 150 minutes. Profile-average volumetric water content
  declined from 21.5% at shutoff to 14.4% ten days later.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/watershed_soil.yaml
    sha256: 88d6beb9b4c85b7158a948a45164544076995b3a244911c4e993be7c94527eb0
    role: target
  - path: reviews/structured/20261212T045738Z-watershed-soil-scope-and-assay-proposal/review.yaml
    sha256: b0b2b6dd1e0ba41d46c8e67c2af0a6922524e0cdbf9690b0694fa31f390bf160
    role: context
targets:
- target_id: habitatmech:GOLD.2b005cd432
  label: watershed soil
  path: data/habitats/terrestrial/watershed_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Authoritative study graph
scope:
  description: A 172 m² hillslope plot irrigated for 24.4 days in summer 2005 in Watershed
    10 of the H. J. Andrews Experimental Forest, Oregon.
  selection: The probes measured soil in a named catchment, providing a field example
    of the watershed soil material. The footprint of the measurements was the irrigated
    hillslope plot.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2b005cd432
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/watershed_soil.yaml
  locator: Native identity and source attestation
  summary: The probes measured soil in a named catchment, providing a field example
    of the watershed soil material. The footprint of the measurements was the irrigated
    hillslope plot.
  snapshot_sha256: 88d6beb9b4c85b7158a948a45164544076995b3a244911c4e993be7c94527eb0
  accessed_at: '2026-12-16T01:55:20.714539Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/hyp.7788
  locator: Graham et al. (2010), Soil moisture methods and Change in storage—soil
    moisture results, Figure 6.
  summary: An in-place soil profile array tracked wetting after sprinklers started
    and drying after they stopped. The report gives average profile water content
    and the fraction of working sensor segments.
  snapshot_sha256: 05c6ba3a2eb905c287967749c9fa3c2ab416916ccb99e5af4e3471f2bf11f4ed
  accessed_at: '2026-12-16T01:55:20.714539Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/watershed_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/andrews-watershed-soil-irrigation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/andrews-watershed-soil-irrigation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/andrews-watershed-soil-irrigation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Depth-specific wetting and profile drainage in watershed soil during field
    irrigation
  outcome: supported
  summary: Time domain reflectometry measured water content within the plot. The paper
    calculated storage and deep seepage separately from the moisture measurements.
  target_ids:
  - habitatmech:GOLD.2b005cd432
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: andrews-watershed-soil-irrigation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Depth-specific wetting and profile drainage in watershed soil during field
    irrigation has direct field evidence
  description: Time domain reflectometry measured water content within the plot. The
    paper calculated storage and deep seepage separately from the moisture measurements.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.2b005cd432
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured soil wetting by depth and the post-irrigation soil-moisture
    recession to watershed soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the hillslope footprint and soil depths assigned to each wetting response.
  - Keep time domain reflectometry measurements distinct from derived water-budget
    terms.
  target_ids:
  - habitatmech:GOLD.2b005cd432
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Authoritative study graph
limitations:
- This experiment covered one hillslope plot in summer 2005. Fifty-seven of 120 sensor
  segments yielded consistent measurements.
- The study used factory calibration. The post-irrigation values summarize the monitored
  profile.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T045738Z-watershed-soil-scope-and-assay-proposal
  relationship: The prior review documents the source identity and its existing qualifications.
```
