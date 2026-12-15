# Measured groundwater in three coastal acid sulfate soil fields at Söderfjärden

- Review: 20261215T181328Z-coastal-acid-sulfate-soil-groundwater
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T18:11:40.304895Z
- Finished UTC: 2026-12-15T18:13:28.452002Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Söderfjärden, the field under controlled drainage with supplemental irrigation had the shallowest median groundwater, 92 cm below the surface. Medians were 100 cm with controlled drainage and 126 cm with conventional drainage. Over the stated monitoring interval these fields reached the sulfidic Cg horizon on 137, 259 and 631 days, respectively. Each regime occupied one field.

## Scope And Provenance

Physical groundwater observations within a confirmed coastal acid sulfate soil in western Finland.

Selection: The owner has one prepared-soil reactor graph. The field study documents the setting and provides directly measured groundwater data for individual fields.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6d518b2c16 | data/habitats/terrestrial/acid_sulfate_soil.yaml | generated | coastal acid sulfate soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Original record | passed | True | habitatmech:GOLD.6d518b2c16 | Native closed-schema validation passed. |
| Proposed graph overlay | passed | True | habitatmech:GOLD.6d518b2c16 | Native validation passed for the overlay containing both graphs. |
| Projected record | passed | True | habitatmech:GOLD.6d518b2c16 | The projected record passed strict validation. |
| Complete native projection | passed | True | habitatmech:GOLD.6d518b2c16 | Only the selected owner differed among 3,218 native concepts, and every path assignment was identical. |

## Scientific And Domain Assessments

### Material and source scope

identity: supported. Targets: habitatmech:GOLD.6d518b2c16.

The studied substrate is coastal acid sulfate soil derived from sulfidic marine sediment. Neither the GOLD attestation nor the earlier laboratory specimen identifies the fields. The original identity and previously resolved synonym question stand.

### Field monitoring and replication

graph: supported. Targets: habitatmech:GOLD.6d518b2c16.

The three drainage systems were implemented on different single fields. Record descriptive field comparisons with actual depth and count units. Each set of repeated observations applies to one site and cannot isolate drainage effects from field differences.

## Findings

### F1: The coastal acid sulfate soil record lacks measured field water-table evidence

minor / open / confirmed; issue key: coastal-acid-sulfate-soil-managed-field-groundwater.

The current graph reports a reactor study. A different coastal acid sulfate soil study measured groundwater in three fields under distinct drainage practices and reported water-table depth and days reaching the sulfidic soil horizon.

## Recommended Actions And Acceptance Checks

### ACT1

Add one field graph with separate outcomes for depth below the surface and counted days reaching the Cg horizon.

- Check field assignment, comparison order, units, absence of supplementary irrigation in 2015 and 2017, and the cumulative observation window.
- Verify that the existing reactor graph, prior evidence and histories, native source path, absence of counts, parents and alias fields all survive the forced canary.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/acid_sulfate_soil.yaml; Native definition, two parents and sole GOLD source | supports | The minted owner denotes coastal acid sulfate soil and preserves the complete GOLD path through coastal area. The frozen GOLD path row reports zero organism, study and BioSample assertions. The generated attestation omits a count. The source path does not identify the Finnish field sites. |
| E2 | curation/causal_graphs/acid_sulfate_soil.yaml; The three pre-existing laboratory leaching edges from Wu et al. (2013) | supports | The original graph reports prepared soil from Risofladan and laboratory slurry measurements. Its bounded findings remain useful, and do not describe a field water table. |
| E3 | https://doi.org/10.1007/s10661-020-08697-1; Yli-Halla et al. (2020), Experimental field and its management, Figure 1 | supports | The Söderfjärden polder is reclaimed coastal farmland on Holocene sulfidic marine sediment. Three adjacent fields were hydrologically isolated. The soil profile contains acidified Bg and BCg horizons above the sulfidic Cg starting below 150 cm. Each regime occupied one field. |
| E4 | https://doi.org/10.1007/s10661-020-08697-1; Water management and groundwater level, Figure 4a–d and Results on page 8 | supports | Reported median groundwater depths below the surface were 92 cm under controlled drainage with supplemental irrigation, 100 cm under controlled drainage alone and 126 cm under conventional drainage. One continuous logger and three manual positions per field monitored groundwater. |
| E5 | https://doi.org/10.1007/s10661-020-08697-1; Results on page 8, critical Cg horizon and period November 2011 through December 2017 | supports | The authors counted 137, 259 and 631 days respectively on which the water table reached the Cg horizon. The supplementary-irrigation field received no supplemental water in 2015 and 2017. Dredging of the main ditch and year-to-year variation affect interpretation. |
| E6 | reviews/structured/20261212T123157Z-coastal-acid-sulfate-current-followup/review.yaml; Prior alias-scope finding F1 | supports | This prior finding concerns the overly broad native exact alias. The current field case makes no changes to identity or aliases. |
| E7 | https://github.com/CultureBotAI/HabitatMech/blob/ef55cf0c5fbf43365a79028a6749ca46d174f6f3/reviews/structured/20261215T114525Z-thirteen-habitats-applied-followup/review.yaml; Subsequent principal review 20261215T114525Z-thirteen-habitats-applied-followup, F4 | supports | The successor records resolution of the separate coastal acid sulfate soil alias. Its disposition remains intact. |

