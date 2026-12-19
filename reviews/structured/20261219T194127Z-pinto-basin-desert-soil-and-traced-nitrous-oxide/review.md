# Pinto Basin desert-soil flux and gas isotope composition in eight matched soil samples

- Review: 20261219T194127Z-pinto-basin-desert-soil-and-traced-nitrous-oxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T19:40:07.478327Z
- Finished UTC: 2026-12-19T19:41:27.044045Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The paired site-D soil experiment records time-specific nitrous oxide flux and isotope composition in emitted gas. The archive resolves a small discrepancy with the article’s early control isotope mean and shows that assay date and treatment were aligned.

## Scope And Provenance

The July 2022 paired site-D desert-soil gas observations. The measurement times and mass basis come from the primary deposit.

Selection: The two native GOLD desert-soil path attestations are independent of the Pinto Basin study. The sampled gravelly sand is an explicitly identified example of this soil material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 808899cf9fd12c81693c6027f472ffc40632d396.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2cd238930 | data/habitats/terrestrial/desert__f8795d72.yaml | generated | desert soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |

## Scientific And Domain Assessments

### What did the deposited gas measurements show in paired soil portions?

evidence: concern. Targets: habitatmech:GOLD.e2cd238930.

Pinto Basin site D supplied 0–10 cm gravelly sand from beneath eight creosote shrubs. Two portions from each soil formed an ambient-air and a chloroform-treated pair. Both groups received water with nitrogen-15-labelled nitrate. The archive identifies the laboratory instrument readings as July 2022. The article mentions 2020 for the site-D soils and lists the assay under 2021 in Table 2. At 6,813–6,824 seconds after wetting (about 114 minutes), mean N₂O-N flux was 4.79 × 10⁻⁵ in controls and 1.40 × 10⁻⁵ µg N g⁻¹ dry soil s⁻¹ in pretreated soil (eight jars each). These are individual-visit rates. The paper’s 59% reduction and paired test apply to cumulative emissions. Integrating the available signed flux readings for each jar from its first post-wetting reading to its last, using trapezoids, gives 0.617 and 0.224 µg N g⁻¹ dry soil for control and treated means (63.7% lower, paired t₇=3.97). This reconstruction spans slightly different observed intervals per jar. It retains negative fluxes and does not extrapolate to wetting. The publication does not give its complete integration rule. The archive reports δ¹⁵N of emitted N₂O in per mil. At 1,353 seconds after wetting, the eight controls averaged 2,627‰ (SD 1,550). At 1,361–1,364 seconds the eight treated jars averaged 2,287‰ (SD 800). These means use one observation per jar. The paper prints 2,614 ± 1,553‰ for controls and 2,287 ± 800‰ for treated soils within 25 minutes. Figure 4 uses SE for its plotted series. The instrument measured the controls on July 13 and 14, 2022, and the treated jars on July 15 and 26. Run date and treatment therefore vary together. The desert landform, desert-sand and desert-area graphs cite these same eight pairs. These placements, the field dose comparisons and the natural-abundance laboratory series supply no additional replicates to Figure 4.

## Findings

### F1: Deposited paired-soil observations resolve gas units, run dates and an isotope discrepancy

minor / open / confirmed; issue key: pinto-basin-desert-soil-and-traced-nitrous-oxide.

The paired site-D soil experiment records time-specific nitrous oxide flux and isotope composition in emitted gas. The archive resolves a small discrepancy with the article’s early control isotope mean and shows that assay date and treatment were aligned.

## Recommended Actions And Acceptance Checks

### ACT1

Refine two existing tracer graph edges with archived measurements and the run-date limitation.

