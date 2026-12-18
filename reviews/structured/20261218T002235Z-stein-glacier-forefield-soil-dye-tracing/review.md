# Field irrigation traces contrasting flow paths in the Stein Glacier forefield soils

- Review: 20261218T002235Z-stein-glacier-forefield-soil-dye-tracing
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T00:20:32.502722Z
- Finished UTC: 2026-12-18T00:22:35.006086Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Stain covered about 70% of a 25-cm-deep profile row in the youngest moraine and essentially none in the oldest under matched 20-mm irrigation and low vegetation complexity. The oldest soil most frequently had stain patterns classified as low-interaction macropore flow.

## Scope And Provenance

Hartmann and colleagues applied dye-labelled water to soils on four moraines in the forefield of the Stein Glacier, Switzerland, in July and August 2018. They excavated intact soil in place the following day and photographed up to five vertical faces in each subplot.

Selection: The frozen GOLD ecosystem 6300 names soil in a proglacial forefield. The independently studied Stein soils match that material. Source occurrence counts and a direct link from the GOLD record to these plots are unspecified. The existing nutrient, clipping and soil carbon studies stay independent.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 88eac2eeca6d78e7ddfa4885d073edae346cb36e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c5545d6102 | data/habitats/terrestrial/forefield_soil.yaml | generated | proglacial forefield soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c5545d6102 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c5545d6102 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c5545d6102 | The native validation passed. |

## Scientific And Domain Assessments

### Physical infiltration and classified flow patterns in field-treated forefield soil

evidence: supported. Targets: habitatmech:GOLD.c5545d6102.

Figure 7, low vegetation complexity and 20 mm applied water: at 25 cm depth, approximately 70% of the horizontal profile width was dye-stained in the 30-year soil and essentially none in the 10,000-year soil. These plotted fractions average stained pixels across the excavated faces. Each profile here describes one subplot per moraine. Figure 7, 10,000-year moraine, medium vegetation complexity: marked depths reached by dye were approximately 46, 23 and 55 cm following 20, 40 and 60 mm of applied water, respectively. The three values describe neighbouring subplots in a single field plot. Across the study the authors reported no significant difference in staining patterns or derived flow types by irrigation amount or vegetation complexity (§4.2). Figures 9–10: the relative frequency of depth observations assigned to low-interaction macropore flow was approximately 0.04 at 30 years and 0.83 at 10,000 years. The high-interaction macropore or finger-flow class occurred at approximately 0.25 and 0.04, respectively. The categories derive from stain geometry. Frequencies count classified observations and have no water-volume denominator.

## Findings

### F1: The proglacial forefield soil record lacks a measured field response to applied water

minor / open / confirmed; issue key: stein-glacier-forefield-soil-dye-tracing.

Stain covered about 70% of a 25-cm-deep profile row in the youngest moraine and essentially none in the oldest under matched 20-mm irrigation and low vegetation complexity. The oldest soil most frequently had stain patterns classified as low-interaction macropore flow.

## Recommended Actions And Acceptance Checks

### ACT1

Append the field irrigation and profile observations on all four moraines while retaining the existing three studies.

