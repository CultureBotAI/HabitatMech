# Organic carbon and total nitrogen in two long-term Broadbalk arable strips

- Review: 20261215T180645Z-broadbalk-arable-topsoil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T18:05:06.791698Z
- Finished UTC: 2026-12-15T18:06:45.475213Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The continuous-wheat section at Broadbalk includes a strip receiving farmyard manure and a strip assigned the nil fertilizer treatment. The original soil dataset records higher topsoil organic carbon and total nitrogen concentrations in the manured strip at repeated sampling dates.

## Scope And Provenance

Section 1, strips 2.2 and 3, of Rothamsted’s Broadbalk experiment, using matched 0–23 cm wheat-field soil samples from 1992 through 2020.

Selection: The field supports repeated arable crops and has a documented fertilizer history, sampling depth and paired sampling dates in an open research dataset.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005742 | data/habitats/terrestrial/arable_soil.yaml | generated | arable soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005742 | The native validation passed. |
| overlay | passed | True | ENVO:00005742 | The native validation passed. |
| strict | passed | True | ENVO:00005742 | The native validation passed. |

## Scientific And Domain Assessments

### Repeated measurements of carbon and nitrogen in fixed treatment strips

evidence: supported. Targets: ENVO:00005742.

In 2020, strip 2.2 contained 3.1804% organic carbon and 0.3062% total nitrogen. Strip 3 contained 0.9079% organic carbon and 0.1010% total nitrogen. The dataset identifies the crop, manure treatment and topsoil depth on both rows.

## Findings

### F1: The arable soil record lacks a long-term field comparison of manure and soil carbon and nitrogen

minor / open / confirmed; issue key: broadbalk-arable-topsoil.

The existing graph describes a short acetylene incubation. An independent long-term wheat experiment documents how nutrient concentrations differed between fixed topsoil treatment strips.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Broadbalk Section 1 comparison of strips 2.2 and 3 across seven dates, including field carbon and nitrogen concentrations for the 2020 topsoil samples.

- Verify the treatment level, crop, depth and matching sampling date for each pair of records.
- Verify the 2020 concentration values and the direction of both contrasts at all seven measured dates.
- Preserve the fixed-strip design and distinguish concentrations from areal stocks and rates of accumulation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/arable_soil.yaml; ENVO definition, GOLD arable soil source and existing acetylene incubation | supports | Broadbalk is an arable field managed for wheat. Its field measurements extend the existing incubation evidence. |
| E2 | https://doi.org/10.23637/rbk1-bksoils-01; Glendining, Gregory and Poulton (2025), soil_data, Section 1 strips 2.2 and 3, depth 0–23 cm, and fym_factor_data and fields_metadata worksheets | supports | Seven concurrent measurements in 1992–2020 show higher topsoil organic carbon and total nitrogen in the manured strip. The table identifies strip-specific treatments and distinguishes concentrations from stocks. |
| E3 | https://doi.org/10.23637/rbk1-bksoils-01; Rothamsted e-RA dataset documentation, sampling, methods, treatment timing and estimated starting values | supports | The archive documents measured topsoil properties, separate estimated baseline values for 1843 and the cropping histories of experiment sections. |

## Limits And Additional Notes

- Dates are repeated measurements of the same two strips. They do not provide seven independent treatment replicates.
- The selected rows describe a particular section of the Broadbalk wheat experiment. The 2015 crop was spring wheat. The six other sampling years had winter wheat.
- Organic carbon and total nitrogen are expressed as percentages of soil mass. These concentrations do not measure sequestration rates or total stocks.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T180645Z-broadbalk-arable-topsoil
kind: record
repository: CultureBotAI/HabitatMech
title: Organic carbon and total nitrogen in two long-term Broadbalk arable strips
started_at: '2026-12-15T18:05:06.791698Z'
finished_at: '2026-12-15T18:06:45.475213Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator verified the two native plot codes and dates, read
    the treatment and analytical metadata, and compared the original values across
    seven sampling years in the Rothamsted workbook.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The continuous-wheat section at Broadbalk includes a strip receiving farmyard
  manure and a strip assigned the nil fertilizer treatment. The original soil dataset
  records higher topsoil organic carbon and total nitrogen concentrations in the manured
  strip at repeated sampling dates.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/arable_soil.yaml
    sha256: f0f6ff9d5fe7276b30f5e6946d85635fc0b82beb2003513336f1a28d1b325f57
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
targets:
- target_id: ENVO:00005742
  label: arable soil
  path: data/habitats/terrestrial/arable_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
