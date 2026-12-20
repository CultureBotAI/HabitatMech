# Glucose-derived carbon in microbial biomass of Ailaoshan subtropical forest soil

- Review: 20261220T033610Z-ailaoshan-subtropical-forest-soil-glucose-carbon-in-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T03:35:27.483519Z
- Finished UTC: 2026-12-20T03:36:10.147526Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 170 days, the carbon isotope compositions of fumigated and unfumigated extracts showed glucose-derived carbon remaining in the microbial biomass of Ailaoshan subtropical forest soil. The open circles in Figure 4 span approximately 0.76–1.37 mg glucose-derived C per g soil organic C on the plotted axis. The Results print the same numerical range as a percentage. The figure identifies the soil of origin but gives no symbol for individual glucose delivery schedules. Each regimen had four bottle replicates from one forest site.

## Scope And Provenance

The terminal glucose-derived microbial biomass pool in the Ailaoshan subtropical soil arm of Qiao et al.

Selection: Ailaoshan supplied top-10-cm mineral soil from one subtropical forest. The earlier nature-reserve and subtropical forest records represent the same soil arm of Qiao et al.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7dc4f2972e9ce75a47cc9113d47b9ecb626945f6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5276c32abd | data/habitats/terrestrial/subtropical_forest_soil.yaml | generated | subtropical forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |

## Scientific And Domain Assessments

### How much glucose-derived carbon remained in the microbial biomass at day 170?

evidence: supported. Targets: habitatmech:GOLD.5276c32abd.

After 170 days, the carbon isotope compositions of fumigated and unfumigated extracts showed glucose-derived carbon remaining in the microbial biomass of Ailaoshan subtropical forest soil. The open circles in Figure 4 span approximately 0.76–1.37 mg glucose-derived C per g soil organic C on the plotted axis. The Results print the same numerical range as a percentage. The figure identifies the soil of origin but gives no symbol for individual glucose delivery schedules. Each regimen had four bottle replicates from one forest site.

## Findings

### F1: The forest-soil graph omits glucose-derived carbon in the terminal microbial biomass.

minor / open / confirmed; issue key: ailaoshan-subtropical-forest-soil-glucose-carbon-in-microbial-biomass.

The graph captures total microbial biomass, dissolved carbon, respiration and the calculated balance. Figure 4 additionally resolves glucose-derived carbon in microbial biomass.

## Recommended Actions And Acceptance Checks

### ACT1

Add the isotope-resolved microbial biomass pool and its relationship to the glucose treatments.

- Preserve the original seven edges, eight nodes and three neighboring graphs.
- Confirm the day-170 Ailaoshan symbols and both published unit labels.
- Distinguish four replicate bottles from field sampling and keep the pooled correlation separate from schedule comparisons.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/subtropical_forest_soil.yaml; Native source and seven-edge Ailaoshan glucose schedule graph | supports | Ailaoshan supplied top-10-cm mineral soil from one subtropical forest. The earlier nature-reserve and subtropical forest records represent the same soil arm of Qiao et al. |
| E2 | https://doi.org/10.1111/gcb.12458; Methods, Soils and Experimental design, pp. 3–4; Microbial biomass and dissolved organic carbon and Calculations, pp. 4–5; Results and Fig. 4 open circles, p. 8 of the advance original. | supports | After 170 days, the carbon isotope compositions of fumigated and unfumigated extracts showed glucose-derived carbon remaining in the microbial biomass of Ailaoshan subtropical forest soil. The open circles in Figure 4 span approximately 0.76–1.37 mg glucose-derived C per g soil organic C on the plotted axis. The Results print the same numerical range as a percentage. The figure identifies the soil of origin but gives no symbol for individual glucose delivery schedules. Each regimen had four bottle replicates from one forest site. |

## Limits And Additional Notes

- Four bottles per treatment came from one forest site. The glucose treatments delivered equal carbon totals but differed in pulse size, timing and elapsed time since the last addition.
- Figure 4 labels the two soils. It gives neither a treatment assignment for each point nor a subtropical within-schedule comparison. Its fitted regression pools both forests.
- The Results attach percentage signs to the same numerical range as the plotted mg C per g soil organic C. The source supplies no basis for converting between them.
- The terminal glucose-derived biomass pool does not quantify cumulative biomass production, microbial turnover, or field sequestration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T033610Z-ailaoshan-subtropical-forest-soil-glucose-carbon-in-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Glucose-derived carbon in microbial biomass of Ailaoshan subtropical forest
  soil
started_at: '2026-12-20T03:35:27.483519Z'
finished_at: '2026-12-20T03:36:10.147526Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original methods, Figure 4 and its Results, checked
    the same soil arm against the earlier reserve-soil evidence, and compared two
    independent source readings.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 170 days, the carbon isotope compositions of fumigated and unfumigated
  extracts showed glucose-derived carbon remaining in the microbial biomass of Ailaoshan
  subtropical forest soil. The open circles in Figure 4 span approximately 0.76–1.37
  mg glucose-derived C per g soil organic C on the plotted axis. The Results print
  the same numerical range as a percentage. The figure identifies the soil of origin
  but gives no symbol for individual glucose delivery schedules. Each regimen had
  four bottle replicates from one forest site.