- Preserve the three existing graphs and source scope.
- Keep the imposed irrigation separate from the spatial age comparison.
- Identify the experimental subplot, nested profile readings, visible dye fraction and classification denominator.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forefield_soil.yaml; GOLD 6300 and the three existing forefield studies | supports | The frozen GOLD ecosystem 6300 names soil in a proglacial forefield. The independently studied Stein soils match that material. Source occurrence counts and a direct link from the GOLD record to these plots are unspecified. The existing nutrient, clipping and soil carbon studies stay independent. |
| E2 | DOI:10.5194/hess-24-3271-2020; Hartmann et al. 2020, §§2.1–2.4 and 4.2, Figs. 7, 9 and 10, pp. 3273–3276 and 3279–3283. | supports | Hartmann and colleagues applied dye-labelled water to soils on four moraines in the forefield of the Stein Glacier, Switzerland, in July and August 2018. They excavated intact soil in place the following day and photographed up to five vertical faces in each subplot. Figure 7, low vegetation complexity and 20 mm applied water: at 25 cm depth, approximately 70% of the horizontal profile width was dye-stained in the 30-year soil and essentially none in the 10,000-year soil. These plotted fractions average stained pixels across the excavated faces. Each profile here describes one subplot per moraine. Figure 7, 10,000-year moraine, medium vegetation complexity: marked depths reached by dye were approximately 46, 23 and 55 cm following 20, 40 and 60 mm of applied water, respectively. The three values describe neighbouring subplots in a single field plot. Across the study the authors reported no significant difference in staining patterns or derived flow types by irrigation amount or vegetation complexity (§4.2). Figures 9–10: the relative frequency of depth observations assigned to low-interaction macropore flow was approximately 0.04 at 30 years and 0.83 at 10,000 years. The high-interaction macropore or finger-flow class occurred at approximately 0.25 and 0.04, respectively. The categories derive from stain geometry. Frequencies count classified observations and have no water-volume denominator. |
| E3 | reviews/structured/20261217T060201Z-morteratsch-forefield-soil-organic-matter/review.yaml; Morteratsch forefield soil carbon measurements | supports | The frozen GOLD ecosystem 6300 names soil in a proglacial forefield. The independently studied Stein soils match that material. Source occurrence counts and a direct link from the GOLD record to these plots are unspecified. The existing nutrient, clipping and soil carbon studies stay independent. |
| E4 | data/habitats/terrestrial/forefield_soil.yaml; GOLD material and independent field match | supports | The frozen GOLD ecosystem 6300 names soil in a proglacial forefield. The independently studied Stein soils match that material. Source occurrence counts and a direct link from the GOLD record to these plots are unspecified. The existing nutrient, clipping and soil carbon studies stay independent. |

## Limits And Additional Notes

- The four moraines had estimated exposure ages of 30, 160, 3,000 and 10,000 years. At each moraine three field plots were chosen for low, medium and high vegetation complexity. Each plot comprised three adjoining 0.5 × 1 m subplots. The figures compare locations along one glacier forefield.
- The three subplots of each plot received 20, 40 or 60 mm of dye-labelled water at a common nominal application intensity of 20 mm/h. The three water amounts were imposed within plots. Each irrigation amount had one subplot per vegetation class per moraine. Vertical soil faces were subsamples of those subplots.
- Moraine age, soil texture, organic matter and vegetation covaried across sites. One-time images at 24 hours integrate water movement up to excavation. They establish the distribution of visible tracer, with no direct water flux or flow velocity measurement.
- Dark organic matter made the dye harder to detect in the oldest surface soil. Rock layers and the excavation depth limited the maximum observable depth in younger profiles. Individual Figure 7 depths and fractions and Figure 10 category frequencies are approximate readings from plotted data.
- The frozen GOLD ecosystem 6300 names soil in a proglacial forefield. The independently studied Stein soils match that material. Source occurrence counts and a direct link from the GOLD record to these plots are unspecified. The existing nutrient, clipping and soil carbon studies stay independent.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T002235Z-stein-glacier-forefield-soil-dye-tracing
kind: record
repository: CultureBotAI/HabitatMech
title: Field irrigation traces contrasting flow paths in the Stein Glacier forefield
  soils
started_at: '2026-12-18T00:20:32.502722Z'
finished_at: '2026-12-18T00:22:35.006086Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently inspected the primary figures, source
    Methods, depth and frequency denominators, native material and ecological design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Stain covered about 70% of a 25-cm-deep profile row in the youngest moraine
  and essentially none in the oldest under matched 20-mm irrigation and low vegetation
  complexity. The oldest soil most frequently had stain patterns classified as low-interaction
  macropore flow.
source:
  git_revision: 88eac2eeca6d78e7ddfa4885d073edae346cb36e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forefield_soil.yaml
    sha256: aadc2a85dc1e3690066d36edebee0521d76014664923850ba3f50d456eda56d2
    role: target
  - path: reviews/structured/20261215T221344Z-damma-forefield-soil-clipping/review.yaml
    sha256: 3a8fec04a0b64427ad5e2821ec02250450795282dc473dc27dfd6f5c878de7b2
    role: context
  - path: reviews/structured/20261217T060201Z-morteratsch-forefield-soil-organic-matter/review.yaml
    sha256: 4a6b6c675f628af46bc6c4e4e0e71c3f6360b36c532cf103aa422bb2c6446ad5
    role: context
