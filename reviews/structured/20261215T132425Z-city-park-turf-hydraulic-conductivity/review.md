# Field hydraulic conductivity after treatment of Maple Lakes Park turf soil

- Review: 20261215T132425Z-city-park-turf-hydraulic-conductivity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T13:16:46.113195Z
- Finished UTC: 2026-12-15T13:24:25.790901Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Managed plots at one neighborhood park had higher field estimates of saturated hydraulic conductivity than the contemporaneous untreated plot at two sampling times.

## Scope And Provenance

A field comparison in the city park soil record.

Selection: This urban park turf was directly treated and measured in the field.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.046cccd783 | data/habitats/terrestrial/city_park.yaml | generated | city park soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Existing record | passed | True | habitatmech:GOLD.046cccd783 | The existing record passed schema validation. |
| Overlay | passed | True | habitatmech:GOLD.046cccd783 | The proposed overlay retained the existing graph and passed native validation. |
| Projected record | passed | True | habitatmech:GOLD.046cccd783 | Strict validation reported zero errors. |
| Corpus projection | passed | True | habitatmech:GOLD.046cccd783 | The native projection changed one of 3,218 concepts and preserved every assigned path. |

## Scientific And Domain Assessments

### Experimental unit, season and treatment

evidence: supported. Targets: habitatmech:GOLD.046cccd783.

Table 5 compares concurrent geometric means for each season. Each treatment occupied one plot, with spatial subsamples. Tillage, soil preparation and grass reestablishment are part of the field treatments.

## Findings

### F1: The park turf field comparison is absent

minor / open / confirmed; issue key: city-park-soil-maple-lakes-field-conductivity.

The controlled Maple Lakes Park plots supply field evidence for soil hydraulic conductivity following two management treatments.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field responses and preserve the earlier incubation graph and history.

- Verify the study site, treatment packages, concurrent denominator and four season-specific ratios.
- Verify both graphs, the appended event and all unrelated fields in the forced canary.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/city_park.yaml; Definition, GOLD attestation, existing Liu graph | supports | This owner represents managed urban park soil and has nine GOLD organism assertions. Its existing graph describes a laboratory amendment of pooled park soil. |
| E2 | https://doi.org/10.1016/j.jenvman.2012.10.057; Sections 2.1.3–2.2 and 2.5, Figure 5 | supports | Olson and colleagues studied a recreation field beside a playground and ponds in a residential development. They established one untreated turf plot, one tilled plot and one plot with tillage and compost. They measured multiple locations per plot. |
| E3 | https://doi.org/10.1016/j.jenvman.2012.10.057; Section 3.1.3 and Table 5, Maple Lakes Park rows | supports | Relative to the concurrent control plot, the tilled plot had conductivity ratios of 2.3 and 2.1. The compost treatment had ratios of 5.7 and 5.5. The two observations were in summer 2009 and spring 2010. |
| E4 | https://stormwater.safl.umn.edu/updates-april-2011; Original April 2011 St. Anthony Falls Laboratory report, Methods and Table 1 | supports | The authors describe how they spaded and reseeded the two treated plots. Table 1 independently identifies the control plot as the denominator and gives all four Maple Lakes ratios. |
| E5 | reviews/structured/20261211T175450Z-city-park-soil-pbcl2-n2o-response/review.yaml; Saved city park soil review and experimental scope | supports | The prior review addressed a controlled incubation and its time-dependent gas responses. Its intervention and endpoints differ from the Minnesota field experiment. |

## Limits And Additional Notes

- Plot positions were selected after baseline mapping. Spatial subsamples do not establish independent plot replication.
- The plot comparisons estimate conductivity. The study modeled runoff separately. Pore-network formation and an isolated compost effect were not measured by these comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
kind: record
review_id: 20261215T132425Z-city-park-turf-hydraulic-conductivity
repository: CultureBotAI/HabitatMech
title: Field hydraulic conductivity after treatment of Maple Lakes Park turf soil
started_at: '2026-12-15T13:16:46.113195Z'
finished_at: '2026-12-15T13:24:25.790901Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the journal experiment and the numerical
    comparisons against the authors’ field report.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Managed plots at one neighborhood park had higher field estimates of saturated
  hydraulic conductivity than the contemporaneous untreated plot at two sampling times.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/city_park.yaml
    sha256: 0515505f853f7c92e2b73b009440556e287e293dfe8c2b1eedfabf1ce7a42d90
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T175450Z-city-park-soil-pbcl2-n2o-response/review.yaml
    sha256: 1afdb9c6a9d6505f2f4ba7dd87171cf3604987c1ad8cb2358a9cd24927058945
    role: context
