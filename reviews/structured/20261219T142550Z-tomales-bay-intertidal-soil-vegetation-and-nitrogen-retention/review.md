# Vegetation treatments and incubation atmosphere affected nitrogen cycling in Tomales Bay high-marsh soil

- Review: 20261219T142550Z-tomales-bay-intertidal-soil-vegetation-and-nitrogen-retention
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T14:23:53.187736Z
- Finished UTC: 2026-12-19T14:25:50.473202Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil from the two monocultures held more nitrate than unthinned controls. In incubated control soil, nitrogen mineralization and nitrate reduction to ammonium were greater under air. Microbial ammonium and nitrate uptake showed no detectable headspace response.

## Scope And Provenance

One high-marsh site, eight randomized field blocks, and short-term assays of the upper 10 cm of soil.

Selection: Tidal inundation of the high-marsh clay loam at Tomales Bay matches the intertidal soil record. GOLD classifies 50 organisms under the native soil path independently of these field plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 83031b1d27aac39ba01dada9d97a6cf5667cb62c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.38f7a3c934 | data/habitats/terrestrial/intertidal_zone__37facab6.yaml | generated | intertidal zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.38f7a3c934 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.38f7a3c934 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.38f7a3c934 | The native validation passed. |

## Scientific And Domain Assessments

### Field vegetation, assay atmosphere and soil nitrogen cycling

evidence: supported. Targets: habitatmech:GOLD.38f7a3c934.

At Tomales Bay, high spring tides flood the high-marsh clay loam. Yang and colleagues randomly assigned a six-species control, a thinned six-species treatment, a saltgrass monoculture and a forb monoculture to four plots in each of eight blocks. In July 2005, after one year, they sampled the upper 10 cm of soil from all 32 plots. Each unthinned control plot supplied mixed soil to paired sets of short incubations under ambient air and nitrogen gas. Each headspace received separate ¹⁵N-ammonium and ¹⁵N-nitrate soil subsamples. Roots and coarse litter were removed. The eight plot samples supplied the biological replication for the headspace comparison. In soil from unthinned controls, potential gross nitrogen mineralization averaged 50.4 ± 5.7 under air and 23.6 ± 3.4 under nitrogen gas (µg N per g soil per day, mean ± SE, P = 0.001). The isotope estimate subtracts dissimilatory nitrate reduction to ammonium from gross ammonium production. In soil from unthinned controls, dissimilatory nitrate reduction to ammonium averaged 0.59 ± 0.12 under air and 0.22 ± 0.05 under nitrogen gas (µg N per g soil per day, mean ± SE, P = 0.005). The authors followed ¹⁵N from nitrate into ammonium and accounted for ammonium turnover. Microbial ammonium uptake in unthinned control soil averaged 4.4 ± 0.6 under air and 4.5 ± 0.6 under nitrogen gas (µg N per g soil per day, mean ± SE). Nitrate uptake in the same order was 4.2 ± 0.7 and 3.1 ± 0.3 in the same units. Neither form of uptake differed significantly by headspace. After one year, nitrate-N in soil from control, thinned, grass and forb plots averaged 0.10 ± 0.02, 0.13 ± 0.02, 0.27 ± 0.05 and 0.31 ± 0.05 µg N/g, respectively (mean ± SE, treatment P = 0.02). Both monocultures exceeded the control. The thinned plots shared a comparison letter with every group. Table 2 lists 32 determinations per treatment from eight plots. Table 2 gives soil microbial biomass N of 1.73 ± 0.08, 1.92 ± 0.08, 1.87 ± 0.08 and 1.68 ± 0.07 µg N/g in the control, thinned, grass and forb treatments, respectively (mean ± SE). The authors detected no plant-treatment difference. The 32 determinations per treatment include subsamples from eight plots. Under a nitrogen headspace, field vegetation affected potential gross nitrification (F₃,₂₁ = 4.275, P = 0.02). Figure 7B assigns group A to controls and B to both monocultures. Thinned soil shares A and B, although the Results describe the control as lower than all three other treatments. The four field treatments showed no significant nitrification difference under air. Figure 7B reports eight plot samples per treatment. In both headspaces, the study detected no effect of field vegetation treatment on potential gross nitrogen mineralization, dissimilatory nitrate reduction to ammonium, or microbial nitrate uptake in the sampled soils. Figure 7A, C and D show the eight-plot means and their standard errors.

## Findings

### F1: The intertidal soil graphs lack the measured Tomales Bay nitrogen transformations

minor / open / confirmed; issue key: tomales-bay-intertidal-soil-vegetation-and-nitrogen-retention.

