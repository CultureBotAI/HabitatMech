# Soil trace elements and grass concentrations on eight southern Amazon beef pastures

- Review: 20261218T061356Z-southern-amazon-pasture-soil-and-beef-tissue-elements
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T06:12:18.931837Z
- Finished UTC: 2026-12-18T06:13:56.826334Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The study quantified extractable and pseudototal soil pools and reported positive soil–grass mercury and selenium associations on eight pastures.

## Scope And Provenance

Surface pasture soil, extractable and pseudototal elements, and soil–grass concentration relationships on eight farms.

Selection: The investigators identify the sampling sites as extensive cattle pastures and describe the collection depth and compositing of their soils.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base df87c1f7df2547ce5675c762c8cb904c628512dc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005773 | data/habitats/terrestrial/pasture_soil.yaml | generated | pasture soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005773 | The native validation passed. |
| overlay | passed | True | ENVO:00005773 | The native validation passed. |
| strict | passed | True | ENVO:00005773 | The native validation passed. |

## Scientific And Domain Assessments

### Pasture-soil element pools and mercury and selenium concentrations in grass

evidence: supported. Targets: ENVO:00005773.

Investigators sampled eight beef pastures in the southern Brazilian Amazon during the October 2021–March 2022 rainy season. Each of the 24 surface-soil composites combined three subsamples from 0–20 cm. Soil and grass were sampled on the farms. Soil Hg and Se were measured after acid digestion. Acid digestion and ICP-MS yielded pseudototal soil concentrations. Separate Mehlich-1 extractions yielded mean ± SD concentrations of Fe 81.71 ± 13.57, Mn 21.53 ± 13.11, Zn 0.58 ± 0.21 and Cu 0.57 ± 0.36 mg/kg. The extractable fractions averaged 0.3 ± 0.2% of pseudototal Fe, 10.8 ± 3.0% of Mn, 3.6 ± 1.3% of Zn and 8.1 ± 5.1% of Cu (mean ± SD). Figure S2 gives a correlation of 0.94 between soil and grass mercury. In Figure S3A, grass Hg = 0.7322 + 0.0109 × soil Hg (both in µg/kg), with R² = 0.88. The main text reports P &lt; 0.001. Farm VI supplied the upper cluster. Figure S2 gives a correlation of 0.91 between soil and grass selenium. Figure S3B gives grass Se = −2.0805 + 0.1852 × soil Se (both in µg/kg), with R² = 0.83. The main text reports P &lt; 0.001. Farm II supplied the upper cluster.

## Findings

### F1: The pasture-soil record lacks the measured soil extraction contrasts and farm soil–grass relationships

minor / open / confirmed; issue key: southern-amazon-pasture-soil-and-beef-tissue-elements.

Investigators sampled eight beef pastures in the southern Brazilian Amazon during the October 2021–March 2022 rainy season. Each of the 24 surface-soil composites combined three subsamples from 0–20 cm. Soil and grass were sampled on the farms. Soil Hg and Se were measured after acid digestion. Acid digestion and ICP-MS yielded pseudototal soil concentrations. Separate Mehlich-1 extractions yielded mean ± SD concentrations of Fe 81.71 ± 13.57, Mn 21.53 ± 13.11, Zn 0.58 ± 0.21 and Cu 0.57 ± 0.36 mg/kg. The extractable fractions averaged 0.3 ± 0.2% of pseudototal Fe, 10.8 ± 3.0% of Mn, 3.6 ± 1.3% of Zn and 8.1 ± 5.1% of Cu (mean ± SD). Figure S2 gives a correlation of 0.94 between soil and grass mercury. In Figure S3A, grass Hg = 0.7322 + 0.0109 × soil Hg (both in µg/kg), with R² = 0.88. The main text reports P &lt; 0.001. Farm VI supplied the upper cluster. Figure S2 gives a correlation of 0.91 between soil and grass selenium. Figure S3B gives grass Se = −2.0805 + 0.1852 × soil Se (both in µg/kg), with R² = 0.83. The main text reports P &lt; 0.001. Farm II supplied the upper cluster.

