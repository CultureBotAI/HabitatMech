# Respiration and carbon pools in Icelandic grassland soil after laboratory and field warming

- Review: 20261218T213424Z-reykir-grassland-bulk-soil-warming-and-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:32:59.572201Z
- Finished UTC: 2026-12-18T21:34:24.000060Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Six-week warming changed respiration in samples taken from ambient-temperature plots. Across separate field plots, respiration varied with temperature when normalized to microbial biomass carbon, while the dry-soil comparison was nonsignificant.

## Scope And Provenance

Soil respiration measured as CO₂-C, respiration per microbial biomass C, and soil carbon pools in a subarctic grassland.

Selection: Field Methods. Walker and colleagues collected 0–10 cm bulk soil in August 2015 at the ForHot grassland near Hveragerði, Iceland. They sieved material from the Brown Andosol before the assays. Five independent transects each contained an ambient plot and plots warmed to different degrees by geothermal activity. The plots at each position had experienced the local conditions for at least 50 years. The soil was sampled once. Different positions in a transect represent distinct field soils.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 093e45e07b48f167a4aec1e8f93db422d7fcadbd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.af0455b502 | data/habitats/terrestrial/bulk_soil__c2e41395.yaml | generated | grassland bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |

## Scientific And Domain Assessments

### Assigned warming and soil respiration versus long-term field differences in carbon pools

evidence: supported. Targets: habitatmech:GOLD.af0455b502.

Supplementary Fig. S2b. Ambient-origin soil incubated for six weeks at 11, 14 and 17 °C yielded approximately 0.55, 0.83 and 0.63 µg CO₂-C per g dry soil per hour. Each mean represents five blocks, with SE. The warming test on ambient-origin soil gave P = 0.0200 and the figure marks 14 °C as different from 11 °C. The 17 °C mean was below the 14 °C mean. Source soils from the +3 and +6 °C field plots incubated at their own temperatures yielded approximately 0.52 and 0.44 in the same units. The corresponding long-term test reported in this panel was nonsignificant (P = 0.4441). Fig. 1b,f. At the separate field positions representing ambient, +1.5 °C and +6 °C, laboratory assays on collected soil gave mean CO₂-C release rates of approximately 1.06, 0.92 and 1.27 µg C per g dry soil per hour. The field-gradient test on that scale was nonsignificant (P = 0.3603). Dividing by estimated microbial biomass C gave approximately 0.90, 1.52 and 1.44 mg C per g microbial biomass C per hour at those positions; the field-gradient test then gave P = 0.0116. The latter two positions were marked different from ambient on the biomass-normalized scale. These means and SE summarize five transects.

## Findings

### F1: The grassland bulk-soil record lacks a paired comparison of imposed warming and a long-term field gradient

minor / open / confirmed; issue key: reykir-grassland-bulk-soil-warming-and-respiration.

Supplementary Fig. S2b. Ambient-origin soil incubated for six weeks at 11, 14 and 17 °C yielded approximately 0.55, 0.83 and 0.63 µg CO₂-C per g dry soil per hour. Each mean represents five blocks, with SE. The warming test on ambient-origin soil gave P = 0.0200 and the figure marks 14 °C as different from 11 °C. The 17 °C mean was below the 14 °C mean. Source soils from the +3 and +6 °C field plots incubated at their own temperatures yielded approximately 0.52 and 0.44 in the same units. The corresponding long-term test reported in this panel was nonsignificant (P = 0.4441). Fig. 1b,f. At the separate field positions representing ambient, +1.5 °C and +6 °C, laboratory assays on collected soil gave mean CO₂-C release rates of approximately 1.06, 0.92 and 1.27 µg C per g dry soil per hour. The field-gradient test on that scale was nonsignificant (P = 0.3603). Dividing by estimated microbial biomass C gave approximately 0.90, 1.52 and 1.44 mg C per g microbial biomass C per hour at those positions; the field-gradient test then gave P = 0.0116. The latter two positions were marked different from ambient on the biomass-normalized scale. These means and SE summarize five transects.

## Recommended Actions And Acceptance Checks

### ACT1

