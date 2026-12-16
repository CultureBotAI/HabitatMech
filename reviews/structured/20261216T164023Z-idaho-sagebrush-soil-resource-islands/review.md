# Soil carbon and nitrogen six years after shrub removal in Idaho sagebrush steppe

- Review: 20261216T164023Z-idaho-sagebrush-soil-resource-islands
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T16:38:07.875341Z
- Finished UTC: 2026-12-16T16:40:23.608015Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A six-year sagebrush-removal experiment in Idaho increased total carbon concentration in surface soil. A spatial contrast in soil carbon and nitrogen persisted around former shrub locations.

## Scope And Provenance

Barton Road sagebrush plots in southeastern Idaho, their standing and former shrub positions, and soil in the upper 10 cm.

Selection: Big sagebrush accounted for about 95% of shrub cover at this site. The intervention and soil samples belong to a shrub-dominated area that matches the ENVO environment. The study does not establish an organism-level association for BacDive isolates.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000300 | data/habitats/terrestrial/scrubland_area.yaml | generated | scrubland area |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000300 | The native validation passed. |
| overlay | passed | True | ENVO:00000300 | The native validation passed. |
| strict | passed | True | ENVO:00000300 | The native validation passed. |

## Scientific And Domain Assessments

### Six-year shrub removal and the persistence of soil nutrient patches

evidence: supported. Targets: ENVO:00000300.

At Barton Road in southeastern Idaho, Bechtold and Inouye assigned treatments to sagebrush-steppe plots. They removed shrubs from three plots and retained four undisturbed controls. Six years later, they collected five pairs of cores per plot and divided them at 5 and 10 cm. Six years after shrub removal, total carbon concentration in the upper 10 cm of soil was 25% higher on removal plots than on controls (P = 0.003). The combustion assay included native carbonates and measured the sampled soil on a mass basis. Former canopy positions remained enriched in total carbon and nitrogen relative to open spaces six years after removal. The authors sampled the former canopy beside stumps. On plots with standing shrubs they sampled beneath the canopy and in the adjacent open space.

## Findings

### F1: The shrub-removal trial measures both a plot effect and a surviving microsite contrast

minor / open / confirmed; issue key: idaho-sagebrush-soil-resource-islands.

At Barton Road in southeastern Idaho, Bechtold and Inouye assigned treatments to sagebrush-steppe plots. They removed shrubs from three plots and retained four undisturbed controls. Six years later, they collected five pairs of cores per plot and divided them at 5 and 10 cm. Six years after shrub removal, total carbon concentration in the upper 10 cm of soil was 25% higher on removal plots than on controls (P = 0.003). The combustion assay included native carbonates and measured the sampled soil on a mass basis. Former canopy positions remained enriched in total carbon and nitrogen relative to open spaces six years after removal. The authors sampled the former canopy beside stumps. On plots with standing shrubs they sampled beneath the canopy and in the adjacent open space.

## Recommended Actions And Acceptance Checks

### ACT1

Add the removal effect on total soil carbon concentration and the paired nutrient comparison within the plots.

- Identify the three removal plots and four controls.
- Record a total-carbon concentration including carbonates.
- Distinguish the plot treatment from an association with sampling position.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/scrubland_area.yaml; Native identity and source attestation | supports | Big sagebrush accounted for about 95% of shrub cover at this site. The intervention and soil samples belong to a shrub-dominated area that matches the ENVO environment. The study does not establish an organism-level association for BacDive isolates. |
| E2 | https://doi.org/10.1016/j.jaridenv.2007.02.004; First author’s copy, article abstract, Methods 2.1, Figure 1 and Table 2. Curator-authored reading. | supports | A six-year sagebrush-removal experiment in Idaho increased total carbon concentration in surface soil. A spatial contrast in soil carbon and nitrogen persisted around former shrub locations. |
| E3 | https://doi.org/10.1016/j.jaridenv.2007.02.004; Study site and design, pp. 124–125. The primary source is linked in the reading record. | supports | At Barton Road in southeastern Idaho, Bechtold and Inouye assigned treatments to sagebrush-steppe plots. They removed shrubs from three plots and retained four undisturbed controls. Six years later, they collected five pairs of cores per plot and divided them at 5 and 10 cm. |
| E4 | https://doi.org/10.1016/j.jaridenv.2007.02.004; Abstract. Methods, combustion analysis. Figure 1 and Table 1, treatment contrast. | supports | Six years after shrub removal, total carbon concentration in the upper 10 cm of soil was 25% higher on removal plots than on controls (P = 0.003). The combustion assay included native carbonates and measured the sampled soil on a mass basis. |
| E5 | https://doi.org/10.1016/j.jaridenv.2007.02.004; Results, paired samples, Figure 2 and Table 2. | supports | Former canopy positions remained enriched in total carbon and nitrogen relative to open spaces six years after removal. The authors sampled the former canopy beside stumps. On plots with standing shrubs they sampled beneath the canopy and in the adjacent open space. |
| E6 | https://doi.org/10.1016/j.jaridenv.2007.02.004; Elsevier Article Retrieval metadata, title and DOI. | supports | Publisher metadata confirm the article identity. Quantitative observations came from the first author’s article copy. |