## Limits And Additional Notes

- Repeated measurements and multiple pipe positions in the same field do not provide independent field replication. The reported comparisons describe these specific fields.
- Days reaching the sulfidic horizon measure groundwater position. No assumption of daily oxidation or acid production follows from these counts.
- The earlier Risofladan study used different soil material and addressed laboratory leaching.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T181328Z-coastal-acid-sulfate-soil-groundwater
kind: record
repository: CultureBotAI/HabitatMech
title: Measured groundwater in three coastal acid sulfate soil fields at Söderfjärden
started_at: '2026-12-15T18:11:40.304895Z'
finished_at: '2026-12-15T18:13:28.452002Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the site, methods, soil profile, field layout,
    Figure 4 and groundwater Results in the original publication. An independent reader
    confirmed both reported comparisons, treatment dates and the lack of replicate
    fields.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Söderfjärden, the field under controlled drainage with supplemental irrigation
  had the shallowest median groundwater, 92 cm below the surface. Medians were 100
  cm with controlled drainage and 126 cm with conventional drainage. Over the stated
  monitoring interval these fields reached the sulfidic Cg horizon on 137, 259 and
  631 days, respectively. Each regime occupied one field.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/acid_sulfate_soil.yaml
    sha256: 3e75f3580d3c643e37e1519abc3fc139eaab0ae62a5734246e3ed6b66a5ca338
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/acid_sulfate_soil.yaml
    sha256: 91b8c1184256c9d05e7113950f472d86542f34e1cabbf5ce3372de56ee96b002
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261210T111202Z-acid_sulfate_soil-causal-pending-checks/review.yaml
    sha256: 918f46a60cceb0fde6bd48aef9205b15754b4a23c99d562971c1300526d674c2
    role: context
  - path: reviews/structured/20261212T123157Z-coastal-acid-sulfate-current-followup/review.yaml
    sha256: 0e44caf5a0df16de26a7f5c1af106f2369cc82c4e218200d92552b6b1fbfd4ef
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.6d518b2c16
  label: coastal acid sulfate soil
  path: data/habitats/terrestrial/acid_sulfate_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative coastal acid sulfate soil graph overlay
scope:
  description: Physical groundwater observations within a confirmed coastal acid sulfate
    soil in western Finland.
  selection: The owner has one prepared-soil reactor graph. The field study documents
    the setting and provides directly measured groundwater data for individual fields.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6d518b2c16
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/acid_sulfate_soil.yaml
  locator: Native definition, two parents and sole GOLD source
  accessed_at: '2026-12-15T18:13:28.452002Z'
  support: supports
  summary: The minted owner denotes coastal acid sulfate soil and preserves the complete
    GOLD path through coastal area. The frozen GOLD path row reports zero organism,
    study and BioSample assertions. The generated attestation omits a count. The source
    path does not identify the Finnish field sites.
  snapshot_sha256: 91b8c1184256c9d05e7113950f472d86542f34e1cabbf5ce3372de56ee96b002
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/acid_sulfate_soil.yaml
  locator: The three pre-existing laboratory leaching edges from Wu et al. (2013)
  accessed_at: '2026-12-15T18:13:28.452002Z'
  support: supports
  summary: The original graph reports prepared soil from Risofladan and laboratory
    slurry measurements. Its bounded findings remain useful, and do not describe a
    field water table.
  snapshot_sha256: 3e75f3580d3c643e37e1519abc3fc139eaab0ae62a5734246e3ed6b66a5ca338
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10661-020-08697-1
  locator: Yli-Halla et al. (2020), Experimental field and its management, Figure
    1
  accessed_at: '2026-12-15T18:13:28.452002Z'
  support: supports
  summary: The Söderfjärden polder is reclaimed coastal farmland on Holocene sulfidic
    marine sediment. Three adjacent fields were hydrologically isolated. The soil
    profile contains acidified Bg and BCg horizons above the sulfidic Cg starting
    below 150 cm. Each regime occupied one field.
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10661-020-08697-1
  locator: Water management and groundwater level, Figure 4a–d and Results on page
    8
  accessed_at: '2026-12-15T18:13:28.452002Z'
  support: supports
  summary: Reported median groundwater depths below the surface were 92 cm under controlled
    drainage with supplemental irrigation, 100 cm under controlled drainage alone
    and 126 cm under conventional drainage. One continuous logger and three manual
    positions per field monitored groundwater.
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10661-020-08697-1
  locator: Results on page 8, critical Cg horizon and period November 2011 through
    December 2017
  accessed_at: '2026-12-15T18:13:28.452002Z'
  support: supports
  summary: The authors counted 137, 259 and 631 days respectively on which the water
    table reached the Cg horizon. The supplementary-irrigation field received no supplemental
    water in 2015 and 2017. Dredging of the main ditch and year-to-year variation
    affect interpretation.