## Recommended Actions And Acceptance Checks

### ACT1

Add the soil assays and two observational regressions alongside the five existing graphs.

- Check the composite count, depth and dates.
- Reconcile both regression slopes, units and R² with Figure S3 and the corresponding Figure S2 cells.
- Verify the extraction and the reported fractions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pasture_soil.yaml; Native identity and source attestation | supports | The investigators identify the sampling sites as extensive cattle pastures and describe the collection depth and compositing of their soils. |
| E2 | https://doi.org/10.1021/acs.jafc.4c12513; Materials and Methods, farm, soil and grass sampling; acid digestion for ICP-MS | supports | Investigators sampled eight beef pastures in the southern Brazilian Amazon during the October 2021–March 2022 rainy season. Each of the 24 surface-soil composites combined three subsamples from 0–20 cm. Soil and grass were sampled on the farms. Soil Hg and Se were measured after acid digestion. |
| E3 | https://doi.org/10.1021/acs.jafc.4c12513; Results, soil trace-element concentrations, Figure 2 and Figure S1 | supports | Acid digestion and ICP-MS yielded pseudototal soil concentrations. Separate Mehlich-1 extractions yielded mean ± SD concentrations of Fe 81.71 ± 13.57, Mn 21.53 ± 13.11, Zn 0.58 ± 0.21 and Cu 0.57 ± 0.36 mg/kg. |
| E4 | https://doi.org/10.1021/acs.jafc.4c12513; Results, Mehlich-1 and pseudototal concentrations following Figure 2 | supports | The extractable fractions averaged 0.3 ± 0.2% of pseudototal Fe, 10.8 ± 3.0% of Mn, 3.6 ± 1.3% of Zn and 8.1 ± 5.1% of Cu (mean ± SD). |
| E5 | https://doi.org/10.1021/acs.jafc.4c12513.s001; Supporting Information, Figures S2 and S3A, pages 11–12, mercury axes and fitted line | supports | Figure S2 gives a correlation of 0.94 between soil and grass mercury. In Figure S3A, grass Hg = 0.7322 + 0.0109 × soil Hg (both in µg/kg), with R² = 0.88. The main text reports P &lt; 0.001. Farm VI supplied the upper cluster. |
| E6 | https://doi.org/10.1021/acs.jafc.4c12513.s001; Supporting Information, Figures S2 and S3B, pages 11–12, selenium axes and fitted line | supports | Figure S2 gives a correlation of 0.91 between soil and grass selenium. Figure S3B gives grass Se = −2.0805 + 0.1852 × soil Se (both in µg/kg), with R² = 0.83. The main text reports P &lt; 0.001. Farm II supplied the upper cluster. |

## Limits And Additional Notes

- Multiple samples came from each farm. The slopes describe covariance in this survey and cannot establish a transport rate or distinguish between uptake routes.
- Commercial meat sampled later came from markets and cannot be linked to individual soil composites.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T061356Z-southern-amazon-pasture-soil-and-beef-tissue-elements
kind: record
repository: CultureBotAI/HabitatMech
title: Soil trace elements and grass concentrations on eight southern Amazon beef
  pastures
started_at: '2026-12-18T06:12:18.931837Z'
finished_at: '2026-12-18T06:13:56.826334Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the methods and results with the supporting figures,
    checked the axes and fitted lines, and distinguished the market and farm sampling.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The study quantified extractable and pseudototal soil pools and reported
  positive soil–grass mercury and selenium associations on eight pastures.
source:
  git_revision: df87c1f7df2547ce5675c762c8cb904c628512dc
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/pasture_soil.yaml
    sha256: e8f4c5cfb773447b5fa79c0195f6945720e6a09fbe3239af07581a8fa77073ed
    role: target
  - path: reviews/structured/20261217T214744Z-wexford-pasture-soil-phosphorus-and-microbial-biomass/review.yaml
    sha256: a03f7306449d4ded7e737a70b33896139c27fc4ddaff158aa5859f43265d4331
    role: context
