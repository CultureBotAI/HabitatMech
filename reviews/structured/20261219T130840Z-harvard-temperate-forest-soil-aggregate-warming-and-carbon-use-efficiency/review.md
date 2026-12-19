# Harvard Forest soil aggregate respiration, growth and carbon use efficiency under warming

- Review: 20261219T130840Z-harvard-temperate-forest-soil-aggregate-warming-and-carbon-use-efficiency
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T13:06:47.040854Z
- Finished UTC: 2026-12-19T13:08:40.185424Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Long-term field warming reduced microbial growth and respiration in mineral-soil aggregates. The ten-degree assay temperature increase lowered carbon use efficiency. Its temperature sensitivity differed between warmed and control macroaggregates.

## Scope And Provenance

In October 2017, Liu et al. collected two 0–10 cm mineral-soil cores from each of eight Harvard Forest plots after removing the organic horizon. Four plots had been warmed 5 °C above ambient since 1991 and four controls had unpowered cables. The study separated 250–2,000 µm macroaggregates and &lt;250 µm microaggregates and assayed each fraction at 15 and 25 °C. The 16 field cores represent four plots per treatment in one temperate forest.

Selection: GOLD ecosystem 6004 attests Environmental &gt; Terrestrial &gt; Soil &gt; Temperate forest. The sampled material was upper mineral soil from an experimentally warmed temperate forest in Petersham, Massachusetts. The three frozen organism assertions retain their own source and count.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b15940653e453ba6ca5ac6ec0dea1281e6132a43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fa541933af | data/habitats/terrestrial/temperate_forest_soil.yaml | generated | temperate forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |

## Scientific And Domain Assessments

### Harvard Forest soil aggregate respiration, growth and carbon use efficiency under warming

evidence: supported. Targets: habitatmech:GOLD.fa541933af.

In October 2017, Liu et al. collected two 0–10 cm mineral-soil cores from each of eight Harvard Forest plots after removing the organic horizon. Four plots had been warmed 5 °C above ambient since 1991 and four controls had unpowered cables. The study separated 250–2,000 µm macroaggregates and &lt;250 µm microaggregates and assayed each fraction at 15 and 25 °C. The 16 field cores represent four plots per treatment in one temperate forest. In the water-only assays the four mean respiration rates at 15 °C were 1.580/1.064/1.420/1.053 and at 25 °C 3.182/1.743/2.620/1.711 µg CO₂-C per g soil per hour, in macroaggregate control, macroaggregate warmed, microaggregate control, microaggregate warmed order (HF372-05). Table 1 estimates a −0.81 µg C g⁻¹ soil h⁻¹ effect of chronic field warming and a +0.10 µg C g⁻¹ soil h⁻¹ effect per °C of assay temperature (both P&lt;0.0001). Growth was estimated from incorporation of ¹⁸O into newly formed DNA and converted to microbial C. The water-only mean rates in macroaggregate control, macroaggregate warmed, microaggregate control, microaggregate warmed order were 1.382/0.760/1.102/0.659 at 15 °C and 1.080/0.713/1.224/0.678 at 25 °C, in µg C per g soil per hour (HF372-05). Table 1 estimates a −0.49 µg C g⁻¹ soil h⁻¹ effect of chronic warming (P&lt;0.0001). Field warming was the sole predictor retained for growth. HF372-05 records microbial carbon use efficiency, calculated as 100 × growth/(growth + respiration). Among the 32 water-only observations, four-plot means in macroaggregate control, macroaggregate warmed, microaggregate control, microaggregate warmed order were 47.075/39.725/44.425/37.400% at 15 °C and 25.700/28.375/31.375/27.725% at 25 °C. Fractions and assay temperatures are repeated comparisons within the same plots. These descriptive means have no individual cell-wise significance tests. Figure 2 and Table 1 report lower carbon use efficiency at 25 °C. In a mixed model with plot as a random effect, the fitted mean at 15 °C was 42.2% and the slope was −1.39 percentage points per °C (P&lt;0.0001). The selected model retained assay temperature alone. The study detected no overall chronic-warming or aggregate-size effect on efficiency. Table 2 gives mean log₁₀(Q₁₀) of carbon use efficiency from the paired 25 °C and 15 °C assays. Control and warmed macroaggregates gave −0.26 and −0.14, a significant field-treatment contrast (P&lt;0.05). Microaggregates gave −0.15 and −0.13, with no significant field contrast. Each comparison used four plots per field treatment. The water-only plot pairs in HF372-05 reproduce the published means at the precision shown.