- Retain the two GOLD source attestations, prior history and four other soil graphs.
- Keep the cumulative test separate from flux and isotope readings at individual times.
- Identify the sampling interval and other owners that reuse this study.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/desert__f8795d72.yaml; desert_soil_krichels2023_fumigation_and_nitrate_tracer | supports | The desert landform, desert-sand and desert-area graphs cite these same eight pairs. These placements, the field dose comparisons and the natural-abundance laboratory series supply no additional replicates to Figure 4. |
| E2 | https://doi.org/10.1126/sciadv.adj1989; Krichels et al., Figure 4 and Results on site-D incubations, Table 2 and statistical analyses | supports | Pinto Basin site D supplied 0–10 cm gravelly sand from beneath eight creosote shrubs. Two portions from each soil formed an ambient-air and a chloroform-treated pair. Both groups received water with nitrogen-15-labelled nitrate. The archive identifies the laboratory instrument readings as July 2022. The article mentions 2020 for the site-D soils and lists the assay under 2021 in Table 2. The paired site-D soil experiment records time-specific nitrous oxide flux and isotope composition in emitted gas. The archive resolves a small discrepancy with the article’s early control isotope mean and shows that assay date and treatment were aligned. |
| E3 | https://doi.org/10.2737/RDS-2023-0021; Data/2022_Chloro_data.csv, Site D, Rep 1–8 by Treatment and TimeSinceWetting | supports | At 6,813–6,824 seconds after wetting (about 114 minutes), mean N₂O-N flux was 4.79 × 10⁻⁵ in controls and 1.40 × 10⁻⁵ µg N g⁻¹ dry soil s⁻¹ in pretreated soil (eight jars each). These are individual-visit rates. The paper’s 59% reduction and paired test apply to cumulative emissions. Integrating the available signed flux readings for each jar from its first post-wetting reading to its last, using trapezoids, gives 0.617 and 0.224 µg N g⁻¹ dry soil for control and treated means (63.7% lower, paired t₇=3.97). This reconstruction spans slightly different observed intervals per jar. It retains negative fluxes and does not extrapolate to wetting. The publication does not give its complete integration rule. The archive reports δ¹⁵N of emitted N₂O in per mil. At 1,353 seconds after wetting, the eight controls averaged 2,627‰ (SD 1,550). At 1,361–1,364 seconds the eight treated jars averaged 2,287‰ (SD 800). These means use one observation per jar. The paper prints 2,614 ± 1,553‰ for controls and 2,287 ± 800‰ for treated soils within 25 minutes. Figure 4 uses SE for its plotted series. The instrument measured the controls on July 13 and 14, 2022, and the treated jars on July 15 and 26. Run date and treatment therefore vary together. |
| E4 | https://doi.org/10.2737/RDS-2023-0021; Forest Service metadata, Entity and Attribute Overview §4, site-D jars | supports | The archive defines jar N2Oflux as µg of nitrogen per g dry soil per second, d15N as per mil and TimeSinceWetting as seconds. |

## Limits And Additional Notes

- Eight donor shrubs at one site. Run date and laboratory treatment align. Repeated readings on a jar do not add independent field replicates.
- Residual N₂O and nitrate tracer enrichment do not quantify an exact biological fraction or identify a specific reaction.
- The article and archive differ on assay timing. The early control isotope means and spread differ slightly.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T194127Z-pinto-basin-desert-soil-and-traced-nitrous-oxide
kind: record
repository: CultureBotAI/HabitatMech
title: Pinto Basin desert-soil flux and gas isotope composition in eight matched soil
  samples
started_at: '2026-12-19T19:40:07.478327Z'
finished_at: '2026-12-19T19:41:27.044045Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independently examined the journal original, Figure 4, archive
    dictionary and all 596 rows. Matched observation times to individual jars, recomputed
    means and dispersion, and checked prior graph placements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The paired site-D soil experiment records time-specific nitrous oxide flux
  and isotope composition in emitted gas. The archive resolves a small discrepancy
  with the article’s early control isotope mean and shows that assay date and treatment
  were aligned.