targets:
- target_id: habitatmech:GOLD.c5545d6102
  label: proglacial forefield soil
  path: data/habitats/terrestrial/forefield_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forefield_soil.yaml
    role: Authoritative study graph
scope:
  description: Hartmann and colleagues applied dye-labelled water to soils on four
    moraines in the forefield of the Stein Glacier, Switzerland, in July and August
    2018. They excavated intact soil in place the following day and photographed up
    to five vertical faces in each subplot.
  selection: The frozen GOLD ecosystem 6300 names soil in a proglacial forefield.
    The independently studied Stein soils match that material. Source occurrence counts
    and a direct link from the GOLD record to these plots are unspecified. The existing
    nutrient, clipping and soil carbon studies stay independent.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c5545d6102
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forefield_soil.yaml
  locator: GOLD 6300 and the three existing forefield studies
  summary: The frozen GOLD ecosystem 6300 names soil in a proglacial forefield. The
    independently studied Stein soils match that material. Source occurrence counts
    and a direct link from the GOLD record to these plots are unspecified. The existing
    nutrient, clipping and soil carbon studies stay independent.
  snapshot_sha256: aadc2a85dc1e3690066d36edebee0521d76014664923850ba3f50d456eda56d2
  accessed_at: '2026-12-18T00:22:35.006086Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.5194/hess-24-3271-2020
  locator: Hartmann et al. 2020, §§2.1–2.4 and 4.2, Figs. 7, 9 and 10, pp. 3273–3276
    and 3279–3283.
  summary: 'Hartmann and colleagues applied dye-labelled water to soils on four moraines
    in the forefield of the Stein Glacier, Switzerland, in July and August 2018. They
    excavated intact soil in place the following day and photographed up to five vertical
    faces in each subplot. Figure 7, low vegetation complexity and 20 mm applied water:
    at 25 cm depth, approximately 70% of the horizontal profile width was dye-stained
    in the 30-year soil and essentially none in the 10,000-year soil. These plotted
    fractions average stained pixels across the excavated faces. Each profile here
    describes one subplot per moraine. Figure 7, 10,000-year moraine, medium vegetation
    complexity: marked depths reached by dye were approximately 46, 23 and 55 cm following
    20, 40 and 60 mm of applied water, respectively. The three values describe neighbouring
    subplots in a single field plot. Across the study the authors reported no significant
    difference in staining patterns or derived flow types by irrigation amount or
    vegetation complexity (§4.2). Figures 9–10: the relative frequency of depth observations
    assigned to low-interaction macropore flow was approximately 0.04 at 30 years
    and 0.83 at 10,000 years. The high-interaction macropore or finger-flow class
    occurred at approximately 0.25 and 0.04, respectively. The categories derive from
    stain geometry. Frequencies count classified observations and have no water-volume
    denominator.'
  snapshot_sha256: 31a72b68242ecea20ac4763c2220e5e7ea7a3c384b9b64c2e00e974e6695385a
  accessed_at: '2026-12-18T00:22:35.006086Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261217T060201Z-morteratsch-forefield-soil-organic-matter/review.yaml
  locator: Morteratsch forefield soil carbon measurements
  summary: The frozen GOLD ecosystem 6300 names soil in a proglacial forefield. The
    independently studied Stein soils match that material. Source occurrence counts
    and a direct link from the GOLD record to these plots are unspecified. The existing
    nutrient, clipping and soil carbon studies stay independent.
  snapshot_sha256: 4a6b6c675f628af46bc6c4e4e0e71c3f6360b36c532cf103aa422bb2c6446ad5
  accessed_at: '2026-12-18T00:22:35.006086Z'
  support: supports