Existing studies address glucose fate, burrow-wall oxygen and soil transplantation. The Tomales Bay randomized plots and tracer incubations support distinct microbial nitrogen outcomes in intertidal soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field soil nitrate and biomass comparisons and the headspace-dependent nitrogen transformations in soil from the same plots.

- Verify the intertidal soil origin, field depth, eight blocks and nested laboratory samples.
- Check the air and nitrogen gas means and limitations in Figure 2.
- Compare Table 2 and Figure 7, retaining the biomass null and the separate nitrification comparisons.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/intertidal_zone__37facab6.yaml; Native identity and source attestation | supports | Tidal inundation of the high-marsh clay loam at Tomales Bay matches the intertidal soil record. GOLD classifies 50 organisms under the native soil path independently of these field plots. |
| E2 | https://doi.org/10.1890/ES14-00179.1; Study site and experimental design, Figure 1 | supports | At Tomales Bay, high spring tides flood the high-marsh clay loam. Yang and colleagues randomly assigned a six-species control, a thinned six-species treatment, a saltgrass monoculture and a forb monoculture to four plots in each of eight blocks. In July 2005, after one year, they sampled the upper 10 cm of soil from all 32 plots. |
| E3 | https://doi.org/10.1890/ES14-00179.1; Methods, field sampling and comparison of incubation headspaces | supports | Each unthinned control plot supplied mixed soil to paired sets of short incubations under ambient air and nitrogen gas. Each headspace received separate ¹⁵N-ammonium and ¹⁵N-nitrate soil subsamples. Roots and coarse litter were removed. The eight plot samples supplied the biological replication for the headspace comparison. |
| E4 | https://doi.org/10.1890/ES14-00179.1; Figure 2 and Results, gross mineralization | supports | In soil from unthinned controls, potential gross nitrogen mineralization averaged 50.4 ± 5.7 under air and 23.6 ± 3.4 under nitrogen gas (µg N per g soil per day, mean ± SE, P = 0.001). The isotope estimate subtracts dissimilatory nitrate reduction to ammonium from gross ammonium production. |
| E5 | https://doi.org/10.1890/ES14-00179.1; Figure 2 and Results, dissimilatory nitrate reduction | supports | In soil from unthinned controls, dissimilatory nitrate reduction to ammonium averaged 0.59 ± 0.12 under air and 0.22 ± 0.05 under nitrogen gas (µg N per g soil per day, mean ± SE, P = 0.005). The authors followed ¹⁵N from nitrate into ammonium and accounted for ammonium turnover. |
| E6 | https://doi.org/10.1890/ES14-00179.1; Figure 2 and redox-effects discussion, microbial N uptake | supports | Microbial ammonium uptake in unthinned control soil averaged 4.4 ± 0.6 under air and 4.5 ± 0.6 under nitrogen gas (µg N per g soil per day, mean ± SE). Nitrate uptake in the same order was 4.2 ± 0.7 and 3.1 ± 0.3 in the same units. Neither form of uptake differed significantly by headspace. |
| E7 | https://doi.org/10.1890/ES14-00179.1; Table 2, nitrate-N concentrations and letters | supports | After one year, nitrate-N in soil from control, thinned, grass and forb plots averaged 0.10 ± 0.02, 0.13 ± 0.02, 0.27 ± 0.05 and 0.31 ± 0.05 µg N/g, respectively (mean ± SE, treatment P = 0.02). Both monocultures exceeded the control. The thinned plots shared a comparison letter with every group. Table 2 lists 32 determinations per treatment from eight plots. |
| E8 | https://doi.org/10.1890/ES14-00179.1; Table 2 and Results, microbial biomass N | supports | Table 2 gives soil microbial biomass N of 1.73 ± 0.08, 1.92 ± 0.08, 1.87 ± 0.08 and 1.68 ± 0.07 µg N/g in the control, thinned, grass and forb treatments, respectively (mean ± SE). The authors detected no plant-treatment difference. The 32 determinations per treatment include subsamples from eight plots. |
| E9 | https://doi.org/10.1890/ES14-00179.1; Figure 7B and Results, plant community effects | supports | Under a nitrogen headspace, field vegetation affected potential gross nitrification (F₃,₂₁ = 4.275, P = 0.02). Figure 7B assigns group A to controls and B to both monocultures. Thinned soil shares A and B, although the Results describe the control as lower than all three other treatments. The four field treatments showed no significant nitrification difference under air. Figure 7B reports eight plot samples per treatment. |
| E10 | https://doi.org/10.1890/ES14-00179.1; Figure 7A, C, D and Results, plant community effects | supports | In both headspaces, the study detected no effect of field vegetation treatment on potential gross nitrogen mineralization, dissimilatory nitrate reduction to ammonium, or microbial nitrate uptake in the sampled soils. Figure 7A, C and D show the eight-plot means and their standard errors. |

