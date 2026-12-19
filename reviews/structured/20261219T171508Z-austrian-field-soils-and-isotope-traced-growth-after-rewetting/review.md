# Rewetting and microbial growth traced with water-derived oxygen in three field soils

- Review: 20261219T171508Z-austrian-field-soils-and-isotope-traced-growth-after-rewetting
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T17:13:08.123148Z
- Finished UTC: 2026-12-19T17:15:08.332637Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Liquid rewetting increased microbial growth estimated from oxygen-18 incorporation into DNA in dry portions of three field soils. The smaller water addition gave no detectable increase in the forest soil. Estimated carbon use efficiency declined in dry forest and agricultural soils and showed no detectable change in any of the three moist soils.

## Scope And Provenance

The study sampled a grassland Cambisol, a forest pseudo-gleyic Cambisol and an agricultural gleyic Luvisol. All three match the ENVO soil definition. The study measured communities in these field materials independently of the record’s aggregated source inventories.

Selection: The study sampled a grassland Cambisol, a forest pseudo-gleyic Cambisol and an agricultural gleyic Luvisol. All three match the ENVO soil definition. The study measured communities in these field materials independently of the record’s aggregated source inventories.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1a11d6971f4ad1e9f9c8e93c18c783e5b9d14e97.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001998 | data/habitats/terrestrial/soil.yaml | generated | soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00001998 | The native validation passed. |
| overlay | passed | True | ENVO:00001998 | The native validation passed. |
| strict | passed | True | ENVO:00001998 | The native validation passed. |

## Scientific And Domain Assessments

### Rewetting and microbial growth traced with water-derived oxygen in three field soils

evidence: supported. Targets: ENVO:00001998.

Canarini et al. sampled one permanent grassland in May 2019 and one forest and one agricultural field in April 2019. Table S1 gives dry-soil water contents of 5.0%, 7.0% and 3.2% by dry mass in that order. Corresponding moist samples contained 26.9%, 20.8% and 15.2%. Water comparisons were performed on sieved portions of each soil. During the 24-hour comparison, the authors measured oxygen-18 abundance and total oxygen in microbial DNA extracted from labeled and natural-abundance soil samples. They calculated DNA production from excess label and soil-water enrichment, accounting for the time course of vapor equilibration. They converted DNA production to microbial growth in carbon units using each soil’s microbial biomass carbon to DNA ratio (Methods §§2.2.3–2.5). In the dry grassland, forest and agricultural soils, rewetting increased isotope-based microbial growth estimates by 279%, 92% and 226%, respectively, relative to the vapor comparison (Results §3.2). Figure 4b shows higher growth with water added to 60% of water-holding capacity than with vapor in each soil. Each condition had three laboratory replicates. In dry forest soil the smaller liquid addition and vapor shared the same growth group. The larger liquid addition gave significantly higher growth than both (Figure 4b and Table S3, F = 27.27, P = 0.001 for the water treatment). The two liquid additions and vapor were tested on portions of the same forest soil. Liquid rewetting increased measured CO₂ accumulation in dry grassland, forest and agricultural soils. Results §3.2 reports respiration rates 346%, 229% and 516% above the vapor comparison, respectively. Figure 4a and Table S3 rank the large liquid addition above the small addition and the small addition above vapor for respiration in all three soils. The authors calculated carbon use efficiency as growth carbon divided by the sum of growth and respired carbon. They report that direct liquid addition gave values 32% lower in dry forest soil and 38% lower in dry agricultural soil than vapor (Figure 4c, Results §3.2). Dry grassland soil showed no detected difference across the three water treatments (Table S3, P = 0.407). In soil retained moist, the direct water addition and the vapor comparison yielded no detectable difference in estimated microbial carbon use efficiency. Table S3 gives P = 0.957, 0.282 and 0.086 for grassland, forest and agricultural soil respectively (Figure 4c). In a separate comparison, vapor equilibration had no detected effect on respiration relative to untreated soils (Figure 3a, F = 1.461, P = 0.25). In the dry samples the net increase from vapor, as a percentage of initial soil water, was 0.1% in grassland, 0% in forest and 1.1% in agricultural soil (Figure 3b).

## Findings

### F1: Soil hydration yielded a microbial growth response traced through DNA