Add the imposed six-week temperature experiment and the field comparisons of assayed soil CO₂, total carbon and microbial biomass.

- Confirm the field material, plot history and five transects.
- Read the two origins of incubated material and their separate tests.
- Keep measured and normalized respiration on their own mass bases and verify the significance markings for carbon pools.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__c2e41395.yaml; Native identity and source attestation | supports | Field Methods. Walker and colleagues collected 0–10 cm bulk soil in August 2015 at the ForHot grassland near Hveragerði, Iceland. They sieved material from the Brown Andosol before the assays. Five independent transects each contained an ambient plot and plots warmed to different degrees by geothermal activity. The plots at each position had experienced the local conditions for at least 50 years. The soil was sampled once. Different positions in a transect represent distinct field soils. |
| E2 | https://doi.org/10.1038/s41558-018-0259-x; Methods, ForHot grassland material and five field transects | supports | Field Methods. Walker and colleagues collected 0–10 cm bulk soil in August 2015 at the ForHot grassland near Hveragerði, Iceland. They sieved material from the Brown Andosol before the assays. Five independent transects each contained an ambient plot and plots warmed to different degrees by geothermal activity. The plots at each position had experienced the local conditions for at least 50 years. The soil was sampled once. Different positions in a transect represent distinct field soils. |
| E3 | https://doi.org/10.1038/s41558-018-0259-x; Methods and supplementary Fig. S2, six-week comparison and separate gas assay | supports | Methods and supplementary Fig. S2. Ambient field soil from each of five blocks supplied the starting material for six-week incubations at 11, 14 and 17 °C. A further set of samples, from field plots already 3 or 6 °C warmer, was incubated at its own temperature (14 or 17 °C). Following the six weeks, soil respiration was calculated from the change in headspace CO₂ over a separate 24-hour assay at the corresponding temperature. This is a soil-mass-normalized assay rate. |
| E4 | https://doi.org/10.1038/s41558-018-0259-x; supplementary Fig. S2b, dry-soil CO₂ rate after six weeks | supports | Supplementary Fig. S2b. Ambient-origin soil incubated for six weeks at 11, 14 and 17 °C yielded approximately 0.55, 0.83 and 0.63 µg CO₂-C per g dry soil per hour. Each mean represents five blocks, with SE. The warming test on ambient-origin soil gave P = 0.0200 and the figure marks 14 °C as different from 11 °C. The 17 °C mean was below the 14 °C mean. Source soils from the +3 and +6 °C field plots incubated at their own temperatures yielded approximately 0.52 and 0.44 in the same units. The corresponding long-term test reported in this panel was nonsignificant (P = 0.4441). |
| E5 | https://doi.org/10.1038/s41558-018-0259-x; Fig. 1b,f, field comparisons on dry-soil and biomass denominators | supports | Fig. 1b,f. At the separate field positions representing ambient, +1.5 °C and +6 °C, laboratory assays on collected soil gave mean CO₂-C release rates of approximately 1.06, 0.92 and 1.27 µg C per g dry soil per hour. The field-gradient test on that scale was nonsignificant (P = 0.3603). Dividing by estimated microbial biomass C gave approximately 0.90, 1.52 and 1.44 mg C per g microbial biomass C per hour at those positions; the field-gradient test then gave P = 0.0116. The latter two positions were marked different from ambient on the biomass-normalized scale. These means and SE summarize five transects. |
| E6 | https://doi.org/10.1038/s41558-018-0259-x; supplementary Fig. S1a,b, carbon and fumigation–extraction biomass by field position | supports | Supplementary Fig. S1a,b. Soil carbon concentrations at ambient, +1.5 °C and +6 °C field plots were approximately 61, 37 and 38 mg C per g dry soil, with an overall P = 0.0001. Microbial biomass estimated by fumigation and extraction was approximately 1.23, 0.63 and 0.85 mg C per g dry soil in those same plots (overall P = 0.0038). Both warmed positions were marked different from ambient for total soil carbon. Only +1.5 °C was marked for the biomass contrast. Concentrations were measured in samples from five field transects and the bars show SE. |

## Limits And Additional Notes

