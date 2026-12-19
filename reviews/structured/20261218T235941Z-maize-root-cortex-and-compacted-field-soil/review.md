# Machine traffic, soil bulk density and penetration resistance in two maize fields

- Review: 20261218T235941Z-maize-root-cortex-and-compacted-field-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T23:58:26.088558Z
- Finished UTC: 2026-12-18T23:59:41.295191Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Machine traffic raised bulk density and cone penetration resistance in cultivated soils at both Willcox, Arizona, and Rock Springs, Pennsylvania.

## Scope And Provenance

Plot-scale compaction and measured soil physical properties at Willcox and Rock Springs.

Selection: Both field sites were tilled or cultivated maize plots with direct measurements of soil. Their material matches the arable soil record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 93abf04f0eaef3a97b0fcc0600a84c265f9943b9.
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

### Mechanical compaction of arable soils in two field trials

evidence: supported. Targets: ENVO:00005742.

The Willcox experiment compared machine-compacted plots with noncompacted plots in Grabe clay loam during the 2016 maize season. The authors used a randomized split-plot design. The Rock Springs experiment compared machine-compacted plots with noncompacted plots in Hagerstown silt loam during the 2017 maize season. The supplement describes four replications of six maize genotypes. Bulk density at Willcox was 1.60 g/cm³ in compacted plots and 1.48 g/cm³ in noncompacted plots. Across the 45 cm profile at Rock Springs, bulk density was 1.30 g/cm³ in compacted plots and 1.22 g/cm³ in noncompacted plots. Cone penetration resistance over the 45 cm profile was 54% greater in the compacted treatment at Willcox. The comparison is relative to the noncompacted treatment at the same site. Cone penetration resistance over the 45 cm profile was 43% greater in the compacted treatment at Rock Springs. The comparison is relative to the noncompacted treatment at the same site.

## Findings

### F1: Paired field treatments measure compaction of two cultivated soils

minor / open / confirmed; issue key: maize-root-cortex-and-compacted-field-soil.

The Willcox experiment compared machine-compacted plots with noncompacted plots in Grabe clay loam during the 2016 maize season. The authors used a randomized split-plot design. The Rock Springs experiment compared machine-compacted plots with noncompacted plots in Hagerstown silt loam during the 2017 maize season. The supplement describes four replications of six maize genotypes. Bulk density at Willcox was 1.60 g/cm³ in compacted plots and 1.48 g/cm³ in noncompacted plots. Across the 45 cm profile at Rock Springs, bulk density was 1.30 g/cm³ in compacted plots and 1.22 g/cm³ in noncompacted plots. Cone penetration resistance over the 45 cm profile was 54% greater in the compacted treatment at Willcox. The comparison is relative to the noncompacted treatment at the same site. Cone penetration resistance over the 45 cm profile was 43% greater in the compacted treatment at Rock Springs. The comparison is relative to the noncompacted treatment at the same site.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field compaction contrast for soil bulk density and penetrometer resistance in Arizona and Pennsylvania.

- Match the soil series, treatment and bulk-density unit to each field site.
- Check 45 cm resistance contrasts in the original supplementary methods.
- Keep the conflicting phenotype-labelled workbook comparisons out of the soil graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/arable_soil.yaml; Native identity and source attestation | supports | Both field sites were tilled or cultivated maize plots with direct measurements of soil. Their material matches the arable soil record. |
| E2 | https://doi.org/10.1073/pnas.2012087118; Field Experiments and SI Appendix, Maize Field Experiments | supports | The Willcox experiment compared machine-compacted plots with noncompacted plots in Grabe clay loam during the 2016 maize season. The authors used a randomized split-plot design. |
| E3 | https://doi.org/10.1073/pnas.2012087118; Field Experiments and SI Appendix, Maize Field Experiments | supports | The Rock Springs experiment compared machine-compacted plots with noncompacted plots in Hagerstown silt loam during the 2017 maize season. The supplement describes four replications of six maize genotypes. |
| E4 | https://doi.org/10.1073/pnas.2012087118; Field Experiments, ARBC bulk density | supports | Bulk density at Willcox was 1.60 g/cm³ in compacted plots and 1.48 g/cm³ in noncompacted plots. |
| E5 | https://doi.org/10.1073/pnas.2012087118; Field Experiments, PSU bulk density | supports | Across the 45 cm profile at Rock Springs, bulk density was 1.30 g/cm³ in compacted plots and 1.22 g/cm³ in noncompacted plots. |
| E6 | https://doi.org/10.1073/pnas.2012087118; SI Appendix, Maize Field Experiments, ARBC penetrometer measurements | supports | Cone penetration resistance over the 45 cm profile was 54% greater in the compacted treatment at Willcox. The comparison is relative to the noncompacted treatment at the same site. |
| E7 | https://doi.org/10.1073/pnas.2012087118; SI Appendix, Maize Field Experiments, PSU penetrometer measurements | supports | Cone penetration resistance over the 45 cm profile was 43% greater in the compacted treatment at Rock Springs. The comparison is relative to the noncompacted treatment at the same site. |
| E8 | https://doi.org/10.5281/zenodo.4455953; MCS Compaction.xlsx, Phenotypic Data, compacted D75 rows 51, 53, 55 and 58 | supports | The labelled compacted rows in the Phenotypic Data worksheet give lower mean D75 for the MCS group at both sites. The published Figure 7 and text designate the larger compacted means as MCS. Soil bulk density and cone resistance are reported independently in the field methods and supplement. |
| E9 | https://doi.org/10.1093/jxb/eraa165; Plant material and growth conditions, Figure 1 | supports | Vanhees and colleagues describe the soil series, machine treatment, preplant penetrometer readings and depth-resolved soil measurements from both field locations. |

