# Warming and microbial lipid biomass in Newfoundland boreal forest O horizons

- Review: 20261219T035736Z-newfoundland-organic-horizon-warming-and-microbial-lipids
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T03:56:37.846633Z
- Finished UTC: 2026-12-19T03:57:36.300406Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At day 120, boreal O-horizon soil held at 20 °C had more microbial membrane lipid per unit soil organic carbon than soil held at 15 °C. Warming reduced the fungal-to-bacterial lipid ratio in the litter-containing soils. Fumigation-extractable microbial biomass carbon in the same experiment showed no detectable temperature effect.

## Scope And Provenance

Ziegler et al. sampled the organic horizon in balsam-fir stands at Salmon River and Grand Codroy. They retained the native Oe and Oa material and compared it with the same subhorizons supplemented with conifer litter replacing the Oi layer. These are independent examples of the boreal forest soil O horizon named by GOLD 6027. Extracted phospholipid fatty acids (PLFA) estimate living microbial biomass. Their concentration, their fungal-to-bacterial marker ratio and fumigation-extractable microbial biomass carbon are distinct endpoints. The source-site contrast is observational. Temperature was assigned to laboratory soils. The replacement litter was loblolly pine from another location.

Selection: Ziegler et al. sampled the organic horizon in balsam-fir stands at Salmon River and Grand Codroy. They retained the native Oe and Oa material and compared it with the same subhorizons supplemented with conifer litter replacing the Oi layer. These are independent examples of the boreal forest soil O horizon named by GOLD 6027.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 231fe946ed3126768e541ad8ddd0a6ffe7facbd0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3d33a253af | data/habitats/terrestrial/o_horizon_organic.yaml | generated | boreal forest soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3d33a253af | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3d33a253af | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3d33a253af | The native validation passed. |

## Scientific And Domain Assessments

### Warming and microbial lipid biomass in Newfoundland boreal forest O horizons

evidence: supported. Targets: habitatmech:GOLD.3d33a253af.

Ziegler et al., Sections 2 and 3.1. Researchers collected 18 field samples of the O horizon across two balsam-fir stands, each with three plots and three subplots per plot. They recombined the Oe and Oa organic subhorizons and used separate portions with and without replacement litter. Salmon River was the cooler site and Grand Codroy the warmer site. Ziegler et al., abstract, Section 4.1 and Figure 1a. After incubation, total PLFA was 20–42% higher in material from the warmer Grand Codroy stand than in material from Salmon River. Each plotted mean represents three replicates with standard error. These two source stands provide an observational comparison within the laboratory study. Ziegler et al., abstract, Sections 3.1, 3.2 and 4.1, and Figure 1a. After 120 days, total PLFA was 32–60% higher in the 20 °C treatments than at 15 °C. The authors measured PLFA per gram of soil organic carbon and used the summed lipid concentration to estimate the microbial biomass response. The range describes the experimental temperature contrast across soils. Ziegler et al., Section 4.1 and Figure 1a. At day 120 the authors found no overall difference in total PLFA between Oe and Oa soil alone and the same material with replacement Oi litter. The total is the concentration of all measured phospholipid fatty acids per gram of soil organic carbon. The litter-containing soils did have a higher fungal marker concentration and fungal-to-bacterial lipid ratio. Ziegler et al., Sections 3.2 and 4.1 and Figure 1b. Warming from 15 to 20 °C lowered the day-120 fungal-to-bacterial PLFA ratio in Oe and Oa soils with replacement Oi litter. The numerator is the measured fungal marker 18:2ω6. The denominator sums the bacterial markers. A lower ratio can occur as both sets of markers increase in absolute concentration. Li et al., Sections 2.4 and 3.3. The same incubation included destructive measurements on days 0, 5 and 120. The carbon difference between fumigated and unfumigated extracts showed no significant temperature effect in either the Oe and Oa soils alone or those with replacement litter. Microbial biomass carbon was higher on day 5 than on day 0 or 120. The authors found no difference between days 0 and 120.

## Findings

### F1: Boreal organic soil warming is missing a direct microbial biomass measurement

minor / open / confirmed; issue key: newfoundland-organic-horizon-warming-and-microbial-lipids.

The previous experiments include a bulk soil CO₂ response and solution chemistry. The Newfoundland study measured microbial lipids after a temperature contrast, and a companion analysis tested the response of fumigation-extractable microbial biomass carbon.

## Recommended Actions And Acceptance Checks

### ACT1

Add the O-horizon microbial lipid measurement with the distinct microbial biomass carbon assay.