minor / open / confirmed; issue key: austrian-field-soils-and-isotope-traced-growth-after-rewetting.

Liquid rewetting increased microbial growth estimated from oxygen-18 incorporation into DNA in dry portions of three field soils. The smaller water addition gave no detectable increase in the forest soil. Estimated carbon use efficiency declined in dry forest and agricultural soils and showed no detectable change in any of the three moist soils.

## Recommended Actions And Acceptance Checks

### ACT1

Add the soil water tracer comparison, its forest low-water and moist-soil carbon allocation nulls, and its separate vapor control.

- Retain all five previous graphs and the four source attestations.
- Check field soil identity, laboratory replication and the dry forest low-water comparison.
- Verify the three percentages by site, Fig. 4c nulls and Fig. 3a respiration control.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil.yaml; Definition, four source attestations and five existing graphs | supports | The study sampled a grassland Cambisol, a forest pseudo-gleyic Cambisol and an agricultural gleyic Luvisol. All three match the ENVO soil definition. The study measured communities in these field materials independently of the record’s aggregated source inventories. |
| E2 | PMID:32472728; Methods §§2.1–2.5, Results §3.2 and Figures 3 and 4 | supports | During the 24-hour comparison, the authors measured oxygen-18 abundance and total oxygen in microbial DNA extracted from labeled and natural-abundance soil samples. They calculated DNA production from excess label and soil-water enrichment, accounting for the time course of vapor equilibration. They converted DNA production to microbial growth in carbon units using each soil’s microbial biomass carbon to DNA ratio (Methods §§2.2.3–2.5). In the dry grassland, forest and agricultural soils, rewetting increased isotope-based microbial growth estimates by 279%, 92% and 226%, respectively, relative to the vapor comparison (Results §3.2). Figure 4b shows higher growth with water added to 60% of water-holding capacity than with vapor in each soil. Each condition had three laboratory replicates. Liquid rewetting increased measured CO₂ accumulation in dry grassland, forest and agricultural soils. Results §3.2 reports respiration rates 346%, 229% and 516% above the vapor comparison, respectively. Figure 4a and Table S3 rank the large liquid addition above the small addition and the small addition above vapor for respiration in all three soils. |
| E3 | PMID:32472728; Supplementary Tables S1 and S3, site properties and soil-specific contrasts | supports | Canarini et al. sampled one permanent grassland in May 2019 and one forest and one agricultural field in April 2019. Table S1 gives dry-soil water contents of 5.0%, 7.0% and 3.2% by dry mass in that order. Corresponding moist samples contained 26.9%, 20.8% and 15.2%. Water comparisons were performed on sieved portions of each soil. In dry forest soil the smaller liquid addition and vapor shared the same growth group. The larger liquid addition gave significantly higher growth than both (Figure 4b and Table S3, F = 27.27, P = 0.001 for the water treatment). The two liquid additions and vapor were tested on portions of the same forest soil. The authors calculated carbon use efficiency as growth carbon divided by the sum of growth and respired carbon. They report that direct liquid addition gave values 32% lower in dry forest soil and 38% lower in dry agricultural soil than vapor (Figure 4c, Results §3.2). Dry grassland soil showed no detected difference across the three water treatments (Table S3, P = 0.407). In soil retained moist, the direct water addition and the vapor comparison yielded no detectable difference in estimated microbial carbon use efficiency. Table S3 gives P = 0.957, 0.282 and 0.086 for grassland, forest and agricultural soil respectively (Figure 4c). |
| E4 | PMID:32472728; Figure 4a–c, original growth and carbon allocation panels | supports | The Results give the percentage increases for rewetting. Figure 4 shows boxplots. In dry grassland, Fig. 4b assigns both liquid treatments to group b and vapor to group a, while Table S3 lists only high-liquid versus vapor. The graph uses their common high-liquid comparison. Table S3 prints &gt;0.001 in several cells and refers to Fig. 3 in its heading. Its treatment keys and endpoints correspond to Fig. 4. |
| E5 | reviews/structured/20261219T001843Z-xian-loess-soil-inundation-and-pressure/review.yaml; Field soil pressure during inundation | supports | The previous field inundation study measured pressure in distinct loess profiles. The present study measures microbial DNA labeling in experimentally rewetted portions of three field soils. |