targets:
- target_id: habitatmech:GOLD.046cccd783
  kind: generated
  label: city park soil
  path: data/habitats/terrestrial/city_park.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative causal graph overlay
scope:
  description: A field comparison in the city park soil record.
  selection: This urban park turf was directly treated and measured in the field.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.046cccd783
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/city_park.yaml
  locator: Definition, GOLD attestation, existing Liu graph
  summary: This owner represents managed urban park soil and has nine GOLD organism
    assertions. Its existing graph describes a laboratory amendment of pooled park
    soil.
  accessed_at: '2026-12-15T13:24:25.790901Z'
  support: supports
  snapshot_sha256: 0515505f853f7c92e2b73b009440556e287e293dfe8c2b1eedfabf1ce7a42d90
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.jenvman.2012.10.057
  locator: Sections 2.1.3–2.2 and 2.5, Figure 5
  summary: Olson and colleagues studied a recreation field beside a playground and
    ponds in a residential development. They established one untreated turf plot,
    one tilled plot and one plot with tillage and compost. They measured multiple
    locations per plot.
  accessed_at: '2026-12-15T13:24:25.790901Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.jenvman.2012.10.057
  locator: Section 3.1.3 and Table 5, Maple Lakes Park rows
  summary: Relative to the concurrent control plot, the tilled plot had conductivity
    ratios of 2.3 and 2.1. The compost treatment had ratios of 5.7 and 5.5. The two
    observations were in summer 2009 and spring 2010.
  accessed_at: '2026-12-15T13:24:25.790901Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://stormwater.safl.umn.edu/updates-april-2011
  locator: Original April 2011 St. Anthony Falls Laboratory report, Methods and Table
    1
  summary: The authors describe how they spaded and reseeded the two treated plots.
    Table 1 independently identifies the control plot as the denominator and gives
    all four Maple Lakes ratios.
  accessed_at: '2026-12-15T13:24:25.790901Z'
  support: supports
  snapshot_sha256: d3ec0ca28c6dbd732fbfc21ee5f9f7b94c785035eeb96aefc6ef8fcedbe7802c
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261211T175450Z-city-park-soil-pbcl2-n2o-response/review.yaml
  locator: Saved city park soil review and experimental scope
  summary: The prior review addressed a controlled incubation and its time-dependent
    gas responses. Its intervention and endpoints differ from the Minnesota field
    experiment.
  accessed_at: '2026-12-15T13:24:25.790901Z'
  support: supports
  snapshot_sha256: 1afdb9c6a9d6505f2f4ba7dd87171cf3604987c1ad8cb2358a9cd24927058945
checks:
- check_id: C1
  name: Existing record
  command: just validate data/habitats/terrestrial/city_park.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The existing record passed schema validation.
- check_id: C2
  name: Overlay
  command: just validate-causal .temp/city-park-infiltration/candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The proposed overlay retained the existing graph and passed native validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/city-park-infiltration/projected.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: Strict validation reported zero errors.
- check_id: C4
  name: Corpus projection
  command: python .temp/city-park-infiltration/project.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native projection changed one of 3,218 concepts and preserved every
    assigned path.
assessments:
- assessment_id: A1
  area: evidence
  topic: Experimental unit, season and treatment
  outcome: supported
  summary: Table 5 compares concurrent geometric means for each season. Each treatment
    occupied one plot, with spatial subsamples. Tillage, soil preparation and grass
    reestablishment are part of the field treatments.
  target_ids:
  - habitatmech:GOLD.046cccd783
  evidence_ids:
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: city-park-soil-maple-lakes-field-conductivity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The park turf field comparison is absent
  description: The controlled Maple Lakes Park plots supply field evidence for soil
    hydraulic conductivity following two management treatments.
  target_ids:
  - habitatmech:GOLD.046cccd783
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative causal graph overlay
actions:
- action_id: ACT1
  description: Add the measured field responses and preserve the earlier incubation
    graph and history.
  target_ids:
  - habitatmech:GOLD.046cccd783
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Verify the study site, treatment packages, concurrent denominator and four season-specific
    ratios.
  - Verify both graphs, the appended event and all unrelated fields in the forced
    canary.
limitations:
- Plot positions were selected after baseline mapping. Spatial subsamples do not establish
  independent plot replication.
- The plot comparisons estimate conductivity. The study modeled runoff separately.
  Pore-network formation and an isolated compost effect were not measured by these
  comparisons.
```