- Field Methods. Walker and colleagues collected 0–10 cm bulk soil in August 2015 at the ForHot grassland near Hveragerði, Iceland. They sieved material from the Brown Andosol before the assays. Five independent transects each contained an ambient plot and plots warmed to different degrees by geothermal activity. The plots at each position had experienced the local conditions for at least 50 years. The soil was sampled once. Different positions in a transect represent distinct field soils.
- Methods and supplementary Fig. S2. Ambient field soil from each of five blocks supplied the starting material for six-week incubations at 11, 14 and 17 °C. A further set of samples, from field plots already 3 or 6 °C warmer, was incubated at its own temperature (14 or 17 °C). Following the six weeks, soil respiration was calculated from the change in headspace CO₂ over a separate 24-hour assay at the corresponding temperature. This is a soil-mass-normalized assay rate.
- The laboratory gas assay used field soils at their corresponding temperatures. The numerical simulation of the transition to a new equilibrium supplied no additional empirical observations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T213424Z-reykir-grassland-bulk-soil-warming-and-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Respiration and carbon pools in Icelandic grassland soil after laboratory and
  field warming
started_at: '2026-12-18T21:32:59.572201Z'
finished_at: '2026-12-18T21:34:24.000060Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the investigators’ manuscript and its supplementary figures.
    Compared the six-week experimental soils with the geographically matched but distinct
    long-term field soils and checked the two respiration denominators, statistical
    tests and five-block sampling units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Six-week warming changed respiration in samples taken from ambient-temperature
  plots. Across separate field plots, respiration varied with temperature when normalized
  to microbial biomass carbon, while the dry-soil comparison was nonsignificant.
source:
  git_revision: 093e45e07b48f167a4aec1e8f93db422d7fcadbd
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
    sha256: a83f0812d96330af0197959aea77409ecf2a1d4c3656ea2897ffdfc7c81b1895
    role: target
  - path: reviews/structured/20261218T154357Z-highfield-grassland-bulk-soil-water-and-aggregate-fracture/review.yaml
    sha256: f03945813bbcc887617d5c3c6c5cfb0ec794ba3a9e6c18be2be31d5c7ace63b5
    role: context
targets:
- target_id: habitatmech:GOLD.af0455b502
  label: grassland bulk soil
  path: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