## Findings

### F1: The record lacks mineral-soil aggregate microbial carbon allocation under long-term warming

minor / open / confirmed; issue key: harvard-temperate-forest-soil-aggregate-warming-and-carbon-use-efficiency.

The original field experiment and its data distinguish lower growth and respiration from an overall field-treatment null for carbon use efficiency and a fraction-specific sensitivity response.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field-warming and laboratory temperature comparisons for microbial growth, respiration and carbon use efficiency in soil aggregates.

- Preserve all four previous graphs and all original habitat assertions.
- Bind the field and assay comparisons to eight plots and the specified mineral-soil fractions.
- Check the water-only response in the original plot pairs and retain the overall and microaggregate null results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/temperate_forest_soil.yaml; GOLD ecosystem 6004 and reviewed habitat definition | supports | GOLD ecosystem 6004 attests Environmental &gt; Terrestrial &gt; Soil &gt; Temperate forest. The sampled material was upper mineral soil from an experimentally warmed temperate forest in Petersham, Massachusetts. The three frozen organism assertions retain their own source and count. |
| E2 | doi:10.1016/j.soilbio.2020.108055; Methods §§2.1–2.2 and 2.5–2.6, Fig. 2, Tables 1–2 | supports | In October 2017, Liu et al. collected two 0–10 cm mineral-soil cores from each of eight Harvard Forest plots after removing the organic horizon. Four plots had been warmed 5 °C above ambient since 1991 and four controls had unpowered cables. The study separated 250–2,000 µm macroaggregates and &lt;250 µm microaggregates and assayed each fraction at 15 and 25 °C. The 16 field cores represent four plots per treatment in one temperate forest. Figure 2 and Table 1 report lower carbon use efficiency at 25 °C. In a mixed model with plot as a random effect, the fitted mean at 15 °C was 42.2% and the slope was −1.39 percentage points per °C (P&lt;0.0001). The selected model retained assay temperature alone. The study detected no overall chronic-warming or aggregate-size effect on efficiency. |
| E3 | doi:10.6073/pasta/d02d75b1e4d8420be58e23edbab0926a; HF372 v2 table 05, 32 Water rows, trt × plot.id × agg × temp | supports | HF372-05 records microbial carbon use efficiency, calculated as 100 × growth/(growth + respiration). Among the 32 water-only observations, four-plot means in macroaggregate control, macroaggregate warmed, microaggregate control, microaggregate warmed order were 47.075/39.725/44.425/37.400% at 15 °C and 25.700/28.375/31.375/27.725% at 25 °C. Fractions and assay temperatures are repeated comparisons within the same plots. These descriptive means have no individual cell-wise significance tests. In the water-only assays the four mean respiration rates at 15 °C were 1.580/1.064/1.420/1.053 and at 25 °C 3.182/1.743/2.620/1.711 µg CO₂-C per g soil per hour, in macroaggregate control, macroaggregate warmed, microaggregate control, microaggregate warmed order (HF372-05). Table 1 estimates a −0.81 µg C g⁻¹ soil h⁻¹ effect of chronic field warming and a +0.10 µg C g⁻¹ soil h⁻¹ effect per °C of assay temperature (both P&lt;0.0001). Growth was estimated from incorporation of ¹⁸O into newly formed DNA and converted to microbial C. The water-only mean rates in macroaggregate control, macroaggregate warmed, microaggregate control, microaggregate warmed order were 1.382/0.760/1.102/0.659 at 15 °C and 1.080/0.713/1.224/0.678 at 25 °C, in µg C per g soil per hour (HF372-05). Table 1 estimates a −0.49 µg C g⁻¹ soil h⁻¹ effect of chronic warming (P&lt;0.0001). Field warming was the sole predictor retained for growth. |
| E4 | doi:10.1016/j.soilbio.2020.108055; Table 2, log-transformed Q10, CUE row and bold field contrasts | supports | Table 2 gives mean log₁₀(Q₁₀) of carbon use efficiency from the paired 25 °C and 15 °C assays. Control and warmed macroaggregates gave −0.26 and −0.14, a significant field-treatment contrast (P&lt;0.05). Microaggregates gave −0.15 and −0.13, with no significant field contrast. Each comparison used four plots per field treatment. The water-only plot pairs in HF372-05 reproduce the published means at the precision shown. |
| E5 | doi:10.6073/pasta/d02d75b1e4d8420be58e23edbab0926a; HF372 v2 table 06, water-only derived CUE rows, read separately from HF372-05 | supports | HF372-06 precomputes a separate temperature sensitivity series. Its water-only mean log₁₀ CUE ratios are −0.220, −0.090, −0.098 and −0.068 in the same four-group order. These differ from Table 2 and from the paired original measurements in HF372-05. The archive check establishes the discrepancy without assigning a cause. |
| E6 | reviews/structured/20261218T224422Z-hubbard-brook-forest-soil-base-saturation-and-exchangeable-acidity/review.yaml; Previous Hubbard Brook exchange chemistry review | supports | The earlier review treated Hubbard Brook exchange chemistry in this owner. |

