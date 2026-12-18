# Nitrogen addition, field moisture and mineral-soil nitrogenase activity in two Puerto Rican forests

- Review: 20261218T083405Z-luquillo-tropical-mineral-soil-nitrogenase
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T08:31:58.712046Z
- Finished UTC: 2026-12-18T08:34:05.506599Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Cusack and colleagues assayed mineral-soil cores from paired control and nitrogen-fertilized plots in two Luquillo forests. Mean acetylene reduction was lower in fertilized soils at each site. Across field samples, wetter soil had greater nitrogenase activity. The authors combined the assay with measured bulk soil stocks to estimate a potential nitrogen input per square metre.

## Scope And Provenance

Compare the 0–10 cm mineral soil in the lower Bisley and upper Icacos plots. Soil chemistry and projected nitrogen input have distinct units and evidentiary roles.

Selection: The native GOLD path is Environmental &gt; Terrestrial &gt; Soil &gt; Tropical forest &gt; Mineral soil (gold.ecosystem:6015). The paper independently documents the sampled layer in Luquillo forest plots. The record has no specimen count connecting the experimental plots to GOLD.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 203314f4651cd0086afd3ed6b0f2e1cd9d02a8a0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6b897bb191 | data/habitats/terrestrial/mineral_soil.yaml | generated | tropical forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |

## Scientific And Domain Assessments

### Mineral-soil nitrogenase response and potential nitrogen input in Luquillo

evidence: supported. Targets: habitatmech:GOLD.6b897bb191.

The authors sampled 0–10 cm soil separately from the recognizable surface litter. Sites were Bisley at 260 m and Icacos at 640 m. Each forest had three pairs of 20 × 20 m plots. Three to five cores per plot were assayed in April and May 2006. One plot in each pair received ammonium nitrate in two applications each year beginning in 2002, totalling 50 kg N/ha/year. The partner plot served as a control. Control and fertilized means were 0.11 ± 0.03 and 0.09 ± 0.02 at Bisley, and 0.06 ± 0.02 and 0.04 ± 0.02 at Icacos, in nmol acetylene reduced/g dry soil/h (mean ± SE, three plots). Each within-forest pair shares a significance letter. The overall fertilization term across compartments had F = 7 and P &lt; 0.01. Soil moisture predicted higher activity in the log-linear field comparison across the two forests. The mean field water content was 0.85 ± 0.03 g/g dry soil at Bisley and 0.75 ± 0.04 at Icacos (mean ± SE across six plots per forest). Field moisture and soil C:N jointly explained 29% of the variation in soil assay activity (P &lt; 0.05), with moisture accounting for most of the explained variation. The model does not isolate an independent effect of changing C:N. The authors used one mole of nitrogen gas per three moles of acetylene reduced. Potential inputs for control and fertilized plots were 61.8 ± 16.7 and 58.1 ± 11.3 at Bisley, and 37.0 ± 11.9 and 20.2 ± 4.9 at Icacos (µg N/m² ground/h, mean ± SE). The authors measured dry bulk density in each plot and used the 0–10 cm soil stock to scale mass-specific activity to ground area. This calculation assumes the assayed cores represent that soil layer.

## Findings

### F1: The mineral soil record lacks the Luquillo surface-soil nitrogenase measurements

minor / open / confirmed; issue key: luquillo-tropical-mineral-soil-nitrogenase.

The authors sampled 0–10 cm soil separately from the recognizable surface litter. Sites were Bisley at 260 m and Icacos at 640 m. Each forest had three pairs of 20 × 20 m plots. Three to five cores per plot were assayed in April and May 2006. One plot in each pair received ammonium nitrate in two applications each year beginning in 2002, totalling 50 kg N/ha/year. The partner plot served as a control. Control and fertilized means were 0.11 ± 0.03 and 0.09 ± 0.02 at Bisley, and 0.06 ± 0.02 and 0.04 ± 0.02 at Icacos, in nmol acetylene reduced/g dry soil/h (mean ± SE, three plots). Each within-forest pair shares a significance letter. The overall fertilization term across compartments had F = 7 and P &lt; 0.01. Soil moisture predicted higher activity in the log-linear field comparison across the two forests. The mean field water content was 0.85 ± 0.03 g/g dry soil at Bisley and 0.75 ± 0.04 at Icacos (mean ± SE across six plots per forest). Field moisture and soil C:N jointly explained 29% of the variation in soil assay activity (P &lt; 0.05), with moisture accounting for most of the explained variation. The model does not isolate an independent effect of changing C:N. The authors used one mole of nitrogen gas per three moles of acetylene reduced. Potential inputs for control and fertilized plots were 61.8 ± 16.7 and 58.1 ± 11.3 at Bisley, and 37.0 ± 11.9 and 20.2 ± 4.9 at Icacos (µg N/m² ground/h, mean ± SE). The authors measured dry bulk density in each plot and used the 0–10 cm soil stock to scale mass-specific activity to ground area. This calculation assumes the assayed cores represent that soil layer.