- Preserve all four previous graphs and the native GOLD attestation.
- Verify total lipid and marker ratio effects, the litter null and the source-site comparison.
- Retain the separate null for measured microbial biomass carbon in the same experiment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.3d33a253af; GOLD 6027, boreal forest O horizon. | supports | Ziegler et al. sampled the organic horizon in balsam-fir stands at Salmon River and Grand Codroy. They retained the native Oe and Oa material and compared it with the same subhorizons supplemented with conifer litter replacing the Oi layer. These are independent examples of the boreal forest soil O horizon named by GOLD 6027. |
| E2 | DOI:10.1016/j.soilbio.2013.01.001; Sections 2, 3.1, 3.2 and 4.1 and Figure 1a–b. | supports | At day 120, boreal O-horizon soil held at 20 °C had more microbial membrane lipid per unit soil organic carbon than soil held at 15 °C. Warming reduced the fungal-to-bacterial lipid ratio in the litter-containing soils. Fumigation-extractable microbial biomass carbon in the same experiment showed no detectable temperature effect. |
| E3 | DOI:10.1029/2011JG001769; Sections 2.2–2.4 and 3.3 of the companion experiment. | supports | Li et al., Sections 2.4 and 3.3. The same incubation included destructive measurements on days 0, 5 and 120. The carbon difference between fumigated and unfumigated extracts showed no significant temperature effect in either the Oe and Oa soils alone or those with replacement litter. Microbial biomass carbon was higher on day 5 than on day 0 or 120. The authors found no difference between days 0 and 120. |
| E4 | DOI:10.1016/j.soilbio.2013.01.001; Abstract and Section 4.1, total PLFA and group ratios. | supports | Ziegler et al., abstract, Sections 3.1, 3.2 and 4.1, and Figure 1a. After 120 days, total PLFA was 32–60% higher in the 20 °C treatments than at 15 °C. The authors measured PLFA per gram of soil organic carbon and used the summed lipid concentration to estimate the microbial biomass response. The range describes the experimental temperature contrast across soils. Ziegler et al., Section 4.1 and Figure 1a. At day 120 the authors found no overall difference in total PLFA between Oe and Oa soil alone and the same material with replacement Oi litter. The total is the concentration of all measured phospholipid fatty acids per gram of soil organic carbon. The litter-containing soils did have a higher fungal marker concentration and fungal-to-bacterial lipid ratio. |
| E5 | reviews/structured/20261218T093254Z-rodalund-organic-horizon-extractable-phosphorus/review.yaml; Earlier Rödålund field soil phosphorus review. | supports | The earlier study focused on fertilization, wood ash and extractable phosphorus. The new incubation directly measured microbial membrane lipids in boreal organic soil. |

## Limits And Additional Notes

- Extracted phospholipid fatty acids (PLFA) estimate living microbial biomass. Their concentration, their fungal-to-bacterial marker ratio and fumigation-extractable microbial biomass carbon are distinct endpoints. The source-site contrast is observational. Temperature was assigned to laboratory soils. The replacement litter was loblolly pine from another location.
- Three field plots at each of two sites supplied organic material from three subplots per plot. Replicated subplot material supplied the reconstituted Oe and Oa composites. The authors assayed separate soil portions kept at 15 or 20 °C. Ziegler et al. present three replicates per plotted mean and standard errors. Li et al. describe additional measurements from the same experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T035736Z-newfoundland-organic-horizon-warming-and-microbial-lipids
kind: record
repository: CultureBotAI/HabitatMech
title: Warming and microbial lipid biomass in Newfoundland boreal forest O horizons
started_at: '2026-12-19T03:56:37.846633Z'
finished_at: '2026-12-19T03:57:36.300406Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The primary experimental results and source-compartment identity
    were checked independently. A second reader checked the total-lipid magnitude
    reported in the Ziegler primary study. The companion paper identifies the extraction-based
    carbon endpoint in the same experiment.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At day 120, boreal O-horizon soil held at 20 °C had more microbial membrane
  lipid per unit soil organic carbon than soil held at 15 °C. Warming reduced the
  fungal-to-bacterial lipid ratio in the litter-containing soils. Fumigation-extractable
  microbial biomass carbon in the same experiment showed no detectable temperature
  effect.
source:
  git_revision: 231fe946ed3126768e541ad8ddd0a6ffe7facbd0
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/o_horizon_organic.yaml
    sha256: e91b537d7eefd2f4d2e4f49d2d65acc3b94aab194c44b74cae357598ae05d36c
    role: target
  - path: reviews/structured/20261218T093254Z-rodalund-organic-horizon-extractable-phosphorus/review.yaml
    sha256: ed3c030f7e7ca930f07317ffcb663fc38a5b90a6230edc5bc8994be506dcb8d5
    role: context