## Limits And Additional Notes

- The upper-soil measurements are concentrations. An areal stock or a change in organic carbon alone cannot be calculated from these comparisons.
- The proposed role of grass roots and litter inputs in the increase was not directly tested as a mediator.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T164023Z-idaho-sagebrush-soil-resource-islands
kind: record
repository: CultureBotAI/HabitatMech
title: Soil carbon and nitrogen six years after shrub removal in Idaho sagebrush steppe
started_at: '2026-12-16T16:38:07.875341Z'
finished_at: '2026-12-16T16:40:23.608015Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary article in the first author’s online copy.
    Cross-checked the field site and direction of the treatment response against the
    publisher’s version and recorded the treatment counts, sampled depths and measurement
    basis.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A six-year sagebrush-removal experiment in Idaho increased total carbon concentration
  in surface soil. A spatial contrast in soil carbon and nitrogen persisted around
  former shrub locations.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/scrubland_area.yaml
    sha256: 0c98b185f470c54f061d9dded9407b66e6c997e90b37158daa600113e09c5642
    role: target
  - path: reviews/structured/20261211T211056Z-scrubland-area-rainout-soil-responses/review.yaml
    sha256: 465555744ec21ec8d7b5fc3100239020db8a3e1328b02baf425fcdc2f5a89872
    role: context
targets:
- target_id: ENVO:00000300
  label: scrubland area
  path: data/habitats/terrestrial/scrubland_area.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/scrubland_area.yaml
    role: Authoritative study graph