## Limits And Additional Notes

- Each land use was represented by one field site. The three laboratory replicates in each condition support a within-soil comparison. The 81 samples in the physiology experiment and the separate 180- and 45-sample equilibration experiments have different purposes. The study did not test intact soil horizons or independently replicate land uses.
- The tracer was oxygen in water. Carbon incorporation was estimated from DNA production and a soil-specific conversion. The source of respired carbon, transport of substrate through soil pores and contributions of individual organisms were unresolved.
- The Results give the percentage increases for rewetting. Figure 4 shows boxplots. In dry grassland, Fig. 4b assigns both liquid treatments to group b and vapor to group a, while Table S3 lists only high-liquid versus vapor. The graph uses their common high-liquid comparison. Table S3 prints &gt;0.001 in several cells and refers to Fig. 3 in its heading. Its treatment keys and endpoints correspond to Fig. 4.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T171508Z-austrian-field-soils-and-isotope-traced-growth-after-rewetting
kind: record
repository: CultureBotAI/HabitatMech
title: Rewetting and microbial growth traced with water-derived oxygen in three field
  soils
started_at: '2026-12-19T17:13:08.123148Z'
finished_at: '2026-12-19T17:15:08.332637Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the authors’ published article and supplemental Tables
    S1 and S3. Checked the original figure against the independent second reading
    and distinguished direct measurements from estimated carbon fluxes.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Liquid rewetting increased microbial growth estimated from oxygen-18 incorporation
  into DNA in dry portions of three field soils. The smaller water addition gave no
  detectable increase in the forest soil. Estimated carbon use efficiency declined
  in dry forest and agricultural soils and showed no detectable change in any of the
  three moist soils.
source:
  git_revision: 1a11d6971f4ad1e9f9c8e93c18c783e5b9d14e97
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil.yaml
    sha256: d7de942a761a0addee5c337f09486f6a7878238582e63cd5c13897902ffd239e
    role: target
  - path: reviews/structured/20261218T124635Z-forest-subsoil-sorbed-and-dissolved-carbon-mineralization/review.yaml
    sha256: 09b32225aad17349a36fba1d098a22156c80c85f58346d91051de23ce72ab193
    role: context
  - path: reviews/structured/20261219T001843Z-xian-loess-soil-inundation-and-pressure/review.yaml
    sha256: 85e5bbbea1a66ffbef01a08ffaa3a15e3d8b7ee7f7d32b29b7a54204044f6f01
    role: context
targets:
- target_id: ENVO:00001998
  label: soil
  path: data/habitats/terrestrial/soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