- evidence_id: E6
  kind: record_content
  reference: reviews/structured/20261212T123157Z-coastal-acid-sulfate-current-followup/review.yaml
  locator: Prior alias-scope finding F1
  accessed_at: '2026-12-15T18:13:28.452002Z'
  support: supports
  summary: This prior finding concerns the overly broad native exact alias. The current
    field case makes no changes to identity or aliases.
  snapshot_sha256: 0e44caf5a0df16de26a7f5c1af106f2369cc82c4e218200d92552b6b1fbfd4ef
- evidence_id: E7
  kind: record_content
  reference: https://github.com/CultureBotAI/HabitatMech/blob/ef55cf0c5fbf43365a79028a6749ca46d174f6f3/reviews/structured/20261215T114525Z-thirteen-habitats-applied-followup/review.yaml
  locator: Subsequent principal review 20261215T114525Z-thirteen-habitats-applied-followup,
    F4
  accessed_at: '2026-12-15T18:13:28.452002Z'
  support: supports
  summary: The successor records resolution of the separate coastal acid sulfate soil
    alias. Its disposition remains intact.
checks:
- check_id: C1
  name: Original record
  command: just validate data/habitats/terrestrial/acid_sulfate_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: Native closed-schema validation passed.
- check_id: C2
  name: Proposed graph overlay
  command: just validate-causal .temp/soder/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: Native validation passed for the overlay containing both graphs.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/soder/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The projected record passed strict validation.
- check_id: C4
  name: Complete native projection
  command: python .temp/soder/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: Only the selected owner differed among 3,218 native concepts, and every
    path assignment was identical.
assessments:
- assessment_id: A1
  area: identity
  topic: Material and source scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  summary: The studied substrate is coastal acid sulfate soil derived from sulfidic
    marine sediment. Neither the GOLD attestation nor the earlier laboratory specimen
    identifies the fields. The original identity and previously resolved synonym question
    stand.
- assessment_id: A2
  area: graph
  topic: Field monitoring and replication
  outcome: supported
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The three drainage systems were implemented on different single fields.
    Record descriptive field comparisons with actual depth and count units. Each set
    of repeated observations applies to one site and cannot isolate drainage effects
    from field differences.
findings:
- finding_id: F1
  issue_key: coastal-acid-sulfate-soil-managed-field-groundwater
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The coastal acid sulfate soil record lacks measured field water-table evidence
  description: The current graph reports a reactor study. A different coastal acid
    sulfate soil study measured groundwater in three fields under distinct drainage
    practices and reported water-table depth and days reaching the sulfidic soil horizon.
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative coastal acid sulfate soil graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Add one field graph with separate outcomes for depth below the surface
    and counted days reaching the Cg horizon.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative coastal acid sulfate soil graph overlay
  acceptance_checks:
  - Check field assignment, comparison order, units, absence of supplementary irrigation
    in 2015 and 2017, and the cumulative observation window.
  - Verify that the existing reactor graph, prior evidence and histories, native source
    path, absence of counts, parents and alias fields all survive the forced canary.
limitations:
- Repeated measurements and multiple pipe positions in the same field do not provide
  independent field replication. The reported comparisons describe these specific
  fields.
- Days reaching the sulfidic horizon measure groundwater position. No assumption of
  daily oxidation or acid production follows from these counts.
- The earlier Risofladan study used different soil material and addressed laboratory
  leaching.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T123157Z-coastal-acid-sulfate-current-followup
  relationship: The alias-scope review at the source base belongs to a separate finding
    family.
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T114525Z-thirteen-habitats-applied-followup
  relationship: The later principal successor resolved the unrelated alias family
    in F4.
```