## Limits And Additional Notes

- One high marsh at Tomales Bay supplied eight randomized blocks. Soil portions assigned to tracer and headspace treatments are subsamples of those plots.
- Nitrogen transformations were measured as short-term potentials in disturbed soil. Field inundation, annual nitrogen retention and tidal export were not measured by the incubations.
- Species composition and plant biomass changed together in the monocultures. The thinned treatment retained six species. Separate within-headspace plant contrasts do not establish an interaction.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T142550Z-tomales-bay-intertidal-soil-vegetation-and-nitrogen-retention
kind: record
repository: CultureBotAI/HabitatMech
title: Vegetation treatments and incubation atmosphere affected nitrogen cycling in
  Tomales Bay high-marsh soil
started_at: '2026-12-19T14:23:53.187736Z'
finished_at: '2026-12-19T14:25:50.473202Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the original field layout with the sampled soil,
    the headspace and tracer denominators, and the separate treatment tests in Table
    2 and Figures 2 and 7.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil from the two monocultures held more nitrate than unthinned controls.
  In incubated control soil, nitrogen mineralization and nitrate reduction to ammonium
  were greater under air. Microbial ammonium and nitrate uptake showed no detectable
  headspace response.
source:
  git_revision: 83031b1d27aac39ba01dada9d97a6cf5667cb62c
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/intertidal_zone__37facab6.yaml
    sha256: fe8b549a57ed4460cc5efb0e7d1f079269166247f1a68a44a8d7e1a114498271
    role: target
  - path: reviews/structured/20261217T174705Z-cumberland-taskinas-intertidal-soil-transplants/review.yaml
    sha256: ae5ed7d20359a7b6e47891ce3b184147dc09c92ad1137b6a5e469b92225844c7
    role: context
targets:
- target_id: habitatmech:GOLD.38f7a3c934
  label: intertidal zone soil
  path: data/habitats/terrestrial/intertidal_zone__37facab6.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Authoritative study graph