source:
  git_revision: 808899cf9fd12c81693c6027f472ffc40632d396
  state: git_commit
  inputs:
  - path: curation/causal_graphs/desert_area.yaml
    sha256: c4d287642e08a323dd3d4c07ac979454a3918a72f9a8e8686a0732bc0afe5c4c
    role: context
  - path: data/habitats/terrestrial/desert__f8795d72.yaml
    sha256: 9c726aeb172ddfdc9c211fc651e69b759d3f9a826779346cf72d45acd568bbb6
    role: target
  - path: reviews/structured/20261211T133552Z-desert-greenhouse-material-treatment-graphs/review.yaml
    sha256: dc57504cd6c26038015ca58276b56beb58ee77deccd0ab7a79f574265ec2ec7c
    role: context
  - path: reviews/structured/20261219T135646Z-big-bend-desert-soil-shading-and-microbial-biomass/review.yaml
    sha256: acd33eba60a4d855ea1950ec00fb202ab0fc2d6b952f4bfc4135aee3c2731efa
    role: context
targets:
- target_id: habitatmech:GOLD.e2cd238930
  label: desert soil
  path: data/habitats/terrestrial/desert__f8795d72.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
scope:
  description: The July 2022 paired site-D desert-soil gas observations. The measurement
    times and mass basis come from the primary deposit.
  selection: The two native GOLD desert-soil path attestations are independent of
    the Pinto Basin study. The sampled gravelly sand is an explicitly identified example
    of this soil material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e2cd238930
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/desert__f8795d72.yaml
  locator: desert_soil_krichels2023_fumigation_and_nitrate_tracer
  summary: The desert landform, desert-sand and desert-area graphs cite these same
    eight pairs. These placements, the field dose comparisons and the natural-abundance
    laboratory series supply no additional replicates to Figure 4.
  snapshot_sha256: afd61c9d76ee0897a73570b6bfadc804fe148d9399c4809ddf157d2762950163
  accessed_at: '2026-12-19T19:41:27.044045Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1126/sciadv.adj1989
  locator: Krichels et al., Figure 4 and Results on site-D incubations, Table 2 and
    statistical analyses
  summary: Pinto Basin site D supplied 0–10 cm gravelly sand from beneath eight creosote
    shrubs. Two portions from each soil formed an ambient-air and a chloroform-treated
    pair. Both groups received water with nitrogen-15-labelled nitrate. The archive
    identifies the laboratory instrument readings as July 2022. The article mentions
    2020 for the site-D soils and lists the assay under 2021 in Table 2. The paired
    site-D soil experiment records time-specific nitrous oxide flux and isotope composition
    in emitted gas. The archive resolves a small discrepancy with the article’s early
    control isotope mean and shows that assay date and treatment were aligned.
  snapshot_sha256: 76af19bc4538c80c52b68cf4706423ed145b498ca0de531a0a2bf7e519d85862
  accessed_at: '2026-12-19T19:41:27.044045Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2737/RDS-2023-0021
  locator: Data/2022_Chloro_data.csv, Site D, Rep 1–8 by Treatment and TimeSinceWetting
  summary: At 6,813–6,824 seconds after wetting (about 114 minutes), mean N₂O-N flux
    was 4.79 × 10⁻⁵ in controls and 1.40 × 10⁻⁵ µg N g⁻¹ dry soil s⁻¹ in pretreated
    soil (eight jars each). These are individual-visit rates. The paper’s 59% reduction
    and paired test apply to cumulative emissions. Integrating the available signed
    flux readings for each jar from its first post-wetting reading to its last, using
    trapezoids, gives 0.617 and 0.224 µg N g⁻¹ dry soil for control and treated means
    (63.7% lower, paired t₇=3.97). This reconstruction spans slightly different observed
    intervals per jar. It retains negative fluxes and does not extrapolate to wetting.
    The publication does not give its complete integration rule. The archive reports
    δ¹⁵N of emitted N₂O in per mil. At 1,353 seconds after wetting, the eight controls
    averaged 2,627‰ (SD 1,550). At 1,361–1,364 seconds the eight treated jars averaged
    2,287‰ (SD 800). These means use one observation per jar. The paper prints 2,614
    ± 1,553‰ for controls and 2,287 ± 800‰ for treated soils within 25 minutes. Figure
    4 uses SE for its plotted series. The instrument measured the controls on July
    13 and 14, 2022, and the treated jars on July 15 and 26. Run date and treatment
    therefore vary together.
  snapshot_sha256: e2140ab8fd81348e4f037841b3f0967804f73a56a5489573982c7060cdbe8966
  accessed_at: '2026-12-19T19:41:27.044045Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2737/RDS-2023-0021
  locator: Forest Service metadata, Entity and Attribute Overview §4, site-D jars
  summary: The archive defines jar N2Oflux as µg of nitrogen per g dry soil per second,
    d15N as per mil and TimeSinceWetting as seconds.
  snapshot_sha256: 03bfe6e4d7e2c0c62095f5a8bfb6fe71e74f48dab989763fe42d5b573b029096
  accessed_at: '2026-12-19T19:41:27.044045Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/desert__f8795d72.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-pinto-basin-tracer/.temp/pinto-basin-desert-soil-and-traced-nitrous-oxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-pinto-basin-tracer/.temp/pinto-basin-desert-soil-and-traced-nitrous-oxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-pinto-basin-tracer/.temp/pinto-basin-desert-soil-and-traced-nitrous-oxide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: What did the deposited gas measurements show in paired soil portions?
  outcome: concern
  summary: Pinto Basin site D supplied 0–10 cm gravelly sand from beneath eight creosote
    shrubs. Two portions from each soil formed an ambient-air and a chloroform-treated
    pair. Both groups received water with nitrogen-15-labelled nitrate. The archive
    identifies the laboratory instrument readings as July 2022. The article mentions
    2020 for the site-D soils and lists the assay under 2021 in Table 2. At 6,813–6,824
    seconds after wetting (about 114 minutes), mean N₂O-N flux was 4.79 × 10⁻⁵ in
    controls and 1.40 × 10⁻⁵ µg N g⁻¹ dry soil s⁻¹ in pretreated soil (eight jars
    each). These are individual-visit rates. The paper’s 59% reduction and paired
    test apply to cumulative emissions. Integrating the available signed flux readings
    for each jar from its first post-wetting reading to its last, using trapezoids,
    gives 0.617 and 0.224 µg N g⁻¹ dry soil for control and treated means (63.7% lower,
    paired t₇=3.97). This reconstruction spans slightly different observed intervals
    per jar. It retains negative fluxes and does not extrapolate to wetting. The publication
    does not give its complete integration rule. The archive reports δ¹⁵N of emitted
    N₂O in per mil. At 1,353 seconds after wetting, the eight controls averaged 2,627‰
    (SD 1,550). At 1,361–1,364 seconds the eight treated jars averaged 2,287‰ (SD
    800). These means use one observation per jar. The paper prints 2,614 ± 1,553‰
    for controls and 2,287 ± 800‰ for treated soils within 25 minutes. Figure 4 uses
    SE for its plotted series. The instrument measured the controls on July 13 and
    14, 2022, and the treated jars on July 15 and 26. Run date and treatment therefore
    vary together. The desert landform, desert-sand and desert-area graphs cite these
    same eight pairs. These placements, the field dose comparisons and the natural-abundance
    laboratory series supply no additional replicates to Figure 4.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: pinto-basin-desert-soil-and-traced-nitrous-oxide
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Deposited paired-soil observations resolve gas units, run dates and an isotope
    discrepancy
  description: The paired site-D soil experiment records time-specific nitrous oxide
    flux and isotope composition in emitted gas. The archive resolves a small discrepancy
    with the article’s early control isotope mean and shows that assay date and treatment
    were aligned.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Refine two existing tracer graph edges with archived measurements and
    the run-date limitation.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the two GOLD source attestations, prior history and four other soil graphs.
  - Keep the cumulative test separate from flux and isotope readings at individual
    times.
  - Identify the sampling interval and other owners that reuse this study.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
limitations:
- Eight donor shrubs at one site. Run date and laboratory treatment align. Repeated
  readings on a jar do not add independent field replicates.
- Residual N₂O and nitrate tracer enrichment do not quantify an exact biological fraction
  or identify a specific reaction.
- The article and archive differ on assay timing. The early control isotope means
  and spread differ slightly.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T133552Z-desert-greenhouse-material-treatment-graphs
  relationship: follows_up
```