## Limits And Additional Notes

- The trials document treated and control plots at two sites in different years. Site texture, weather and machinery differed together.
- The labelled compacted rows in the Phenotypic Data worksheet give lower mean D75 for the MCS group at both sites. The published Figure 7 and text designate the larger compacted means as MCS. Soil bulk density and cone resistance are reported independently in the field methods and supplement.
- The GOLD path documents the habitat class. The publication supplies independent field measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T235941Z-maize-root-cortex-and-compacted-field-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Machine traffic, soil bulk density and penetration resistance in two maize
  fields
started_at: '2026-12-18T23:58:26.088558Z'
finished_at: '2026-12-18T23:59:41.295191Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked site identities, units and treatment directions in the
    original article and supplementary methods. Compared Figure 7 with the archived
    workbook and checked the primary description of the field instrumentation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Machine traffic raised bulk density and cone penetration resistance in cultivated
  soils at both Willcox, Arizona, and Rock Springs, Pennsylvania.
source:
  git_revision: 93abf04f0eaef3a97b0fcc0600a84c265f9943b9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/arable_soil.yaml
    sha256: 132b0634bf8adeb85f5da0f515f9d294cd95763386c6a9f0ea794950078e4210
    role: target
  - path: reviews/structured/20261217T120839Z-cerignola-arable-soil-irrigation-sodium/review.yaml
    sha256: 3f4052df9d7e120a806e40d6984a1a15125a135a394bed15de15d94d54da4ef6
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
  description: Plot-scale compaction and measured soil physical properties at Willcox
    and Rock Springs.
  selection: Both field sites were tilled or cultivated maize plots with direct measurements
    of soil. Their material matches the arable soil record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005742
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/arable_soil.yaml
  locator: Native identity and source attestation
  summary: Both field sites were tilled or cultivated maize plots with direct measurements
    of soil. Their material matches the arable soil record.
  snapshot_sha256: 132b0634bf8adeb85f5da0f515f9d294cd95763386c6a9f0ea794950078e4210
  accessed_at: '2026-12-18T23:59:41.295191Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.2012087118
  locator: Field Experiments and SI Appendix, Maize Field Experiments
  summary: The Willcox experiment compared machine-compacted plots with noncompacted
    plots in Grabe clay loam during the 2016 maize season. The authors used a randomized
    split-plot design.
  snapshot_sha256: dab1f1271b31ee5b190c8253696fa8937059b30304b5a12a5934b1b8b30714fa
  accessed_at: '2026-12-18T23:59:41.295191Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.2012087118
  locator: Field Experiments and SI Appendix, Maize Field Experiments
  summary: The Rock Springs experiment compared machine-compacted plots with noncompacted
    plots in Hagerstown silt loam during the 2017 maize season. The supplement describes
    four replications of six maize genotypes.
  snapshot_sha256: dab1f1271b31ee5b190c8253696fa8937059b30304b5a12a5934b1b8b30714fa
  accessed_at: '2026-12-18T23:59:41.295191Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.2012087118
  locator: Field Experiments, ARBC bulk density
  summary: Bulk density at Willcox was 1.60 g/cm³ in compacted plots and 1.48 g/cm³
    in noncompacted plots.
  snapshot_sha256: dab1f1271b31ee5b190c8253696fa8937059b30304b5a12a5934b1b8b30714fa
  accessed_at: '2026-12-18T23:59:41.295191Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.2012087118
  locator: Field Experiments, PSU bulk density
  summary: Across the 45 cm profile at Rock Springs, bulk density was 1.30 g/cm³ in
    compacted plots and 1.22 g/cm³ in noncompacted plots.
  snapshot_sha256: dab1f1271b31ee5b190c8253696fa8937059b30304b5a12a5934b1b8b30714fa
  accessed_at: '2026-12-18T23:59:41.295191Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.2012087118
  locator: SI Appendix, Maize Field Experiments, ARBC penetrometer measurements
  summary: Cone penetration resistance over the 45 cm profile was 54% greater in the
    compacted treatment at Willcox. The comparison is relative to the noncompacted
    treatment at the same site.
  snapshot_sha256: dab1f1271b31ee5b190c8253696fa8937059b30304b5a12a5934b1b8b30714fa
  accessed_at: '2026-12-18T23:59:41.295191Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.2012087118
  locator: SI Appendix, Maize Field Experiments, PSU penetrometer measurements
  summary: Cone penetration resistance over the 45 cm profile was 43% greater in the
    compacted treatment at Rock Springs. The comparison is relative to the noncompacted
    treatment at the same site.
  snapshot_sha256: dab1f1271b31ee5b190c8253696fa8937059b30304b5a12a5934b1b8b30714fa
  accessed_at: '2026-12-18T23:59:41.295191Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.5281/zenodo.4455953
  locator: MCS Compaction.xlsx, Phenotypic Data, compacted D75 rows 51, 53, 55 and
    58
  summary: The labelled compacted rows in the Phenotypic Data worksheet give lower
    mean D75 for the MCS group at both sites. The published Figure 7 and text designate
    the larger compacted means as MCS. Soil bulk density and cone resistance are reported
    independently in the field methods and supplement.
  snapshot_sha256: dab1f1271b31ee5b190c8253696fa8937059b30304b5a12a5934b1b8b30714fa
  accessed_at: '2026-12-18T23:59:41.295191Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.1093/jxb/eraa165
  locator: Plant material and growth conditions, Figure 1
  summary: Vanhees and colleagues describe the soil series, machine treatment, preplant
    penetrometer readings and depth-resolved soil measurements from both field locations.
  snapshot_sha256: 9eb628839b78373a81b20028086692f8df4a09da6bfe9e452c5fc80816501727
  accessed_at: '2026-12-18T23:59:41.295191Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-soils-regression-7881973/.temp/maize-root-cortex-and-compacted-field-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-soils-regression-7881973/.temp/maize-root-cortex-and-compacted-field-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-soils-regression-7881973/.temp/maize-root-cortex-and-compacted-field-soil/projected.tsv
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
  topic: Mechanical compaction of arable soils in two field trials
  outcome: supported
  summary: The Willcox experiment compared machine-compacted plots with noncompacted
    plots in Grabe clay loam during the 2016 maize season. The authors used a randomized
    split-plot design. The Rock Springs experiment compared machine-compacted plots
    with noncompacted plots in Hagerstown silt loam during the 2017 maize season.
    The supplement describes four replications of six maize genotypes. Bulk density
    at Willcox was 1.60 g/cm³ in compacted plots and 1.48 g/cm³ in noncompacted plots.
    Across the 45 cm profile at Rock Springs, bulk density was 1.30 g/cm³ in compacted
    plots and 1.22 g/cm³ in noncompacted plots. Cone penetration resistance over the
    45 cm profile was 54% greater in the compacted treatment at Willcox. The comparison
    is relative to the noncompacted treatment at the same site. Cone penetration resistance
    over the 45 cm profile was 43% greater in the compacted treatment at Rock Springs.
    The comparison is relative to the noncompacted treatment at the same site.
  target_ids:
  - ENVO:00005742
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
findings:
- finding_id: F1
  issue_key: maize-root-cortex-and-compacted-field-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Paired field treatments measure compaction of two cultivated soils
  description: The Willcox experiment compared machine-compacted plots with noncompacted
    plots in Grabe clay loam during the 2016 maize season. The authors used a randomized
    split-plot design. The Rock Springs experiment compared machine-compacted plots
    with noncompacted plots in Hagerstown silt loam during the 2017 maize season.
    The supplement describes four replications of six maize genotypes. Bulk density
    at Willcox was 1.60 g/cm³ in compacted plots and 1.48 g/cm³ in noncompacted plots.
    Across the 45 cm profile at Rock Springs, bulk density was 1.30 g/cm³ in compacted
    plots and 1.22 g/cm³ in noncompacted plots. Cone penetration resistance over the
    45 cm profile was 54% greater in the compacted treatment at Willcox. The comparison
    is relative to the noncompacted treatment at the same site. Cone penetration resistance
    over the 45 cm profile was 43% greater in the compacted treatment at Rock Springs.
    The comparison is relative to the noncompacted treatment at the same site.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field compaction contrast for soil bulk density and penetrometer
    resistance in Arizona and Pennsylvania.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the soil series, treatment and bulk-density unit to each field site.
  - Check 45 cm resistance contrasts in the original supplementary methods.
  - Keep the conflicting phenotype-labelled workbook comparisons out of the soil graph.
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
limitations:
- The trials document treated and control plots at two sites in different years. Site
  texture, weather and machinery differed together.
- The labelled compacted rows in the Phenotypic Data worksheet give lower mean D75
  for the MCS group at both sites. The published Figure 7 and text designate the larger
  compacted means as MCS. Soil bulk density and cone resistance are reported independently
  in the field methods and supplement.
- The GOLD path documents the habitat class. The publication supplies independent
  field measurements.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T120839Z-cerignola-arable-soil-irrigation-sodium
  relationship: follows_up
```