source:
  git_revision: 7dc4f2972e9ce75a47cc9113d47b9ecb626945f6
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/subtropical_forest_soil.yaml
    sha256: 8cc33f8ddaf13d214a92df395842441237362ae218c4566ebaa2b02c7ef848e8
    role: target
  - path: reviews/structured/20261219T010041Z-el-verde-canopy-treatment-and-forest-soil-moisture/review.yaml
    sha256: 04910a4bd178cd781b8700e42e1a18bad0c13e3cb930a24d39d76f0050737cb6
    role: context
targets:
- target_id: habitatmech:GOLD.5276c32abd
  label: subtropical forest soil
  path: data/habitats/terrestrial/subtropical_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: The terminal glucose-derived microbial biomass pool in the Ailaoshan
    subtropical soil arm of Qiao et al.
  selection: Ailaoshan supplied top-10-cm mineral soil from one subtropical forest.
    The earlier nature-reserve and subtropical forest records represent the same soil
    arm of Qiao et al.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5276c32abd
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/subtropical_forest_soil.yaml
  locator: Native source and seven-edge Ailaoshan glucose schedule graph
  summary: Ailaoshan supplied top-10-cm mineral soil from one subtropical forest.
    The earlier nature-reserve and subtropical forest records represent the same soil
    arm of Qiao et al.
  snapshot_sha256: 8cc33f8ddaf13d214a92df395842441237362ae218c4566ebaa2b02c7ef848e8
  accessed_at: '2026-12-20T03:36:10.147526Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12458
  locator: Methods, Soils and Experimental design, pp. 3–4; Microbial biomass and
    dissolved organic carbon and Calculations, pp. 4–5; Results and Fig. 4 open circles,
    p. 8 of the advance original.
  summary: After 170 days, the carbon isotope compositions of fumigated and unfumigated
    extracts showed glucose-derived carbon remaining in the microbial biomass of Ailaoshan
    subtropical forest soil. The open circles in Figure 4 span approximately 0.76–1.37
    mg glucose-derived C per g soil organic C on the plotted axis. The Results print
    the same numerical range as a percentage. The figure identifies the soil of origin
    but gives no symbol for individual glucose delivery schedules. Each regimen had
    four bottle replicates from one forest site.
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
  accessed_at: '2026-12-20T03:36:10.147526Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/subtropical_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/ailaoshan-subtropical-forest-soil-glucose-carbon-in-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/ailaoshan-subtropical-forest-soil-glucose-carbon-in-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/ailaoshan-subtropical-forest-soil-glucose-carbon-in-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How much glucose-derived carbon remained in the microbial biomass at day
    170?
  outcome: supported
  summary: After 170 days, the carbon isotope compositions of fumigated and unfumigated
    extracts showed glucose-derived carbon remaining in the microbial biomass of Ailaoshan
    subtropical forest soil. The open circles in Figure 4 span approximately 0.76–1.37
    mg glucose-derived C per g soil organic C on the plotted axis. The Results print
    the same numerical range as a percentage. The figure identifies the soil of origin
    but gives no symbol for individual glucose delivery schedules. Each regimen had
    four bottle replicates from one forest site.
  target_ids:
  - habitatmech:GOLD.5276c32abd
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: ailaoshan-subtropical-forest-soil-glucose-carbon-in-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The forest-soil graph omits glucose-derived carbon in the terminal microbial
    biomass.
  description: The graph captures total microbial biomass, dissolved carbon, respiration
    and the calculated balance. Figure 4 additionally resolves glucose-derived carbon
    in microbial biomass.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.5276c32abd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the isotope-resolved microbial biomass pool and its relationship
    to the glucose treatments.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the original seven edges, eight nodes and three neighboring graphs.
  - Confirm the day-170 Ailaoshan symbols and both published unit labels.
  - Distinguish four replicate bottles from field sampling and keep the pooled correlation
    separate from schedule comparisons.
  target_ids:
  - habitatmech:GOLD.5276c32abd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
limitations:
- Four bottles per treatment came from one forest site. The glucose treatments delivered
  equal carbon totals but differed in pulse size, timing and elapsed time since the
  last addition.
- Figure 4 labels the two soils. It gives neither a treatment assignment for each
  point nor a subtropical within-schedule comparison. Its fitted regression pools
  both forests.
- The Results attach percentage signs to the same numerical range as the plotted mg
  C per g soil organic C. The source supplies no basis for converting between them.
- The terminal glucose-derived biomass pool does not quantify cumulative biomass production,
  microbial turnover, or field sequestration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T010041Z-el-verde-canopy-treatment-and-forest-soil-moisture
  relationship: follows_up
```