- evidence_id: E4
  kind: database
  reference: data/habitats/terrestrial/forefield_soil.yaml
  locator: GOLD material and independent field match
  summary: The frozen GOLD ecosystem 6300 names soil in a proglacial forefield. The
    independently studied Stein soils match that material. Source occurrence counts
    and a direct link from the GOLD record to these plots are unspecified. The existing
    nutrient, clipping and soil carbon studies stay independent.
  snapshot_sha256: 6e6cc02d518c02cf0fb1f67e103f7649a678fa554ac84aeff181326633be7abf
  accessed_at: '2026-12-18T00:22:35.006086Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forefield_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/stein-glacier-forefield-soil-dye-tracing/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/stein-glacier-forefield-soil-dye-tracing/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/stein-glacier-forefield-soil-dye-tracing/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Physical infiltration and classified flow patterns in field-treated forefield
    soil
  outcome: supported
  summary: 'Figure 7, low vegetation complexity and 20 mm applied water: at 25 cm
    depth, approximately 70% of the horizontal profile width was dye-stained in the
    30-year soil and essentially none in the 10,000-year soil. These plotted fractions
    average stained pixels across the excavated faces. Each profile here describes
    one subplot per moraine. Figure 7, 10,000-year moraine, medium vegetation complexity:
    marked depths reached by dye were approximately 46, 23 and 55 cm following 20,
    40 and 60 mm of applied water, respectively. The three values describe neighbouring
    subplots in a single field plot. Across the study the authors reported no significant
    difference in staining patterns or derived flow types by irrigation amount or
    vegetation complexity (§4.2). Figures 9–10: the relative frequency of depth observations
    assigned to low-interaction macropore flow was approximately 0.04 at 30 years
    and 0.83 at 10,000 years. The high-interaction macropore or finger-flow class
    occurred at approximately 0.25 and 0.04, respectively. The categories derive from
    stain geometry. Frequencies count classified observations and have no water-volume
    denominator.'
  target_ids:
  - habitatmech:GOLD.c5545d6102
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: stein-glacier-forefield-soil-dye-tracing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The proglacial forefield soil record lacks a measured field response to applied
    water
  description: Stain covered about 70% of a 25-cm-deep profile row in the youngest
    moraine and essentially none in the oldest under matched 20-mm irrigation and
    low vegetation complexity. The oldest soil most frequently had stain patterns
    classified as low-interaction macropore flow.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.c5545d6102
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forefield_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the field irrigation and profile observations on all four moraines
    while retaining the existing three studies.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three existing graphs and source scope.
  - Keep the imposed irrigation separate from the spatial age comparison.
  - Identify the experimental subplot, nested profile readings, visible dye fraction
    and classification denominator.
  target_ids:
  - habitatmech:GOLD.c5545d6102
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forefield_soil.yaml
    role: Authoritative study graph
limitations:
- The four moraines had estimated exposure ages of 30, 160, 3,000 and 10,000 years.
  At each moraine three field plots were chosen for low, medium and high vegetation
  complexity. Each plot comprised three adjoining 0.5 × 1 m subplots. The figures
  compare locations along one glacier forefield.
- The three subplots of each plot received 20, 40 or 60 mm of dye-labelled water at
  a common nominal application intensity of 20 mm/h. The three water amounts were
  imposed within plots. Each irrigation amount had one subplot per vegetation class
  per moraine. Vertical soil faces were subsamples of those subplots.
- Moraine age, soil texture, organic matter and vegetation covaried across sites.
  One-time images at 24 hours integrate water movement up to excavation. They establish
  the distribution of visible tracer, with no direct water flux or flow velocity measurement.
- Dark organic matter made the dye harder to detect in the oldest surface soil. Rock
  layers and the excavation depth limited the maximum observable depth in younger
  profiles. Individual Figure 7 depths and fractions and Figure 10 category frequencies
  are approximate readings from plotted data.
- The frozen GOLD ecosystem 6300 names soil in a proglacial forefield. The independently
  studied Stein soils match that material. Source occurrence counts and a direct link
  from the GOLD record to these plots are unspecified. The existing nutrient, clipping
  and soil carbon studies stay independent.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T060201Z-morteratsch-forefield-soil-organic-matter
  relationship: Extends the Morteratsch carbon and Damma vegetation work with a geographically
    independent soil hydrology study.
```