targets:
- target_id: habitatmech:GOLD.3d33a253af
  label: boreal forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic.yaml
    role: Authoritative study graph
scope:
  description: Ziegler et al. sampled the organic horizon in balsam-fir stands at
    Salmon River and Grand Codroy. They retained the native Oe and Oa material and
    compared it with the same subhorizons supplemented with conifer litter replacing
    the Oi layer. These are independent examples of the boreal forest soil O horizon
    named by GOLD 6027. Extracted phospholipid fatty acids (PLFA) estimate living
    microbial biomass. Their concentration, their fungal-to-bacterial marker ratio
    and fumigation-extractable microbial biomass carbon are distinct endpoints. The
    source-site contrast is observational. Temperature was assigned to laboratory
    soils. The replacement litter was loblolly pine from another location.
  selection: Ziegler et al. sampled the organic horizon in balsam-fir stands at Salmon
    River and Grand Codroy. They retained the native Oe and Oa material and compared
    it with the same subhorizons supplemented with conifer litter replacing the Oi
    layer. These are independent examples of the boreal forest soil O horizon named
    by GOLD 6027.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3d33a253af
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.3d33a253af
  locator: GOLD 6027, boreal forest O horizon.
  summary: Ziegler et al. sampled the organic horizon in balsam-fir stands at Salmon
    River and Grand Codroy. They retained the native Oe and Oa material and compared
    it with the same subhorizons supplemented with conifer litter replacing the Oi
    layer. These are independent examples of the boreal forest soil O horizon named
    by GOLD 6027.
  snapshot_sha256: e91b537d7eefd2f4d2e4f49d2d65acc3b94aab194c44b74cae357598ae05d36c
  accessed_at: '2026-12-19T03:57:36.300406Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2013.01.001
  locator: Sections 2, 3.1, 3.2 and 4.1 and Figure 1a–b.
  summary: At day 120, boreal O-horizon soil held at 20 °C had more microbial membrane
    lipid per unit soil organic carbon than soil held at 15 °C. Warming reduced the
    fungal-to-bacterial lipid ratio in the litter-containing soils. Fumigation-extractable
    microbial biomass carbon in the same experiment showed no detectable temperature
    effect.
  snapshot_sha256: 865e78f5b69b4618f57cddbd11f45e66dff2f2162926bc6a7b1e2381192a18e4
  accessed_at: '2026-12-19T03:57:36.300406Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1029/2011JG001769
  locator: Sections 2.2–2.4 and 3.3 of the companion experiment.
  summary: Li et al., Sections 2.4 and 3.3. The same incubation included destructive
    measurements on days 0, 5 and 120. The carbon difference between fumigated and
    unfumigated extracts showed no significant temperature effect in either the Oe
    and Oa soils alone or those with replacement litter. Microbial biomass carbon
    was higher on day 5 than on day 0 or 120. The authors found no difference between
    days 0 and 120.
  snapshot_sha256: 47214f3b61181861b362eaeb64a9e8d5cacc6e6a3c7ee3464730b9f918b89fa8
  accessed_at: '2026-12-19T03:57:36.300406Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2013.01.001
  locator: Abstract and Section 4.1, total PLFA and group ratios.
  summary: Ziegler et al., abstract, Sections 3.1, 3.2 and 4.1, and Figure 1a. After
    120 days, total PLFA was 32–60% higher in the 20 °C treatments than at 15 °C.
    The authors measured PLFA per gram of soil organic carbon and used the summed
    lipid concentration to estimate the microbial biomass response. The range describes
    the experimental temperature contrast across soils. Ziegler et al., Section 4.1
    and Figure 1a. At day 120 the authors found no overall difference in total PLFA
    between Oe and Oa soil alone and the same material with replacement Oi litter.
    The total is the concentration of all measured phospholipid fatty acids per gram
    of soil organic carbon. The litter-containing soils did have a higher fungal marker
    concentration and fungal-to-bacterial lipid ratio.
  snapshot_sha256: 9eecf7351e8e1c42951178b805c2462b5a384015075fcf89660e4723b9db6415
  accessed_at: '2026-12-19T03:57:36.300406Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261218T093254Z-rodalund-organic-horizon-extractable-phosphorus/review.yaml
  locator: Earlier Rödålund field soil phosphorus review.
  summary: The earlier study focused on fertilization, wood ash and extractable phosphorus.
    The new incubation directly measured microbial membrane lipids in boreal organic
    soil.
  snapshot_sha256: ed3c030f7e7ca930f07317ffcb663fc38a5b90a6230edc5bc8994be506dcb8d5
  accessed_at: '2026-12-19T03:57:36.300406Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/o_horizon_organic.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d33a253af
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/newfoundland-organic-horizon-warming-and-microbial-lipids/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d33a253af
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/newfoundland-organic-horizon-warming-and-microbial-lipids/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/newfoundland-organic-horizon-warming-and-microbial-lipids/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d33a253af
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Warming and microbial lipid biomass in Newfoundland boreal forest O horizons
  outcome: supported
  summary: Ziegler et al., Sections 2 and 3.1. Researchers collected 18 field samples
    of the O horizon across two balsam-fir stands, each with three plots and three
    subplots per plot. They recombined the Oe and Oa organic subhorizons and used
    separate portions with and without replacement litter. Salmon River was the cooler
    site and Grand Codroy the warmer site. Ziegler et al., abstract, Section 4.1 and
    Figure 1a. After incubation, total PLFA was 20–42% higher in material from the
    warmer Grand Codroy stand than in material from Salmon River. Each plotted mean
    represents three replicates with standard error. These two source stands provide
    an observational comparison within the laboratory study. Ziegler et al., abstract,
    Sections 3.1, 3.2 and 4.1, and Figure 1a. After 120 days, total PLFA was 32–60%
    higher in the 20 °C treatments than at 15 °C. The authors measured PLFA per gram
    of soil organic carbon and used the summed lipid concentration to estimate the
    microbial biomass response. The range describes the experimental temperature contrast
    across soils. Ziegler et al., Section 4.1 and Figure 1a. At day 120 the authors
    found no overall difference in total PLFA between Oe and Oa soil alone and the
    same material with replacement Oi litter. The total is the concentration of all
    measured phospholipid fatty acids per gram of soil organic carbon. The litter-containing
    soils did have a higher fungal marker concentration and fungal-to-bacterial lipid
    ratio. Ziegler et al., Sections 3.2 and 4.1 and Figure 1b. Warming from 15 to
    20 °C lowered the day-120 fungal-to-bacterial PLFA ratio in Oe and Oa soils with
    replacement Oi litter. The numerator is the measured fungal marker 18:2ω6. The
    denominator sums the bacterial markers. A lower ratio can occur as both sets of
    markers increase in absolute concentration. Li et al., Sections 2.4 and 3.3. The
    same incubation included destructive measurements on days 0, 5 and 120. The carbon
    difference between fumigated and unfumigated extracts showed no significant temperature
    effect in either the Oe and Oa soils alone or those with replacement litter. Microbial
    biomass carbon was higher on day 5 than on day 0 or 120. The authors found no
    difference between days 0 and 120.
  target_ids:
  - habitatmech:GOLD.3d33a253af
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: newfoundland-organic-horizon-warming-and-microbial-lipids
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Boreal organic soil warming is missing a direct microbial biomass measurement
  description: The previous experiments include a bulk soil CO₂ response and solution
    chemistry. The Newfoundland study measured microbial lipids after a temperature
    contrast, and a companion analysis tested the response of fumigation-extractable
    microbial biomass carbon.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.3d33a253af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the O-horizon microbial lipid measurement with the distinct microbial
    biomass carbon assay.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all four previous graphs and the native GOLD attestation.
  - Verify total lipid and marker ratio effects, the litter null and the source-site
    comparison.
  - Retain the separate null for measured microbial biomass carbon in the same experiment.
  target_ids:
  - habitatmech:GOLD.3d33a253af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic.yaml
    role: Authoritative study graph
limitations:
- Extracted phospholipid fatty acids (PLFA) estimate living microbial biomass. Their
  concentration, their fungal-to-bacterial marker ratio and fumigation-extractable
  microbial biomass carbon are distinct endpoints. The source-site contrast is observational.
  Temperature was assigned to laboratory soils. The replacement litter was loblolly
  pine from another location.
- Three field plots at each of two sites supplied organic material from three subplots
  per plot. Replicated subplot material supplied the reconstituted Oe and Oa composites.
  The authors assayed separate soil portions kept at 15 or 20 °C. Ziegler et al. present
  three replicates per plotted mean and standard errors. Li et al. describe additional
  measurements from the same experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T093254Z-rodalund-organic-horizon-extractable-phosphorus
  relationship: The previous study concerns fertilization, wood ash and organic-horizon
    phosphorus at Rödålund. These separate sites concern temperature and microbial
    measurements in reconstituted boreal forest organic soil.
```