## Recommended Actions And Acceptance Checks

### ACT1

Add paired mineral-soil field measurements, the moisture association and the potential areal input estimate for Luquillo.

- Compare the sampled soil compartment, plot replication, units and error estimates against the original Methods and Table 1.
- Check figure-level model results, treatments and the limits of site-specific comparisons in the Results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil.yaml; Native identity and source attestation | supports | The native GOLD path is Environmental &gt; Terrestrial &gt; Soil &gt; Tropical forest &gt; Mineral soil (gold.ecosystem:6015). The paper independently documents the sampled layer in Luquillo forest plots. The record has no specimen count connecting the experimental plots to GOLD. |
| E2 | https://doi.org/10.1007/s10021-009-9290-0; Study Site and Soils and Forest Floor, pp. 1301–1303 | supports | The authors sampled 0–10 cm soil separately from the recognizable surface litter. Sites were Bisley at 260 m and Icacos at 640 m. Each forest had three pairs of 20 × 20 m plots. Three to five cores per plot were assayed in April and May 2006. |
| E3 | https://doi.org/10.1007/s10021-009-9290-0; Study Site, p. 1301 | supports | One plot in each pair received ammonium nitrate in two applications each year beginning in 2002, totalling 50 kg N/ha/year. The partner plot served as a control. |
| E4 | https://doi.org/10.1007/s10021-009-9290-0; Table 1, soil rows and footnote, p. 1306. Effects of Nitrogen Fertilization, p. 1308 | supports | Control and fertilized means were 0.11 ± 0.03 and 0.09 ± 0.02 at Bisley, and 0.06 ± 0.02 and 0.04 ± 0.02 at Icacos, in nmol acetylene reduced/g dry soil/h (mean ± SE, three plots). Each within-forest pair shares a significance letter. The overall fertilization term across compartments had F = 7 and P &lt; 0.01. |
| E5 | https://doi.org/10.1007/s10021-009-9290-0; Figure 2A and Environmental Controls on Nitrogen Fixation, p. 1307 | supports | Soil moisture predicted higher activity in the log-linear field comparison across the two forests. The mean field water content was 0.85 ± 0.03 g/g dry soil at Bisley and 0.75 ± 0.04 at Icacos (mean ± SE across six plots per forest). |
| E6 | https://doi.org/10.1007/s10021-009-9290-0; Environmental Controls on Nitrogen Fixation, p. 1307 | supports | Field moisture and soil C:N jointly explained 29% of the variation in soil assay activity (P &lt; 0.05), with moisture accounting for most of the explained variation. The model does not isolate an independent effect of changing C:N. |
| E7 | https://doi.org/10.1007/s10021-009-9290-0; Biological Nitrogen Fixation field methods and Table 1, soil rows | supports | The authors used one mole of nitrogen gas per three moles of acetylene reduced. Potential inputs for control and fertilized plots were 61.8 ± 16.7 and 58.1 ± 11.3 at Bisley, and 37.0 ± 11.9 and 20.2 ± 4.9 at Icacos (µg N/m² ground/h, mean ± SE). |
| E8 | https://doi.org/10.1007/s10021-009-9290-0; Soils and Forest Floor, pp. 1302–1303, and Table 2 | supports | The authors measured dry bulk density in each plot and used the 0–10 cm soil stock to scale mass-specific activity to ground area. This calculation assumes the assayed cores represent that soil layer. |

## Limits And Additional Notes

- Each forest supplied three control and three fertilized plots. The three to five cores in a plot were subsamples. Treatment means do not establish a significant within-forest contrast when their Table 1 grouping letters overlap.
- Acetylene reduction measures nitrogenase activity. The estimate of nitrogen input uses a theoretical conversion and represents the 0–10 cm layer. Sampling in April and May 2006 provides limited temporal coverage.
- Forest identity includes elevation, vegetation, drainage and soil characteristics. Field moisture was an observed covariate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T083405Z-luquillo-tropical-mineral-soil-nitrogenase
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogen addition, field moisture and mineral-soil nitrogenase activity in
  two Puerto Rican forests
started_at: '2026-12-18T08:31:58.712046Z'
finished_at: '2026-12-18T08:34:05.506599Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the publisher article, compared the plot and assay designs
    with the results, and checked the current owner and its previous soil review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Cusack and colleagues assayed mineral-soil cores from paired control and
  nitrogen-fertilized plots in two Luquillo forests. Mean acetylene reduction was
  lower in fertilized soils at each site. Across field samples, wetter soil had greater
  nitrogenase activity. The authors combined the assay with measured bulk soil stocks
  to estimate a potential nitrogen input per square metre.