scope:
  description: Barton Road sagebrush plots in southeastern Idaho, their standing and
    former shrub positions, and soil in the upper 10 cm.
  selection: Big sagebrush accounted for about 95% of shrub cover at this site. The
    intervention and soil samples belong to a shrub-dominated area that matches the
    ENVO environment. The study does not establish an organism-level association for
    BacDive isolates.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000300
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/scrubland_area.yaml
  locator: Native identity and source attestation
  summary: Big sagebrush accounted for about 95% of shrub cover at this site. The
    intervention and soil samples belong to a shrub-dominated area that matches the
    ENVO environment. The study does not establish an organism-level association for
    BacDive isolates.
  snapshot_sha256: 0c98b185f470c54f061d9dded9407b66e6c997e90b37158daa600113e09c5642
  accessed_at: '2026-12-16T16:40:23.608015Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.jaridenv.2007.02.004
  locator: First author’s copy, article abstract, Methods 2.1, Figure 1 and Table
    2. Curator-authored reading.
  summary: A six-year sagebrush-removal experiment in Idaho increased total carbon
    concentration in surface soil. A spatial contrast in soil carbon and nitrogen
    persisted around former shrub locations.
  snapshot_sha256: cf9c75a5e8c5c5188759fe43b03f101e9eadbdc5d7747c8282351ce04da2c324
  accessed_at: '2026-12-16T16:40:23.608015Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.jaridenv.2007.02.004
  locator: Study site and design, pp. 124–125. The primary source is linked in the
    reading record.
  summary: At Barton Road in southeastern Idaho, Bechtold and Inouye assigned treatments
    to sagebrush-steppe plots. They removed shrubs from three plots and retained four
    undisturbed controls. Six years later, they collected five pairs of cores per
    plot and divided them at 5 and 10 cm.
  snapshot_sha256: cf9c75a5e8c5c5188759fe43b03f101e9eadbdc5d7747c8282351ce04da2c324
  accessed_at: '2026-12-16T16:40:23.608015Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.jaridenv.2007.02.004
  locator: Abstract. Methods, combustion analysis. Figure 1 and Table 1, treatment
    contrast.
  summary: Six years after shrub removal, total carbon concentration in the upper
    10 cm of soil was 25% higher on removal plots than on controls (P = 0.003). The
    combustion assay included native carbonates and measured the sampled soil on a
    mass basis.
  snapshot_sha256: cf9c75a5e8c5c5188759fe43b03f101e9eadbdc5d7747c8282351ce04da2c324
  accessed_at: '2026-12-16T16:40:23.608015Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.jaridenv.2007.02.004
  locator: Results, paired samples, Figure 2 and Table 2.
  summary: Former canopy positions remained enriched in total carbon and nitrogen
    relative to open spaces six years after removal. The authors sampled the former
    canopy beside stumps. On plots with standing shrubs they sampled beneath the canopy
    and in the adjacent open space.
  snapshot_sha256: cf9c75a5e8c5c5188759fe43b03f101e9eadbdc5d7747c8282351ce04da2c324
  accessed_at: '2026-12-16T16:40:23.608015Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.jaridenv.2007.02.004
  locator: Elsevier Article Retrieval metadata, title and DOI.
  summary: Publisher metadata confirm the article identity. Quantitative observations
    came from the first author’s article copy.
  snapshot_sha256: 9bd153c515401d4d628b19351eeb46687f7b8381a892bf3bd0d0d199aeda46a4
  accessed_at: '2026-12-16T16:40:23.608015Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/scrubland_area.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000300
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/idaho-sagebrush-soil-resource-islands/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000300
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/idaho-sagebrush-soil-resource-islands/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/idaho-sagebrush-soil-resource-islands/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000300
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Six-year shrub removal and the persistence of soil nutrient patches
  outcome: supported
  summary: At Barton Road in southeastern Idaho, Bechtold and Inouye assigned treatments
    to sagebrush-steppe plots. They removed shrubs from three plots and retained four
    undisturbed controls. Six years later, they collected five pairs of cores per
    plot and divided them at 5 and 10 cm. Six years after shrub removal, total carbon
    concentration in the upper 10 cm of soil was 25% higher on removal plots than
    on controls (P = 0.003). The combustion assay included native carbonates and measured
    the sampled soil on a mass basis. Former canopy positions remained enriched in
    total carbon and nitrogen relative to open spaces six years after removal. The
    authors sampled the former canopy beside stumps. On plots with standing shrubs
    they sampled beneath the canopy and in the adjacent open space.
  target_ids:
  - ENVO:00000300
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: idaho-sagebrush-soil-resource-islands
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The shrub-removal trial measures both a plot effect and a surviving microsite
    contrast
  description: At Barton Road in southeastern Idaho, Bechtold and Inouye assigned
    treatments to sagebrush-steppe plots. They removed shrubs from three plots and
    retained four undisturbed controls. Six years later, they collected five pairs
    of cores per plot and divided them at 5 and 10 cm. Six years after shrub removal,
    total carbon concentration in the upper 10 cm of soil was 25% higher on removal
    plots than on controls (P = 0.003). The combustion assay included native carbonates
    and measured the sampled soil on a mass basis. Former canopy positions remained
    enriched in total carbon and nitrogen relative to open spaces six years after
    removal. The authors sampled the former canopy beside stumps. On plots with standing
    shrubs they sampled beneath the canopy and in the adjacent open space.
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
  - ENVO:00000300
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/scrubland_area.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the removal effect on total soil carbon concentration and the paired
    nutrient comparison within the plots.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the three removal plots and four controls.
  - Record a total-carbon concentration including carbonates.
  - Distinguish the plot treatment from an association with sampling position.
  target_ids:
  - ENVO:00000300
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/scrubland_area.yaml
    role: Authoritative study graph
limitations:
- The upper-soil measurements are concentrations. An areal stock or a change in organic
  carbon alone cannot be calculated from these comparisons.
- The proposed role of grass roots and litter inputs in the increase was not directly
  tested as a mediator.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T211056Z-scrubland-area-rainout-soil-responses
  relationship: The prior soil study tested precipitation exclusion in a Chinese mountain
    shrubland. This independent field experiment compares shrub removal with unmanipulated
    plots.
```