scope:
  description: Soil respiration measured as CO₂-C, respiration per microbial biomass
    C, and soil carbon pools in a subarctic grassland.
  selection: Field Methods. Walker and colleagues collected 0–10 cm bulk soil in August
    2015 at the ForHot grassland near Hveragerði, Iceland. They sieved material from
    the Brown Andosol before the assays. Five independent transects each contained
    an ambient plot and plots warmed to different degrees by geothermal activity.
    The plots at each position had experienced the local conditions for at least 50
    years. The soil was sampled once. Different positions in a transect represent
    distinct field soils.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.af0455b502
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  locator: Native identity and source attestation
  summary: Field Methods. Walker and colleagues collected 0–10 cm bulk soil in August
    2015 at the ForHot grassland near Hveragerði, Iceland. They sieved material from
    the Brown Andosol before the assays. Five independent transects each contained
    an ambient plot and plots warmed to different degrees by geothermal activity.
    The plots at each position had experienced the local conditions for at least 50
    years. The soil was sampled once. Different positions in a transect represent
    distinct field soils.
  snapshot_sha256: a83f0812d96330af0197959aea77409ecf2a1d4c3656ea2897ffdfc7c81b1895
  accessed_at: '2026-12-18T21:34:24.000060Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41558-018-0259-x
  locator: Methods, ForHot grassland material and five field transects
  summary: Field Methods. Walker and colleagues collected 0–10 cm bulk soil in August
    2015 at the ForHot grassland near Hveragerði, Iceland. They sieved material from
    the Brown Andosol before the assays. Five independent transects each contained
    an ambient plot and plots warmed to different degrees by geothermal activity.
    The plots at each position had experienced the local conditions for at least 50
    years. The soil was sampled once. Different positions in a transect represent
    distinct field soils.
  snapshot_sha256: 77cc76ca10b13f2dfe7b0b61d8e3a3d143d54d6afb2b47956bb923d72226b170
  accessed_at: '2026-12-18T21:34:24.000060Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41558-018-0259-x
  locator: Methods and supplementary Fig. S2, six-week comparison and separate gas
    assay
  summary: Methods and supplementary Fig. S2. Ambient field soil from each of five
    blocks supplied the starting material for six-week incubations at 11, 14 and 17
    °C. A further set of samples, from field plots already 3 or 6 °C warmer, was incubated
    at its own temperature (14 or 17 °C). Following the six weeks, soil respiration
    was calculated from the change in headspace CO₂ over a separate 24-hour assay
    at the corresponding temperature. This is a soil-mass-normalized assay rate.
  snapshot_sha256: 77cc76ca10b13f2dfe7b0b61d8e3a3d143d54d6afb2b47956bb923d72226b170
  accessed_at: '2026-12-18T21:34:24.000060Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41558-018-0259-x
  locator: supplementary Fig. S2b, dry-soil CO₂ rate after six weeks
  summary: Supplementary Fig. S2b. Ambient-origin soil incubated for six weeks at
    11, 14 and 17 °C yielded approximately 0.55, 0.83 and 0.63 µg CO₂-C per g dry
    soil per hour. Each mean represents five blocks, with SE. The warming test on
    ambient-origin soil gave P = 0.0200 and the figure marks 14 °C as different from
    11 °C. The 17 °C mean was below the 14 °C mean. Source soils from the +3 and +6
    °C field plots incubated at their own temperatures yielded approximately 0.52
    and 0.44 in the same units. The corresponding long-term test reported in this
    panel was nonsignificant (P = 0.4441).
  snapshot_sha256: 0027a6868ff324c19357c44ab6b4c7b0a26c8bad77449d5d724f659adbcb351b
  accessed_at: '2026-12-18T21:34:24.000060Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41558-018-0259-x
  locator: Fig. 1b,f, field comparisons on dry-soil and biomass denominators
  summary: Fig. 1b,f. At the separate field positions representing ambient, +1.5 °C
    and +6 °C, laboratory assays on collected soil gave mean CO₂-C release rates of
    approximately 1.06, 0.92 and 1.27 µg C per g dry soil per hour. The field-gradient
    test on that scale was nonsignificant (P = 0.3603). Dividing by estimated microbial
    biomass C gave approximately 0.90, 1.52 and 1.44 mg C per g microbial biomass
    C per hour at those positions; the field-gradient test then gave P = 0.0116. The
    latter two positions were marked different from ambient on the biomass-normalized
    scale. These means and SE summarize five transects.
  snapshot_sha256: 77cc76ca10b13f2dfe7b0b61d8e3a3d143d54d6afb2b47956bb923d72226b170
  accessed_at: '2026-12-18T21:34:24.000060Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/s41558-018-0259-x
  locator: supplementary Fig. S1a,b, carbon and fumigation–extraction biomass by field
    position
  summary: Supplementary Fig. S1a,b. Soil carbon concentrations at ambient, +1.5 °C
    and +6 °C field plots were approximately 61, 37 and 38 mg C per g dry soil, with
    an overall P = 0.0001. Microbial biomass estimated by fumigation and extraction
    was approximately 1.23, 0.63 and 0.85 mg C per g dry soil in those same plots
    (overall P = 0.0038). Both warmed positions were marked different from ambient
    for total soil carbon. Only +1.5 °C was marked for the biomass contrast. Concentrations
    were measured in samples from five field transects and the bars show SE.
  snapshot_sha256: 0027a6868ff324c19357c44ab6b4c7b0a26c8bad77449d5d724f659adbcb351b
  accessed_at: '2026-12-18T21:34:24.000060Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/reykir-grassland-bulk-soil-warming-and-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/reykir-grassland-bulk-soil-warming-and-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/reykir-grassland-bulk-soil-warming-and-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Assigned warming and soil respiration versus long-term field differences
    in carbon pools
  outcome: supported
  summary: Supplementary Fig. S2b. Ambient-origin soil incubated for six weeks at
    11, 14 and 17 °C yielded approximately 0.55, 0.83 and 0.63 µg CO₂-C per g dry
    soil per hour. Each mean represents five blocks, with SE. The warming test on
    ambient-origin soil gave P = 0.0200 and the figure marks 14 °C as different from
    11 °C. The 17 °C mean was below the 14 °C mean. Source soils from the +3 and +6
    °C field plots incubated at their own temperatures yielded approximately 0.52
    and 0.44 in the same units. The corresponding long-term test reported in this
    panel was nonsignificant (P = 0.4441). Fig. 1b,f. At the separate field positions
    representing ambient, +1.5 °C and +6 °C, laboratory assays on collected soil gave
    mean CO₂-C release rates of approximately 1.06, 0.92 and 1.27 µg C per g dry soil
    per hour. The field-gradient test on that scale was nonsignificant (P = 0.3603).
    Dividing by estimated microbial biomass C gave approximately 0.90, 1.52 and 1.44
    mg C per g microbial biomass C per hour at those positions; the field-gradient
    test then gave P = 0.0116. The latter two positions were marked different from
    ambient on the biomass-normalized scale. These means and SE summarize five transects.
  target_ids:
  - habitatmech:GOLD.af0455b502
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: reykir-grassland-bulk-soil-warming-and-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The grassland bulk-soil record lacks a paired comparison of imposed warming
    and a long-term field gradient
  description: Supplementary Fig. S2b. Ambient-origin soil incubated for six weeks
    at 11, 14 and 17 °C yielded approximately 0.55, 0.83 and 0.63 µg CO₂-C per g dry
    soil per hour. Each mean represents five blocks, with SE. The warming test on
    ambient-origin soil gave P = 0.0200 and the figure marks 14 °C as different from
    11 °C. The 17 °C mean was below the 14 °C mean. Source soils from the +3 and +6
    °C field plots incubated at their own temperatures yielded approximately 0.52
    and 0.44 in the same units. The corresponding long-term test reported in this
    panel was nonsignificant (P = 0.4441). Fig. 1b,f. At the separate field positions
    representing ambient, +1.5 °C and +6 °C, laboratory assays on collected soil gave
    mean CO₂-C release rates of approximately 1.06, 0.92 and 1.27 µg C per g dry soil
    per hour. The field-gradient test on that scale was nonsignificant (P = 0.3603).
    Dividing by estimated microbial biomass C gave approximately 0.90, 1.52 and 1.44
    mg C per g microbial biomass C per hour at those positions; the field-gradient
    test then gave P = 0.0116. The latter two positions were marked different from
    ambient on the biomass-normalized scale. These means and SE summarize five transects.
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
  - habitatmech:GOLD.af0455b502
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the imposed six-week temperature experiment and the field comparisons
    of assayed soil CO₂, total carbon and microbial biomass.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the field material, plot history and five transects.
  - Read the two origins of incubated material and their separate tests.
  - Keep measured and normalized respiration on their own mass bases and verify the
    significance markings for carbon pools.
  target_ids:
  - habitatmech:GOLD.af0455b502
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
limitations:
- Field Methods. Walker and colleagues collected 0–10 cm bulk soil in August 2015
  at the ForHot grassland near Hveragerði, Iceland. They sieved material from the
  Brown Andosol before the assays. Five independent transects each contained an ambient
  plot and plots warmed to different degrees by geothermal activity. The plots at
  each position had experienced the local conditions for at least 50 years. The soil
  was sampled once. Different positions in a transect represent distinct field soils.
- Methods and supplementary Fig. S2. Ambient field soil from each of five blocks supplied
  the starting material for six-week incubations at 11, 14 and 17 °C. A further set
  of samples, from field plots already 3 or 6 °C warmer, was incubated at its own
  temperature (14 or 17 °C). Following the six weeks, soil respiration was calculated
  from the change in headspace CO₂ over a separate 24-hour assay at the corresponding
  temperature. This is a soil-mass-normalized assay rate.
- The laboratory gas assay used field soils at their corresponding temperatures. The
  numerical simulation of the transition to a new equilibrium supplied no additional
  empirical observations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T154357Z-highfield-grassland-bulk-soil-water-and-aggregate-fracture
  relationship: The existing Highfield study measured aggregate fracture in a separate
    grassland bulk soil.
```