## Limits And Additional Notes

- The study sampled one forest. Two cores per plot, aggregate fractions and repeated assay temperatures share field treatment assignment. Study-wide inference comes from four plots per arm.
- The water-only stratum represents soil organic matter utilization. The other three substrate strata in HF372-05 and the 12 plots in the separate chemistry file HF372-02 cannot increase the replication of this comparison.
- HF372-06 precomputes a separate temperature sensitivity series. Its water-only mean log₁₀ CUE ratios are −0.220, −0.090, −0.098 and −0.068 in the same four-group order. These differ from Table 2 and from the paired original measurements in HF372-05. The archive check establishes the discrepancy without assigning a cause.
- The numerical growth, respiration and CUE values follow an ex situ incubation of fractions from treated plots. The paper fits the models across these observations and supplies no four-cell pairwise tests for the individual temperature-specific means.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T130840Z-harvard-temperate-forest-soil-aggregate-warming-and-carbon-use-efficiency
kind: record
repository: CultureBotAI/HabitatMech
title: Harvard Forest soil aggregate respiration, growth and carbon use efficiency
  under warming
started_at: '2026-12-19T13:06:47.040854Z'
finished_at: '2026-12-19T13:08:40.185424Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read original Methods, Figure 2 and Tables 1–2. Checked the
    original HF372-05 data and independent reconstructions of the plot pairs and four-group
    means.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Long-term field warming reduced microbial growth and respiration in mineral-soil
  aggregates. The ten-degree assay temperature increase lowered carbon use efficiency.
  Its temperature sensitivity differed between warmed and control macroaggregates.
source:
  git_revision: b15940653e453ba6ca5ac6ec0dea1281e6132a43
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/temperate_forest_soil.yaml
    sha256: 31588001a191c93e4f6ec9a7b2bd4400d893f3027854c01c5b131c733412d838
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T224422Z-hubbard-brook-forest-soil-base-saturation-and-exchangeable-acidity/review.yaml
    sha256: aae7dd58a7709ca722c1d5433d668c357e3d402805c3d172f41f15bdec908a18
    role: context