scope:
  description: The study sampled a grassland Cambisol, a forest pseudo-gleyic Cambisol
    and an agricultural gleyic Luvisol. All three match the ENVO soil definition.
    The study measured communities in these field materials independently of the record’s
    aggregated source inventories.
  selection: The study sampled a grassland Cambisol, a forest pseudo-gleyic Cambisol
    and an agricultural gleyic Luvisol. All three match the ENVO soil definition.
    The study measured communities in these field materials independently of the record’s
    aggregated source inventories.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil.yaml
  locator: Definition, four source attestations and five existing graphs
  summary: The study sampled a grassland Cambisol, a forest pseudo-gleyic Cambisol
    and an agricultural gleyic Luvisol. All three match the ENVO soil definition.
    The study measured communities in these field materials independently of the record’s
    aggregated source inventories.
  snapshot_sha256: d7de942a761a0addee5c337f09486f6a7878238582e63cd5c13897902ffd239e
  accessed_at: '2026-12-19T17:15:08.332637Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:32472728
  locator: Methods §§2.1–2.5, Results §3.2 and Figures 3 and 4
  summary: During the 24-hour comparison, the authors measured oxygen-18 abundance
    and total oxygen in microbial DNA extracted from labeled and natural-abundance
    soil samples. They calculated DNA production from excess label and soil-water
    enrichment, accounting for the time course of vapor equilibration. They converted
    DNA production to microbial growth in carbon units using each soil’s microbial
    biomass carbon to DNA ratio (Methods §§2.2.3–2.5). In the dry grassland, forest
    and agricultural soils, rewetting increased isotope-based microbial growth estimates
    by 279%, 92% and 226%, respectively, relative to the vapor comparison (Results
    §3.2). Figure 4b shows higher growth with water added to 60% of water-holding
    capacity than with vapor in each soil. Each condition had three laboratory replicates.
    Liquid rewetting increased measured CO₂ accumulation in dry grassland, forest
    and agricultural soils. Results §3.2 reports respiration rates 346%, 229% and
    516% above the vapor comparison, respectively. Figure 4a and Table S3 rank the
    large liquid addition above the small addition and the small addition above vapor
    for respiration in all three soils.
  snapshot_sha256: 3047f36dd0bce414e6d7853c56fd2ea2d52695bd9c484c0f2cf5a15d462f02b5
  accessed_at: '2026-12-19T17:15:08.332637Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:32472728
  locator: Supplementary Tables S1 and S3, site properties and soil-specific contrasts
  summary: Canarini et al. sampled one permanent grassland in May 2019 and one forest
    and one agricultural field in April 2019. Table S1 gives dry-soil water contents
    of 5.0%, 7.0% and 3.2% by dry mass in that order. Corresponding moist samples
    contained 26.9%, 20.8% and 15.2%. Water comparisons were performed on sieved portions
    of each soil. In dry forest soil the smaller liquid addition and vapor shared
    the same growth group. The larger liquid addition gave significantly higher growth
    than both (Figure 4b and Table S3, F = 27.27, P = 0.001 for the water treatment).
    The two liquid additions and vapor were tested on portions of the same forest
    soil. The authors calculated carbon use efficiency as growth carbon divided by
    the sum of growth and respired carbon. They report that direct liquid addition
    gave values 32% lower in dry forest soil and 38% lower in dry agricultural soil
    than vapor (Figure 4c, Results §3.2). Dry grassland soil showed no detected difference
    across the three water treatments (Table S3, P = 0.407). In soil retained moist,
    the direct water addition and the vapor comparison yielded no detectable difference
    in estimated microbial carbon use efficiency. Table S3 gives P = 0.957, 0.282
    and 0.086 for grassland, forest and agricultural soil respectively (Figure 4c).
  snapshot_sha256: 30fe7602dc829395b80cfaaa85e7e0f444b2b3e13aec055dd778596e2bbb9f70
  accessed_at: '2026-12-19T17:15:08.332637Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:32472728
  locator: Figure 4a–c, original growth and carbon allocation panels
  summary: The Results give the percentage increases for rewetting. Figure 4 shows
    boxplots. In dry grassland, Fig. 4b assigns both liquid treatments to group b
    and vapor to group a, while Table S3 lists only high-liquid versus vapor. The
    graph uses their common high-liquid comparison. Table S3 prints >0.001 in several
    cells and refers to Fig. 3 in its heading. Its treatment keys and endpoints correspond
    to Fig. 4.
  snapshot_sha256: aeb7951d2775a357ab3dc64693bb3bdb99b40abedf512b45a2bcec25a28eb62d
  accessed_at: '2026-12-19T17:15:08.332637Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261219T001843Z-xian-loess-soil-inundation-and-pressure/review.yaml
  locator: Field soil pressure during inundation
  summary: The previous field inundation study measured pressure in distinct loess
    profiles. The present study measures microbial DNA labeling in experimentally
    rewetted portions of three field soils.
  snapshot_sha256: 85e5bbbea1a66ffbef01a08ffaa3a15e3d8b7ee7f7d32b29b7a54204044f6f01
  accessed_at: '2026-12-19T17:15:08.332637Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/austrian-field-soils-and-isotope-traced-growth-after-rewetting/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/austrian-field-soils-and-isotope-traced-growth-after-rewetting/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/austrian-field-soils-and-isotope-traced-growth-after-rewetting/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rewetting and microbial growth traced with water-derived oxygen in three
    field soils
  outcome: supported
  summary: Canarini et al. sampled one permanent grassland in May 2019 and one forest
    and one agricultural field in April 2019. Table S1 gives dry-soil water contents
    of 5.0%, 7.0% and 3.2% by dry mass in that order. Corresponding moist samples
    contained 26.9%, 20.8% and 15.2%. Water comparisons were performed on sieved portions
    of each soil. During the 24-hour comparison, the authors measured oxygen-18 abundance
    and total oxygen in microbial DNA extracted from labeled and natural-abundance
    soil samples. They calculated DNA production from excess label and soil-water
    enrichment, accounting for the time course of vapor equilibration. They converted
    DNA production to microbial growth in carbon units using each soil’s microbial
    biomass carbon to DNA ratio (Methods §§2.2.3–2.5). In the dry grassland, forest
    and agricultural soils, rewetting increased isotope-based microbial growth estimates
    by 279%, 92% and 226%, respectively, relative to the vapor comparison (Results
    §3.2). Figure 4b shows higher growth with water added to 60% of water-holding
    capacity than with vapor in each soil. Each condition had three laboratory replicates.
    In dry forest soil the smaller liquid addition and vapor shared the same growth
    group. The larger liquid addition gave significantly higher growth than both (Figure
    4b and Table S3, F = 27.27, P = 0.001 for the water treatment). The two liquid
    additions and vapor were tested on portions of the same forest soil. Liquid rewetting
    increased measured CO₂ accumulation in dry grassland, forest and agricultural
    soils. Results §3.2 reports respiration rates 346%, 229% and 516% above the vapor
    comparison, respectively. Figure 4a and Table S3 rank the large liquid addition
    above the small addition and the small addition above vapor for respiration in
    all three soils. The authors calculated carbon use efficiency as growth carbon
    divided by the sum of growth and respired carbon. They report that direct liquid
    addition gave values 32% lower in dry forest soil and 38% lower in dry agricultural
    soil than vapor (Figure 4c, Results §3.2). Dry grassland soil showed no detected
    difference across the three water treatments (Table S3, P = 0.407). In soil retained
    moist, the direct water addition and the vapor comparison yielded no detectable
    difference in estimated microbial carbon use efficiency. Table S3 gives P = 0.957,
    0.282 and 0.086 for grassland, forest and agricultural soil respectively (Figure
    4c). In a separate comparison, vapor equilibration had no detected effect on respiration
    relative to untreated soils (Figure 3a, F = 1.461, P = 0.25). In the dry samples
    the net increase from vapor, as a percentage of initial soil water, was 0.1% in
    grassland, 0% in forest and 1.1% in agricultural soil (Figure 3b).
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: austrian-field-soils-and-isotope-traced-growth-after-rewetting
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Soil hydration yielded a microbial growth response traced through DNA
  description: Liquid rewetting increased microbial growth estimated from oxygen-18
    incorporation into DNA in dry portions of three field soils. The smaller water
    addition gave no detectable increase in the forest soil. Estimated carbon use
    efficiency declined in dry forest and agricultural soils and showed no detectable
    change in any of the three moist soils.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the soil water tracer comparison, its forest low-water and moist-soil
    carbon allocation nulls, and its separate vapor control.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain all five previous graphs and the four source attestations.
  - Check field soil identity, laboratory replication and the dry forest low-water
    comparison.
  - Verify the three percentages by site, Fig. 4c nulls and Fig. 3a respiration control.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
limitations:
- Each land use was represented by one field site. The three laboratory replicates
  in each condition support a within-soil comparison. The 81 samples in the physiology
  experiment and the separate 180- and 45-sample equilibration experiments have different
  purposes. The study did not test intact soil horizons or independently replicate
  land uses.
- The tracer was oxygen in water. Carbon incorporation was estimated from DNA production
  and a soil-specific conversion. The source of respired carbon, transport of substrate
  through soil pores and contributions of individual organisms were unresolved.
- The Results give the percentage increases for rewetting. Figure 4 shows boxplots.
  In dry grassland, Fig. 4b assigns both liquid treatments to group b and vapor to
  group a, while Table S3 lists only high-liquid versus vapor. The graph uses their
  common high-liquid comparison. Table S3 prints >0.001 in several cells and refers
  to Fig. 3 in its heading. Its treatment keys and endpoints correspond to Fig. 4.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T001843Z-xian-loess-soil-inundation-and-pressure
  relationship: The previous field inundation study measured pressure in distinct
    loess profiles. The present study measures microbial DNA labeling in experimentally
    rewetted portions of three field soils.
```