scope:
  description: One high-marsh site, eight randomized field blocks, and short-term
    assays of the upper 10 cm of soil.
  selection: Tidal inundation of the high-marsh clay loam at Tomales Bay matches the
    intertidal soil record. GOLD classifies 50 organisms under the native soil path
    independently of these field plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.38f7a3c934
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/intertidal_zone__37facab6.yaml
  locator: Native identity and source attestation
  summary: Tidal inundation of the high-marsh clay loam at Tomales Bay matches the
    intertidal soil record. GOLD classifies 50 organisms under the native soil path
    independently of these field plots.
  snapshot_sha256: fe8b549a57ed4460cc5efb0e7d1f079269166247f1a68a44a8d7e1a114498271
  accessed_at: '2026-12-19T14:25:50.473202Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1890/ES14-00179.1
  locator: Study site and experimental design, Figure 1
  summary: At Tomales Bay, high spring tides flood the high-marsh clay loam. Yang
    and colleagues randomly assigned a six-species control, a thinned six-species
    treatment, a saltgrass monoculture and a forb monoculture to four plots in each
    of eight blocks. In July 2005, after one year, they sampled the upper 10 cm of
    soil from all 32 plots.
  snapshot_sha256: 901bae862ebad8da8d4f58107d1f5bb44480e162067422463bc84cd53d4a450e
  accessed_at: '2026-12-19T14:25:50.473202Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1890/ES14-00179.1
  locator: Methods, field sampling and comparison of incubation headspaces
  summary: Each unthinned control plot supplied mixed soil to paired sets of short
    incubations under ambient air and nitrogen gas. Each headspace received separate
    ¹⁵N-ammonium and ¹⁵N-nitrate soil subsamples. Roots and coarse litter were removed.
    The eight plot samples supplied the biological replication for the headspace comparison.
  snapshot_sha256: 901bae862ebad8da8d4f58107d1f5bb44480e162067422463bc84cd53d4a450e
  accessed_at: '2026-12-19T14:25:50.473202Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1890/ES14-00179.1
  locator: Figure 2 and Results, gross mineralization
  summary: In soil from unthinned controls, potential gross nitrogen mineralization
    averaged 50.4 ± 5.7 under air and 23.6 ± 3.4 under nitrogen gas (µg N per g soil
    per day, mean ± SE, P = 0.001). The isotope estimate subtracts dissimilatory nitrate
    reduction to ammonium from gross ammonium production.
  snapshot_sha256: 901bae862ebad8da8d4f58107d1f5bb44480e162067422463bc84cd53d4a450e
  accessed_at: '2026-12-19T14:25:50.473202Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1890/ES14-00179.1
  locator: Figure 2 and Results, dissimilatory nitrate reduction
  summary: In soil from unthinned controls, dissimilatory nitrate reduction to ammonium
    averaged 0.59 ± 0.12 under air and 0.22 ± 0.05 under nitrogen gas (µg N per g
    soil per day, mean ± SE, P = 0.005). The authors followed ¹⁵N from nitrate into
    ammonium and accounted for ammonium turnover.
  snapshot_sha256: 901bae862ebad8da8d4f58107d1f5bb44480e162067422463bc84cd53d4a450e
  accessed_at: '2026-12-19T14:25:50.473202Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1890/ES14-00179.1
  locator: Figure 2 and redox-effects discussion, microbial N uptake
  summary: Microbial ammonium uptake in unthinned control soil averaged 4.4 ± 0.6
    under air and 4.5 ± 0.6 under nitrogen gas (µg N per g soil per day, mean ± SE).
    Nitrate uptake in the same order was 4.2 ± 0.7 and 3.1 ± 0.3 in the same units.
    Neither form of uptake differed significantly by headspace.
  snapshot_sha256: 901bae862ebad8da8d4f58107d1f5bb44480e162067422463bc84cd53d4a450e
  accessed_at: '2026-12-19T14:25:50.473202Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1890/ES14-00179.1
  locator: Table 2, nitrate-N concentrations and letters
  summary: After one year, nitrate-N in soil from control, thinned, grass and forb
    plots averaged 0.10 ± 0.02, 0.13 ± 0.02, 0.27 ± 0.05 and 0.31 ± 0.05 µg N/g, respectively
    (mean ± SE, treatment P = 0.02). Both monocultures exceeded the control. The thinned
    plots shared a comparison letter with every group. Table 2 lists 32 determinations
    per treatment from eight plots.
  snapshot_sha256: 901bae862ebad8da8d4f58107d1f5bb44480e162067422463bc84cd53d4a450e
  accessed_at: '2026-12-19T14:25:50.473202Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1890/ES14-00179.1
  locator: Table 2 and Results, microbial biomass N
  summary: Table 2 gives soil microbial biomass N of 1.73 ± 0.08, 1.92 ± 0.08, 1.87
    ± 0.08 and 1.68 ± 0.07 µg N/g in the control, thinned, grass and forb treatments,
    respectively (mean ± SE). The authors detected no plant-treatment difference.
    The 32 determinations per treatment include subsamples from eight plots.
  snapshot_sha256: 901bae862ebad8da8d4f58107d1f5bb44480e162067422463bc84cd53d4a450e
  accessed_at: '2026-12-19T14:25:50.473202Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.1890/ES14-00179.1
  locator: Figure 7B and Results, plant community effects
  summary: Under a nitrogen headspace, field vegetation affected potential gross nitrification
    (F₃,₂₁ = 4.275, P = 0.02). Figure 7B assigns group A to controls and B to both
    monocultures. Thinned soil shares A and B, although the Results describe the control
    as lower than all three other treatments. The four field treatments showed no
    significant nitrification difference under air. Figure 7B reports eight plot samples
    per treatment.
  snapshot_sha256: 901bae862ebad8da8d4f58107d1f5bb44480e162067422463bc84cd53d4a450e
  accessed_at: '2026-12-19T14:25:50.473202Z'
  support: supports