targets:
- target_id: habitatmech:GOLD.fa541933af
  label: temperate forest soil
  path: data/habitats/terrestrial/temperate_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: In October 2017, Liu et al. collected two 0–10 cm mineral-soil cores
    from each of eight Harvard Forest plots after removing the organic horizon. Four
    plots had been warmed 5 °C above ambient since 1991 and four controls had unpowered
    cables. The study separated 250–2,000 µm macroaggregates and <250 µm microaggregates
    and assayed each fraction at 15 and 25 °C. The 16 field cores represent four plots
    per treatment in one temperate forest.
  selection: GOLD ecosystem 6004 attests Environmental > Terrestrial > Soil > Temperate
    forest. The sampled material was upper mineral soil from an experimentally warmed
    temperate forest in Petersham, Massachusetts. The three frozen organism assertions
    retain their own source and count.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fa541933af
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/temperate_forest_soil.yaml
  locator: GOLD ecosystem 6004 and reviewed habitat definition
  summary: GOLD ecosystem 6004 attests Environmental > Terrestrial > Soil > Temperate
    forest. The sampled material was upper mineral soil from an experimentally warmed
    temperate forest in Petersham, Massachusetts. The three frozen organism assertions
    retain their own source and count.
  snapshot_sha256: 31588001a191c93e4f6ec9a7b2bd4400d893f3027854c01c5b131c733412d838
  accessed_at: '2026-12-19T13:08:40.185424Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: doi:10.1016/j.soilbio.2020.108055
  locator: Methods §§2.1–2.2 and 2.5–2.6, Fig. 2, Tables 1–2
  summary: In October 2017, Liu et al. collected two 0–10 cm mineral-soil cores from
    each of eight Harvard Forest plots after removing the organic horizon. Four plots
    had been warmed 5 °C above ambient since 1991 and four controls had unpowered
    cables. The study separated 250–2,000 µm macroaggregates and <250 µm microaggregates
    and assayed each fraction at 15 and 25 °C. The 16 field cores represent four plots
    per treatment in one temperate forest. Figure 2 and Table 1 report lower carbon
    use efficiency at 25 °C. In a mixed model with plot as a random effect, the fitted
    mean at 15 °C was 42.2% and the slope was −1.39 percentage points per °C (P<0.0001).
    The selected model retained assay temperature alone. The study detected no overall
    chronic-warming or aggregate-size effect on efficiency.
  snapshot_sha256: ac877bcd628a3519d22fdc60da88dab88284b43a51bce8102208206ed01fd2b0
  accessed_at: '2026-12-19T13:08:40.185424Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: doi:10.6073/pasta/d02d75b1e4d8420be58e23edbab0926a
  locator: HF372 v2 table 05, 32 Water rows, trt × plot.id × agg × temp
  summary: HF372-05 records microbial carbon use efficiency, calculated as 100 × growth/(growth
    + respiration). Among the 32 water-only observations, four-plot means in macroaggregate
    control, macroaggregate warmed, microaggregate control, microaggregate warmed
    order were 47.075/39.725/44.425/37.400% at 15 °C and 25.700/28.375/31.375/27.725%
    at 25 °C. Fractions and assay temperatures are repeated comparisons within the
    same plots. These descriptive means have no individual cell-wise significance
    tests. In the water-only assays the four mean respiration rates at 15 °C were
    1.580/1.064/1.420/1.053 and at 25 °C 3.182/1.743/2.620/1.711 µg CO₂-C per g soil
    per hour, in macroaggregate control, macroaggregate warmed, microaggregate control,
    microaggregate warmed order (HF372-05). Table 1 estimates a −0.81 µg C g⁻¹ soil
    h⁻¹ effect of chronic field warming and a +0.10 µg C g⁻¹ soil h⁻¹ effect per °C
    of assay temperature (both P<0.0001). Growth was estimated from incorporation
    of ¹⁸O into newly formed DNA and converted to microbial C. The water-only mean
    rates in macroaggregate control, macroaggregate warmed, microaggregate control,
    microaggregate warmed order were 1.382/0.760/1.102/0.659 at 15 °C and 1.080/0.713/1.224/0.678
    at 25 °C, in µg C per g soil per hour (HF372-05). Table 1 estimates a −0.49 µg
    C g⁻¹ soil h⁻¹ effect of chronic warming (P<0.0001). Field warming was the sole
    predictor retained for growth.
  snapshot_sha256: 1a666c50bc3c383b36de2fae428e6e8ea8387bc7836b6a5dc6962bcd4f5752b7
  accessed_at: '2026-12-19T13:08:40.185424Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: doi:10.1016/j.soilbio.2020.108055
  locator: Table 2, log-transformed Q10, CUE row and bold field contrasts
  summary: Table 2 gives mean log₁₀(Q₁₀) of carbon use efficiency from the paired
    25 °C and 15 °C assays. Control and warmed macroaggregates gave −0.26 and −0.14,
    a significant field-treatment contrast (P<0.05). Microaggregates gave −0.15 and
    −0.13, with no significant field contrast. Each comparison used four plots per
    field treatment. The water-only plot pairs in HF372-05 reproduce the published
    means at the precision shown.
  snapshot_sha256: ac877bcd628a3519d22fdc60da88dab88284b43a51bce8102208206ed01fd2b0
  accessed_at: '2026-12-19T13:08:40.185424Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: doi:10.6073/pasta/d02d75b1e4d8420be58e23edbab0926a
  locator: HF372 v2 table 06, water-only derived CUE rows, read separately from HF372-05
  summary: HF372-06 precomputes a separate temperature sensitivity series. Its water-only
    mean log₁₀ CUE ratios are −0.220, −0.090, −0.098 and −0.068 in the same four-group
    order. These differ from Table 2 and from the paired original measurements in
    HF372-05. The archive check establishes the discrepancy without assigning a cause.
  snapshot_sha256: b46a25764f8a22c0729c12748b18028c1736ea733c803c95d965f385ae39a157
  accessed_at: '2026-12-19T13:08:40.185424Z'
  support: supports
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261218T224422Z-hubbard-brook-forest-soil-base-saturation-and-exchangeable-acidity/review.yaml
  locator: Previous Hubbard Brook exchange chemistry review
  summary: The earlier review treated Hubbard Brook exchange chemistry in this owner.
  snapshot_sha256: aae7dd58a7709ca722c1d5433d668c357e3d402805c3d172f41f15bdec908a18
  accessed_at: '2026-12-19T13:08:40.185424Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/temperate_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/harvard-temperate-forest-soil-aggregate-warming-and-carbon-use-efficiency/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/harvard-temperate-forest-soil-aggregate-warming-and-carbon-use-efficiency/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/harvard-temperate-forest-soil-aggregate-warming-and-carbon-use-efficiency/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Harvard Forest soil aggregate respiration, growth and carbon use efficiency
    under warming
  outcome: supported
  summary: In October 2017, Liu et al. collected two 0–10 cm mineral-soil cores from
    each of eight Harvard Forest plots after removing the organic horizon. Four plots
    had been warmed 5 °C above ambient since 1991 and four controls had unpowered
    cables. The study separated 250–2,000 µm macroaggregates and <250 µm microaggregates
    and assayed each fraction at 15 and 25 °C. The 16 field cores represent four plots
    per treatment in one temperate forest. In the water-only assays the four mean
    respiration rates at 15 °C were 1.580/1.064/1.420/1.053 and at 25 °C 3.182/1.743/2.620/1.711
    µg CO₂-C per g soil per hour, in macroaggregate control, macroaggregate warmed,
    microaggregate control, microaggregate warmed order (HF372-05). Table 1 estimates
    a −0.81 µg C g⁻¹ soil h⁻¹ effect of chronic field warming and a +0.10 µg C g⁻¹
    soil h⁻¹ effect per °C of assay temperature (both P<0.0001). Growth was estimated
    from incorporation of ¹⁸O into newly formed DNA and converted to microbial C.
    The water-only mean rates in macroaggregate control, macroaggregate warmed, microaggregate
    control, microaggregate warmed order were 1.382/0.760/1.102/0.659 at 15 °C and
    1.080/0.713/1.224/0.678 at 25 °C, in µg C per g soil per hour (HF372-05). Table
    1 estimates a −0.49 µg C g⁻¹ soil h⁻¹ effect of chronic warming (P<0.0001). Field
    warming was the sole predictor retained for growth. HF372-05 records microbial
    carbon use efficiency, calculated as 100 × growth/(growth + respiration). Among
    the 32 water-only observations, four-plot means in macroaggregate control, macroaggregate
    warmed, microaggregate control, microaggregate warmed order were 47.075/39.725/44.425/37.400%
    at 15 °C and 25.700/28.375/31.375/27.725% at 25 °C. Fractions and assay temperatures
    are repeated comparisons within the same plots. These descriptive means have no
    individual cell-wise significance tests. Figure 2 and Table 1 report lower carbon
    use efficiency at 25 °C. In a mixed model with plot as a random effect, the fitted
    mean at 15 °C was 42.2% and the slope was −1.39 percentage points per °C (P<0.0001).
    The selected model retained assay temperature alone. The study detected no overall
    chronic-warming or aggregate-size effect on efficiency. Table 2 gives mean log₁₀(Q₁₀)
    of carbon use efficiency from the paired 25 °C and 15 °C assays. Control and warmed
    macroaggregates gave −0.26 and −0.14, a significant field-treatment contrast (P<0.05).
    Microaggregates gave −0.15 and −0.13, with no significant field contrast. Each
    comparison used four plots per field treatment. The water-only plot pairs in HF372-05
    reproduce the published means at the precision shown.
  target_ids:
  - habitatmech:GOLD.fa541933af
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: harvard-temperate-forest-soil-aggregate-warming-and-carbon-use-efficiency
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The record lacks mineral-soil aggregate microbial carbon allocation under
    long-term warming
  description: The original field experiment and its data distinguish lower growth
    and respiration from an overall field-treatment null for carbon use efficiency
    and a fraction-specific sensitivity response.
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
  - habitatmech:GOLD.fa541933af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field-warming and laboratory temperature comparisons for microbial
    growth, respiration and carbon use efficiency in soil aggregates.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all four previous graphs and all original habitat assertions.
  - Bind the field and assay comparisons to eight plots and the specified mineral-soil
    fractions.
  - Check the water-only response in the original plot pairs and retain the overall
    and microaggregate null results.
  target_ids:
  - habitatmech:GOLD.fa541933af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
limitations:
- The study sampled one forest. Two cores per plot, aggregate fractions and repeated
  assay temperatures share field treatment assignment. Study-wide inference comes
  from four plots per arm.
- The water-only stratum represents soil organic matter utilization. The other three
  substrate strata in HF372-05 and the 12 plots in the separate chemistry file HF372-02
  cannot increase the replication of this comparison.
- HF372-06 precomputes a separate temperature sensitivity series. Its water-only mean
  log₁₀ CUE ratios are −0.220, −0.090, −0.098 and −0.068 in the same four-group order.
  These differ from Table 2 and from the paired original measurements in HF372-05.
  The archive check establishes the discrepancy without assigning a cause.
- The numerical growth, respiration and CUE values follow an ex situ incubation of
  fractions from treated plots. The paper fits the models across these observations
  and supplies no four-cell pairwise tests for the individual temperature-specific
  means.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T224422Z-hubbard-brook-forest-soil-base-saturation-and-exchangeable-acidity
  relationship: The earlier review treated Hubbard Brook exchange chemistry in this
    owner.
```