source:
  git_revision: 203314f4651cd0086afd3ed6b0f2e1cd9d02a8a0
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/mineral_soil.yaml
    sha256: 8a1684cf3dfff065debc75b97d3e722ce862319c2cca66961e38d6779ddd0ea0
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T175427Z-dinghushan-tropical-mineral-soil-phosphate/review.yaml
    sha256: 9a928383c09de75c993d96194c0577e648d50bd2bbe5c42dd3dc025acea0a5b7
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.6b897bb191
  label: tropical forest mineral soil
  path: data/habitats/terrestrial/mineral_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
scope:
  description: Compare the 0–10 cm mineral soil in the lower Bisley and upper Icacos
    plots. Soil chemistry and projected nitrogen input have distinct units and evidentiary
    roles.
  selection: The native GOLD path is Environmental > Terrestrial > Soil > Tropical
    forest > Mineral soil (gold.ecosystem:6015). The paper independently documents
    the sampled layer in Luquillo forest plots. The record has no specimen count connecting
    the experimental plots to GOLD.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6b897bb191
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path is Environmental > Terrestrial > Soil > Tropical forest
    > Mineral soil (gold.ecosystem:6015). The paper independently documents the sampled
    layer in Luquillo forest plots. The record has no specimen count connecting the
    experimental plots to GOLD.
  snapshot_sha256: 8a1684cf3dfff065debc75b97d3e722ce862319c2cca66961e38d6779ddd0ea0
  accessed_at: '2026-12-18T08:34:05.506599Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Study Site and Soils and Forest Floor, pp. 1301–1303
  summary: The authors sampled 0–10 cm soil separately from the recognizable surface
    litter. Sites were Bisley at 260 m and Icacos at 640 m. Each forest had three
    pairs of 20 × 20 m plots. Three to five cores per plot were assayed in April and
    May 2006.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:34:05.506599Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Study Site, p. 1301
  summary: One plot in each pair received ammonium nitrate in two applications each
    year beginning in 2002, totalling 50 kg N/ha/year. The partner plot served as
    a control.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:34:05.506599Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Table 1, soil rows and footnote, p. 1306. Effects of Nitrogen Fertilization,
    p. 1308
  summary: Control and fertilized means were 0.11 ± 0.03 and 0.09 ± 0.02 at Bisley,
    and 0.06 ± 0.02 and 0.04 ± 0.02 at Icacos, in nmol acetylene reduced/g dry soil/h
    (mean ± SE, three plots). Each within-forest pair shares a significance letter.
    The overall fertilization term across compartments had F = 7 and P < 0.01.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:34:05.506599Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Figure 2A and Environmental Controls on Nitrogen Fixation, p. 1307
  summary: Soil moisture predicted higher activity in the log-linear field comparison
    across the two forests. The mean field water content was 0.85 ± 0.03 g/g dry soil
    at Bisley and 0.75 ± 0.04 at Icacos (mean ± SE across six plots per forest).
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:34:05.506599Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Environmental Controls on Nitrogen Fixation, p. 1307
  summary: Field moisture and soil C:N jointly explained 29% of the variation in soil
    assay activity (P < 0.05), with moisture accounting for most of the explained
    variation. The model does not isolate an independent effect of changing C:N.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:34:05.506599Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Biological Nitrogen Fixation field methods and Table 1, soil rows
  summary: The authors used one mole of nitrogen gas per three moles of acetylene
    reduced. Potential inputs for control and fertilized plots were 61.8 ± 16.7 and
    58.1 ± 11.3 at Bisley, and 37.0 ± 11.9 and 20.2 ± 4.9 at Icacos (µg N/m² ground/h,
    mean ± SE).
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:34:05.506599Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Soils and Forest Floor, pp. 1302–1303, and Table 2
  summary: The authors measured dry bulk density in each plot and used the 0–10 cm
    soil stock to scale mass-specific activity to ground area. This calculation assumes
    the assayed cores represent that soil layer.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:34:05.506599Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dhaka-chip-field-c384/.temp/luquillo-tropical-mineral-soil-nitrogenase/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dhaka-chip-field-c384/.temp/luquillo-tropical-mineral-soil-nitrogenase/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dhaka-chip-field-c384/.temp/luquillo-tropical-mineral-soil-nitrogenase/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Mineral-soil nitrogenase response and potential nitrogen input in Luquillo
  outcome: supported
  summary: The authors sampled 0–10 cm soil separately from the recognizable surface
    litter. Sites were Bisley at 260 m and Icacos at 640 m. Each forest had three
    pairs of 20 × 20 m plots. Three to five cores per plot were assayed in April and
    May 2006. One plot in each pair received ammonium nitrate in two applications
    each year beginning in 2002, totalling 50 kg N/ha/year. The partner plot served
    as a control. Control and fertilized means were 0.11 ± 0.03 and 0.09 ± 0.02 at
    Bisley, and 0.06 ± 0.02 and 0.04 ± 0.02 at Icacos, in nmol acetylene reduced/g
    dry soil/h (mean ± SE, three plots). Each within-forest pair shares a significance
    letter. The overall fertilization term across compartments had F = 7 and P < 0.01.
    Soil moisture predicted higher activity in the log-linear field comparison across
    the two forests. The mean field water content was 0.85 ± 0.03 g/g dry soil at
    Bisley and 0.75 ± 0.04 at Icacos (mean ± SE across six plots per forest). Field
    moisture and soil C:N jointly explained 29% of the variation in soil assay activity
    (P < 0.05), with moisture accounting for most of the explained variation. The
    model does not isolate an independent effect of changing C:N. The authors used
    one mole of nitrogen gas per three moles of acetylene reduced. Potential inputs
    for control and fertilized plots were 61.8 ± 16.7 and 58.1 ± 11.3 at Bisley, and
    37.0 ± 11.9 and 20.2 ± 4.9 at Icacos (µg N/m² ground/h, mean ± SE). The authors
    measured dry bulk density in each plot and used the 0–10 cm soil stock to scale
    mass-specific activity to ground area. This calculation assumes the assayed cores
    represent that soil layer.
  target_ids:
  - habitatmech:GOLD.6b897bb191
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: luquillo-tropical-mineral-soil-nitrogenase
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The mineral soil record lacks the Luquillo surface-soil nitrogenase measurements
  description: The authors sampled 0–10 cm soil separately from the recognizable surface
    litter. Sites were Bisley at 260 m and Icacos at 640 m. Each forest had three
    pairs of 20 × 20 m plots. Three to five cores per plot were assayed in April and
    May 2006. One plot in each pair received ammonium nitrate in two applications
    each year beginning in 2002, totalling 50 kg N/ha/year. The partner plot served
    as a control. Control and fertilized means were 0.11 ± 0.03 and 0.09 ± 0.02 at
    Bisley, and 0.06 ± 0.02 and 0.04 ± 0.02 at Icacos, in nmol acetylene reduced/g
    dry soil/h (mean ± SE, three plots). Each within-forest pair shares a significance
    letter. The overall fertilization term across compartments had F = 7 and P < 0.01.
    Soil moisture predicted higher activity in the log-linear field comparison across
    the two forests. The mean field water content was 0.85 ± 0.03 g/g dry soil at
    Bisley and 0.75 ± 0.04 at Icacos (mean ± SE across six plots per forest). Field
    moisture and soil C:N jointly explained 29% of the variation in soil assay activity
    (P < 0.05), with moisture accounting for most of the explained variation. The
    model does not isolate an independent effect of changing C:N. The authors used
    one mole of nitrogen gas per three moles of acetylene reduced. Potential inputs
    for control and fertilized plots were 61.8 ± 16.7 and 58.1 ± 11.3 at Bisley, and
    37.0 ± 11.9 and 20.2 ± 4.9 at Icacos (µg N/m² ground/h, mean ± SE). The authors
    measured dry bulk density in each plot and used the 0–10 cm soil stock to scale
    mass-specific activity to ground area. This calculation assumes the assayed cores
    represent that soil layer.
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
  target_ids:
  - habitatmech:GOLD.6b897bb191
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add paired mineral-soil field measurements, the moisture association
    and the potential areal input estimate for Luquillo.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare the sampled soil compartment, plot replication, units and error estimates
    against the original Methods and Table 1.
  - Check figure-level model results, treatments and the limits of site-specific comparisons
    in the Results.
  target_ids:
  - habitatmech:GOLD.6b897bb191
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
limitations:
- Each forest supplied three control and three fertilized plots. The three to five
  cores in a plot were subsamples. Treatment means do not establish a significant
  within-forest contrast when their Table 1 grouping letters overlap.
- Acetylene reduction measures nitrogenase activity. The estimate of nitrogen input
  uses a theoretical conversion and represents the 0–10 cm layer. Sampling in April
  and May 2006 provides limited temporal coverage.
- Forest identity includes elevation, vegetation, drainage and soil characteristics.
  Field moisture was an observed covariate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T175427Z-dinghushan-tropical-mineral-soil-phosphate
  relationship: follows_up
```