targets:
- target_id: ENVO:00005773
  label: pasture soil
  path: data/habitats/terrestrial/pasture_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
scope:
  description: Surface pasture soil, extractable and pseudototal elements, and soil–grass
    concentration relationships on eight farms.
  selection: The investigators identify the sampling sites as extensive cattle pastures
    and describe the collection depth and compositing of their soils.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005773
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pasture_soil.yaml
  locator: Native identity and source attestation
  summary: The investigators identify the sampling sites as extensive cattle pastures
    and describe the collection depth and compositing of their soils.
  snapshot_sha256: e8f4c5cfb773447b5fa79c0195f6945720e6a09fbe3239af07581a8fa77073ed
  accessed_at: '2026-12-18T06:13:56.826334Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1021/acs.jafc.4c12513
  locator: Materials and Methods, farm, soil and grass sampling; acid digestion for
    ICP-MS
  summary: Investigators sampled eight beef pastures in the southern Brazilian Amazon
    during the October 2021–March 2022 rainy season. Each of the 24 surface-soil composites
    combined three subsamples from 0–20 cm. Soil and grass were sampled on the farms.
    Soil Hg and Se were measured after acid digestion.
  snapshot_sha256: f8151dcfebb726c5d8dc5dd52cb7e89dcb4291b44a78b865c140f9e90efc52b9
  accessed_at: '2026-12-18T06:13:56.826334Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1021/acs.jafc.4c12513
  locator: Results, soil trace-element concentrations, Figure 2 and Figure S1
  summary: Acid digestion and ICP-MS yielded pseudototal soil concentrations. Separate
    Mehlich-1 extractions yielded mean ± SD concentrations of Fe 81.71 ± 13.57, Mn
    21.53 ± 13.11, Zn 0.58 ± 0.21 and Cu 0.57 ± 0.36 mg/kg.
  snapshot_sha256: f8151dcfebb726c5d8dc5dd52cb7e89dcb4291b44a78b865c140f9e90efc52b9
  accessed_at: '2026-12-18T06:13:56.826334Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1021/acs.jafc.4c12513
  locator: Results, Mehlich-1 and pseudototal concentrations following Figure 2
  summary: The extractable fractions averaged 0.3 ± 0.2% of pseudototal Fe, 10.8 ±
    3.0% of Mn, 3.6 ± 1.3% of Zn and 8.1 ± 5.1% of Cu (mean ± SD).
  snapshot_sha256: f8151dcfebb726c5d8dc5dd52cb7e89dcb4291b44a78b865c140f9e90efc52b9
  accessed_at: '2026-12-18T06:13:56.826334Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1021/acs.jafc.4c12513.s001
  locator: Supporting Information, Figures S2 and S3A, pages 11–12, mercury axes and
    fitted line
  summary: Figure S2 gives a correlation of 0.94 between soil and grass mercury. In
    Figure S3A, grass Hg = 0.7322 + 0.0109 × soil Hg (both in µg/kg), with R² = 0.88.
    The main text reports P < 0.001. Farm VI supplied the upper cluster.
  snapshot_sha256: d28c5167357aa674a509c8f33b3073716c1c9b9faaf8cbbec5bd3dc9bc0f01c9
  accessed_at: '2026-12-18T06:13:56.826334Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1021/acs.jafc.4c12513.s001
  locator: Supporting Information, Figures S2 and S3B, pages 11–12, selenium axes
    and fitted line
  summary: Figure S2 gives a correlation of 0.91 between soil and grass selenium.
    Figure S3B gives grass Se = −2.0805 + 0.1852 × soil Se (both in µg/kg), with R²
    = 0.83. The main text reports P < 0.001. Farm II supplied the upper cluster.
  snapshot_sha256: d28c5167357aa674a509c8f33b3073716c1c9b9faaf8cbbec5bd3dc9bc0f01c9
  accessed_at: '2026-12-18T06:13:56.826334Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/pasture_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/southern-amazon-pasture-soil-and-beef-tissue-elements/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/southern-amazon-pasture-soil-and-beef-tissue-elements/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/southern-amazon-pasture-soil-and-beef-tissue-elements/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Pasture-soil element pools and mercury and selenium concentrations in grass
  outcome: supported
  summary: Investigators sampled eight beef pastures in the southern Brazilian Amazon
    during the October 2021–March 2022 rainy season. Each of the 24 surface-soil composites
    combined three subsamples from 0–20 cm. Soil and grass were sampled on the farms.
    Soil Hg and Se were measured after acid digestion. Acid digestion and ICP-MS yielded
    pseudototal soil concentrations. Separate Mehlich-1 extractions yielded mean ±
    SD concentrations of Fe 81.71 ± 13.57, Mn 21.53 ± 13.11, Zn 0.58 ± 0.21 and Cu
    0.57 ± 0.36 mg/kg. The extractable fractions averaged 0.3 ± 0.2% of pseudototal
    Fe, 10.8 ± 3.0% of Mn, 3.6 ± 1.3% of Zn and 8.1 ± 5.1% of Cu (mean ± SD). Figure
    S2 gives a correlation of 0.94 between soil and grass mercury. In Figure S3A,
    grass Hg = 0.7322 + 0.0109 × soil Hg (both in µg/kg), with R² = 0.88. The main
    text reports P < 0.001. Farm VI supplied the upper cluster. Figure S2 gives a
    correlation of 0.91 between soil and grass selenium. Figure S3B gives grass Se
    = −2.0805 + 0.1852 × soil Se (both in µg/kg), with R² = 0.83. The main text reports
    P < 0.001. Farm II supplied the upper cluster.
  target_ids:
  - ENVO:00005773
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: southern-amazon-pasture-soil-and-beef-tissue-elements
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The pasture-soil record lacks the measured soil extraction contrasts and
    farm soil–grass relationships
  description: Investigators sampled eight beef pastures in the southern Brazilian
    Amazon during the October 2021–March 2022 rainy season. Each of the 24 surface-soil
    composites combined three subsamples from 0–20 cm. Soil and grass were sampled
    on the farms. Soil Hg and Se were measured after acid digestion. Acid digestion
    and ICP-MS yielded pseudototal soil concentrations. Separate Mehlich-1 extractions
    yielded mean ± SD concentrations of Fe 81.71 ± 13.57, Mn 21.53 ± 13.11, Zn 0.58
    ± 0.21 and Cu 0.57 ± 0.36 mg/kg. The extractable fractions averaged 0.3 ± 0.2%
    of pseudototal Fe, 10.8 ± 3.0% of Mn, 3.6 ± 1.3% of Zn and 8.1 ± 5.1% of Cu (mean
    ± SD). Figure S2 gives a correlation of 0.94 between soil and grass mercury. In
    Figure S3A, grass Hg = 0.7322 + 0.0109 × soil Hg (both in µg/kg), with R² = 0.88.
    The main text reports P < 0.001. Farm VI supplied the upper cluster. Figure S2
    gives a correlation of 0.91 between soil and grass selenium. Figure S3B gives
    grass Se = −2.0805 + 0.1852 × soil Se (both in µg/kg), with R² = 0.83. The main
    text reports P < 0.001. Farm II supplied the upper cluster.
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
  - ENVO:00005773
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the soil assays and two observational regressions alongside the
    five existing graphs.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the composite count, depth and dates.
  - Reconcile both regression slopes, units and R² with Figure S3 and the corresponding
    Figure S2 cells.
  - Verify the extraction and the reported fractions.
  target_ids:
  - ENVO:00005773
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
limitations:
- Multiple samples came from each farm. The slopes describe covariance in this survey
  and cannot establish a transport rate or distinguish between uptake routes.
- Commercial meat sampled later came from markets and cannot be linked to individual
  soil composites.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T214744Z-wexford-pasture-soil-phosphorus-and-microbial-biomass
  relationship: The preceding review assessed a separate pasture-soil experiment in
    Wexford.
```