scope:
  description: Section 1, strips 2.2 and 3, of Rothamsted’s Broadbalk experiment,
    using matched 0–23 cm wheat-field soil samples from 1992 through 2020.
  selection: The field supports repeated arable crops and has a documented fertilizer
    history, sampling depth and paired sampling dates in an open research dataset.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005742
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/arable_soil.yaml
  locator: ENVO definition, GOLD arable soil source and existing acetylene incubation
  summary: Broadbalk is an arable field managed for wheat. Its field measurements
    extend the existing incubation evidence.
  snapshot_sha256: f0f6ff9d5fe7276b30f5e6946d85635fc0b82beb2003513336f1a28d1b325f57
  accessed_at: '2026-12-15T18:06:45.475213Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.23637/rbk1-bksoils-01
  locator: Glendining, Gregory and Poulton (2025), soil_data, Section 1 strips 2.2
    and 3, depth 0–23 cm, and fym_factor_data and fields_metadata worksheets
  summary: Seven concurrent measurements in 1992–2020 show higher topsoil organic
    carbon and total nitrogen in the manured strip. The table identifies strip-specific
    treatments and distinguishes concentrations from stocks.
  snapshot_sha256: 25ae77d79222173e39ef56464ee9ff0bef606553296314f5c8aec8509c063616
  accessed_at: '2026-12-15T18:06:45.475213Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.23637/rbk1-bksoils-01
  locator: Rothamsted e-RA dataset documentation, sampling, methods, treatment timing
    and estimated starting values
  summary: The archive documents measured topsoil properties, separate estimated baseline
    values for 1843 and the cropping histories of experiment sections.
  snapshot_sha256: 9ee00622a19bf954c3beeacca6ba95cb387a34ef6aca50b83d4f68768c37b650
  accessed_at: '2026-12-15T18:06:45.475213Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/arable_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/broadbalk-arable-topsoil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/broadbalk-arable-topsoil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/broadbalk-arable-topsoil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Repeated measurements of carbon and nitrogen in fixed treatment strips
  outcome: supported
  summary: In 2020, strip 2.2 contained 3.1804% organic carbon and 0.3062% total nitrogen.
    Strip 3 contained 0.9079% organic carbon and 0.1010% total nitrogen. The dataset
    identifies the crop, manure treatment and topsoil depth on both rows.
  target_ids:
  - ENVO:00005742
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: broadbalk-arable-topsoil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The arable soil record lacks a long-term field comparison of manure and soil
    carbon and nitrogen
  description: The existing graph describes a short acetylene incubation. An independent
    long-term wheat experiment documents how nutrient concentrations differed between
    fixed topsoil treatment strips.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Broadbalk Section 1 comparison of strips 2.2 and 3 across seven
    dates, including field carbon and nitrogen concentrations for the 2020 topsoil
    samples.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the treatment level, crop, depth and matching sampling date for each pair
    of records.
  - Verify the 2020 concentration values and the direction of both contrasts at all
    seven measured dates.
  - Preserve the fixed-strip design and distinguish concentrations from areal stocks
    and rates of accumulation.
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
limitations:
- Dates are repeated measurements of the same two strips. They do not provide seven
  independent treatment replicates.
- The selected rows describe a particular section of the Broadbalk wheat experiment.
  The 2015 crop was spring wheat. The six other sampling years had winter wheat.
- Organic carbon and total nitrogen are expressed as percentages of soil mass. These
  concentrations do not measure sequestration rates or total stocks.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: Earlier applied review that includes the arable soil incubation graph
```