- evidence_id: E10
  kind: primary_source
  reference: https://doi.org/10.1890/ES14-00179.1
  locator: Figure 7A, C, D and Results, plant community effects
  summary: In both headspaces, the study detected no effect of field vegetation treatment
    on potential gross nitrogen mineralization, dissimilatory nitrate reduction to
    ammonium, or microbial nitrate uptake in the sampled soils. Figure 7A, C and D
    show the eight-plot means and their standard errors.
  snapshot_sha256: 901bae862ebad8da8d4f58107d1f5bb44480e162067422463bc84cd53d4a450e
  accessed_at: '2026-12-19T14:25:50.473202Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/intertidal_zone__37facab6.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/tomales-bay-intertidal-soil-vegetation-and-nitrogen-retention/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/tomales-bay-intertidal-soil-vegetation-and-nitrogen-retention/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/tomales-bay-intertidal-soil-vegetation-and-nitrogen-retention/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field vegetation, assay atmosphere and soil nitrogen cycling
  outcome: supported
  summary: At Tomales Bay, high spring tides flood the high-marsh clay loam. Yang
    and colleagues randomly assigned a six-species control, a thinned six-species
    treatment, a saltgrass monoculture and a forb monoculture to four plots in each
    of eight blocks. In July 2005, after one year, they sampled the upper 10 cm of
    soil from all 32 plots. Each unthinned control plot supplied mixed soil to paired
    sets of short incubations under ambient air and nitrogen gas. Each headspace received
    separate ¹⁵N-ammonium and ¹⁵N-nitrate soil subsamples. Roots and coarse litter
    were removed. The eight plot samples supplied the biological replication for the
    headspace comparison. In soil from unthinned controls, potential gross nitrogen
    mineralization averaged 50.4 ± 5.7 under air and 23.6 ± 3.4 under nitrogen gas
    (µg N per g soil per day, mean ± SE, P = 0.001). The isotope estimate subtracts
    dissimilatory nitrate reduction to ammonium from gross ammonium production. In
    soil from unthinned controls, dissimilatory nitrate reduction to ammonium averaged
    0.59 ± 0.12 under air and 0.22 ± 0.05 under nitrogen gas (µg N per g soil per
    day, mean ± SE, P = 0.005). The authors followed ¹⁵N from nitrate into ammonium
    and accounted for ammonium turnover. Microbial ammonium uptake in unthinned control
    soil averaged 4.4 ± 0.6 under air and 4.5 ± 0.6 under nitrogen gas (µg N per g
    soil per day, mean ± SE). Nitrate uptake in the same order was 4.2 ± 0.7 and 3.1
    ± 0.3 in the same units. Neither form of uptake differed significantly by headspace.
    After one year, nitrate-N in soil from control, thinned, grass and forb plots
    averaged 0.10 ± 0.02, 0.13 ± 0.02, 0.27 ± 0.05 and 0.31 ± 0.05 µg N/g, respectively
    (mean ± SE, treatment P = 0.02). Both monocultures exceeded the control. The thinned
    plots shared a comparison letter with every group. Table 2 lists 32 determinations
    per treatment from eight plots. Table 2 gives soil microbial biomass N of 1.73
    ± 0.08, 1.92 ± 0.08, 1.87 ± 0.08 and 1.68 ± 0.07 µg N/g in the control, thinned,
    grass and forb treatments, respectively (mean ± SE). The authors detected no plant-treatment
    difference. The 32 determinations per treatment include subsamples from eight
    plots. Under a nitrogen headspace, field vegetation affected potential gross nitrification
    (F₃,₂₁ = 4.275, P = 0.02). Figure 7B assigns group A to controls and B to both
    monocultures. Thinned soil shares A and B, although the Results describe the control
    as lower than all three other treatments. The four field treatments showed no
    significant nitrification difference under air. Figure 7B reports eight plot samples
    per treatment. In both headspaces, the study detected no effect of field vegetation
    treatment on potential gross nitrogen mineralization, dissimilatory nitrate reduction
    to ammonium, or microbial nitrate uptake in the sampled soils. Figure 7A, C and
    D show the eight-plot means and their standard errors.
  target_ids:
  - habitatmech:GOLD.38f7a3c934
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
  - E10
findings:
- finding_id: F1
  issue_key: tomales-bay-intertidal-soil-vegetation-and-nitrogen-retention
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The intertidal soil graphs lack the measured Tomales Bay nitrogen transformations
  description: Existing studies address glucose fate, burrow-wall oxygen and soil
    transplantation. The Tomales Bay randomized plots and tracer incubations support
    distinct microbial nitrogen outcomes in intertidal soil.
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
  - E10
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field soil nitrate and biomass comparisons and the headspace-dependent
    nitrogen transformations in soil from the same plots.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the intertidal soil origin, field depth, eight blocks and nested laboratory
    samples.
  - Check the air and nitrogen gas means and limitations in Figure 2.
  - Compare Table 2 and Figure 7, retaining the biomass null and the separate nitrification
    comparisons.
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Authoritative study graph
limitations:
- One high marsh at Tomales Bay supplied eight randomized blocks. Soil portions assigned
  to tracer and headspace treatments are subsamples of those plots.
- Nitrogen transformations were measured as short-term potentials in disturbed soil.
  Field inundation, annual nitrogen retention and tidal export were not measured by
  the incubations.
- Species composition and plant biomass changed together in the monocultures. The
  thinned treatment retained six species. Separate within-headspace plant contrasts
  do not establish an interaction.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T174705Z-cumberland-taskinas-intertidal-soil-transplants
  relationship: The preceding intertidal soil review documents the Cumberland and
    Taskinas transplant experiments.
```
