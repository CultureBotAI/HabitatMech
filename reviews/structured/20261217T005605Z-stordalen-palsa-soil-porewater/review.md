# Water content and porewater chemistry with depth in intact palsa soil

- Review: 20261217T005605Z-stordalen-palsa-soil-porewater
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:54:31.507467Z
- Finished UTC: 2026-12-17T00:56:05.994697Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At one intact palsa in Stordalen Mire, the organic active layer held more water at 30 cm than at 10 cm. Deeper pore water had lower electrical conductivity, higher pH and a higher mean iron concentration across the sampled depths.

## Scope And Provenance

Seasonally thawed organic soil inside the intact palsa at Stordalen Mire in the 2021 field campaign.

Selection: The habitat is an organic soil profile on a mound underlain by permafrost. The independent field case substantiates the named habitat; the historical GOLD path and native membership remain separate.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5d62bbf9d5000725fea9575428aee4265890c191.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a369c928f0 | data/habitats/terrestrial/palsa_soil.yaml | generated | palsa soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.a369c928f0 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.a369c928f0 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.a369c928f0 | The native validation passed. |

## Scientific And Domain Assessments

### Within-site depth profiles of intact palsa soil water and aqueous chemistry

evidence: supported. Targets: habitatmech:GOLD.a369c928f0.

In 2021 two described profiles in the intact lichen-covered palsa at Stordalen Mire, Sweden, consisted of organic soil down to 45 cm. The mean probed thaw depth was 49 cm. Water-content sensors lay at 10 and 30 cm; pore water was drawn at 10, 30 and 45 cm from three locations within the same site. At the intact palsa, mean volumetric water contents at 10 and 30 cm were 0.404 and 0.496 m³/m³ (pooled SD 0.047 and 0.086). These are means of readings from three sensors per depth every ten minutes from September 20 through October 7, 2021. Each depth had 7,776 readings across 2,592 time points. Porewater electrical conductivity averaged about 73, 57 and 39 µS/cm at 10, 30 and 45 cm. The archived chemistry sheet has 18 determinations at each depth, across three locations on six collection rounds. Section 3.2 prints 17 at 10 cm and 18 at 45 cm, with the same rounded endpoint means. Mean porewater pH increased from 3.83 at 10 cm to 3.99 at 30 cm and 4.24 at 45 cm in the deposited intact-site samples. The means summarize 18 measurements per depth across three locations and six sampling rounds. Measured Fe in recovered pore water averaged 0.028, 1.14 and 1.82 mg/L at 10, 30 and 45 cm. The three means use 15, 18 and 18 reported concentrations from the same three locations and six rounds. The elemental analysis did not separate Fe oxidation states.

## Findings

### F1: Field measurements document porewater geochemistry inside an intact palsa

minor / open / confirmed; issue key: stordalen-palsa-soil-porewater.

In 2021 two described profiles in the intact lichen-covered palsa at Stordalen Mire, Sweden, consisted of organic soil down to 45 cm. The mean probed thaw depth was 49 cm. Water-content sensors lay at 10 and 30 cm; pore water was drawn at 10, 30 and 45 cm from three locations within the same site. At the intact palsa, mean volumetric water contents at 10 and 30 cm were 0.404 and 0.496 m³/m³ (pooled SD 0.047 and 0.086). These are means of readings from three sensors per depth every ten minutes from September 20 through October 7, 2021. Each depth had 7,776 readings across 2,592 time points. Porewater electrical conductivity averaged about 73, 57 and 39 µS/cm at 10, 30 and 45 cm. The archived chemistry sheet has 18 determinations at each depth, across three locations on six collection rounds. Section 3.2 prints 17 at 10 cm and 18 at 45 cm, with the same rounded endpoint means. Mean porewater pH increased from 3.83 at 10 cm to 3.99 at 30 cm and 4.24 at 45 cm in the deposited intact-site samples. The means summarize 18 measurements per depth across three locations and six sampling rounds. Measured Fe in recovered pore water averaged 0.028, 1.14 and 1.82 mg/L at 10, 30 and 45 cm. The three means use 15, 18 and 18 reported concentrations from the same three locations and six rounds. The elemental analysis did not separate Fe oxidation states.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Stordalen intact-palsa soil profile, with measured volumetric water content and three-depth porewater pH, electrical conductivity and iron.

- Confirm the intact palsa, seasonally thawed organic horizon, depths and two earlier graph identities.
- Recalculate the water, pH, conductivity and iron means from the published data and retain paper–data discrepancies.
- Preserve the two prior graph and history blocks, validate the generated owner, source references, and scoped history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/palsa_soil.yaml; Native identity and source attestation | supports | The habitat is an organic soil profile on a mound underlain by permafrost. The independent field case substantiates the named habitat; the historical GOLD path and native membership remain separate. |
| E2 | https://doi.org/10.1002/ppp.70018; Methods §2.2 and Results §3.1, intact palsa and Figure 2 | supports | In 2021 two described profiles in the intact lichen-covered palsa at Stordalen Mire, Sweden, consisted of organic soil down to 45 cm. The mean probed thaw depth was 49 cm. Water-content sensors lay at 10 and 30 cm; pore water was drawn at 10, 30 and 45 cm from three locations within the same site. |
| E3 | https://doi.org/10.14428/DVN/9F4TND; Data v1.0, DATA_PhysicalParameters.xlsx, TEROS_Palsa, September 20 through October 7 | supports | At the intact palsa, mean volumetric water contents at 10 and 30 cm were 0.404 and 0.496 m³/m³ (pooled SD 0.047 and 0.086). These are means of readings from three sensors per depth every ten minutes from September 20 through October 7, 2021. Each depth had 7,776 readings across 2,592 time points. |
| E4 | https://doi.org/10.14428/DVN/9F4TND; Data v1.0, DATA_Chemistry.xlsx, Soil pore water chemistry, Palsa, conductivity | supports | Porewater electrical conductivity averaged about 73, 57 and 39 µS/cm at 10, 30 and 45 cm. The archived chemistry sheet has 18 determinations at each depth, across three locations on six collection rounds. Section 3.2 prints 17 at 10 cm and 18 at 45 cm, with the same rounded endpoint means. |
| E5 | https://doi.org/10.14428/DVN/9F4TND; Data v1.0, DATA_Chemistry.xlsx, Soil pore water chemistry, Palsa, pH | supports | Mean porewater pH increased from 3.83 at 10 cm to 3.99 at 30 cm and 4.24 at 45 cm in the deposited intact-site samples. The means summarize 18 measurements per depth across three locations and six sampling rounds. |
| E6 | https://doi.org/10.14428/DVN/9F4TND; Data v1.0, DATA_Chemistry.xlsx, Soil pore water chemistry, Palsa, Fe | supports | Measured Fe in recovered pore water averaged 0.028, 1.14 and 1.82 mg/L at 10, 30 and 45 cm. The three means use 15, 18 and 18 reported concentrations from the same three locations and six rounds. The elemental analysis did not separate Fe oxidation states. |

## Limits And Additional Notes

- One intact palsa was selected using vegetation and thaw depth. The three within-site sampling locations and repeated monitoring do not provide independent palsa sites or demonstrate temporal degradation. Two profiles confirmed organic material down to 45 cm.
- Methods §2.2 says the capacitance probes logged at ten-minute intervals, while the Figure 2 caption says five minutes. The original physical workbook confirms ten minutes. The 7,776 values per depth refer to three sensors over 2,592 time points. The SD summarizes readings and does not estimate variability among independent sites.
- The paper gives September 20–October 7, 2021 as the field campaign. The chemistry workbook labels the first of its six collection rounds September 19. The data contain 18 determinations for pH and conductivity at each depth, while Results §3.2 reports 17 upper conductivity observations and 53 pH observations overall. The archived samples determine the reported three-depth means.
- Porewater pH, conductivity and elemental Fe are measured properties of the recovered liquid. The intermediate and degraded sites have different vegetation, thaw and soil conditions. Iron speciation and organic complexation were modeled; there is no intact-site redox measurement, porewater discharge, soil Fe stock change or direct test of an iron-release mechanism.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T005605Z-stordalen-palsa-soil-porewater
kind: record
repository: CultureBotAI/HabitatMech
title: Water content and porewater chemistry with depth in intact palsa soil
started_at: '2026-12-17T00:54:31.507467Z'
finished_at: '2026-12-17T00:56:05.994697Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the authors’ field methods and observations, checked both
    archive workbook checksums and independently recomputed means from the palsa sheets.
    A separate curator checked the paper and its design qualifications.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At one intact palsa in Stordalen Mire, the organic active layer held more
  water at 30 cm than at 10 cm. Deeper pore water had lower electrical conductivity,
  higher pH and a higher mean iron concentration across the sampled depths.
source:
  git_revision: 5d62bbf9d5000725fea9575428aee4265890c191
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/palsa_soil.yaml
    sha256: 15c56ab7f7f7d48ceecdc4010300c6d4c0eece9bad2a873110cdd1adecc4aeee
    role: target
  - path: reviews/structured/20261215T233654Z-kilpisjarvi-palsa-soil-thaw/review.yaml
    sha256: 9a3eb2fafc9a3b4860b507f5aca59ebeb961f56863a68a71cd4dd54050aed3f9
    role: context
targets:
- target_id: habitatmech:GOLD.a369c928f0
  label: palsa soil
  path: data/habitats/terrestrial/palsa_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa_soil.yaml
    role: Authoritative study graph
scope:
  description: Seasonally thawed organic soil inside the intact palsa at Stordalen
    Mire in the 2021 field campaign.
  selection: The habitat is an organic soil profile on a mound underlain by permafrost.
    The independent field case substantiates the named habitat; the historical GOLD
    path and native membership remain separate.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a369c928f0
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/palsa_soil.yaml
  locator: Native identity and source attestation
  summary: The habitat is an organic soil profile on a mound underlain by permafrost.
    The independent field case substantiates the named habitat; the historical GOLD
    path and native membership remain separate.
  snapshot_sha256: 15c56ab7f7f7d48ceecdc4010300c6d4c0eece9bad2a873110cdd1adecc4aeee
  accessed_at: '2026-12-17T00:56:05.994697Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/ppp.70018
  locator: Methods §2.2 and Results §3.1, intact palsa and Figure 2
  summary: In 2021 two described profiles in the intact lichen-covered palsa at Stordalen
    Mire, Sweden, consisted of organic soil down to 45 cm. The mean probed thaw depth
    was 49 cm. Water-content sensors lay at 10 and 30 cm; pore water was drawn at
    10, 30 and 45 cm from three locations within the same site.
  snapshot_sha256: aa76822cfd18afd472a3088bd7fe222160f236f3265092d1aa2969f1411fbf60
  accessed_at: '2026-12-17T00:56:05.994697Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.14428/DVN/9F4TND
  locator: Data v1.0, DATA_PhysicalParameters.xlsx, TEROS_Palsa, September 20 through
    October 7
  summary: At the intact palsa, mean volumetric water contents at 10 and 30 cm were
    0.404 and 0.496 m³/m³ (pooled SD 0.047 and 0.086). These are means of readings
    from three sensors per depth every ten minutes from September 20 through October
    7, 2021. Each depth had 7,776 readings across 2,592 time points.
  snapshot_sha256: 947430c6c44fa19147407eff12fb7209e1aaa4f89db4371dc4a89f7556bcb0bd
  accessed_at: '2026-12-17T00:56:05.994697Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.14428/DVN/9F4TND
  locator: Data v1.0, DATA_Chemistry.xlsx, Soil pore water chemistry, Palsa, conductivity
  summary: Porewater electrical conductivity averaged about 73, 57 and 39 µS/cm at
    10, 30 and 45 cm. The archived chemistry sheet has 18 determinations at each depth,
    across three locations on six collection rounds. Section 3.2 prints 17 at 10 cm
    and 18 at 45 cm, with the same rounded endpoint means.
  snapshot_sha256: 531b5fe768ed247e2e8cb5861c6f386498b6413f4632beca6716231075c97711
  accessed_at: '2026-12-17T00:56:05.994697Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.14428/DVN/9F4TND
  locator: Data v1.0, DATA_Chemistry.xlsx, Soil pore water chemistry, Palsa, pH
  summary: Mean porewater pH increased from 3.83 at 10 cm to 3.99 at 30 cm and 4.24
    at 45 cm in the deposited intact-site samples. The means summarize 18 measurements
    per depth across three locations and six sampling rounds.
  snapshot_sha256: 531b5fe768ed247e2e8cb5861c6f386498b6413f4632beca6716231075c97711
  accessed_at: '2026-12-17T00:56:05.994697Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.14428/DVN/9F4TND
  locator: Data v1.0, DATA_Chemistry.xlsx, Soil pore water chemistry, Palsa, Fe
  summary: Measured Fe in recovered pore water averaged 0.028, 1.14 and 1.82 mg/L
    at 10, 30 and 45 cm. The three means use 15, 18 and 18 reported concentrations
    from the same three locations and six rounds. The elemental analysis did not separate
    Fe oxidation states.
  snapshot_sha256: 531b5fe768ed247e2e8cb5861c6f386498b6413f4632beca6716231075c97711
  accessed_at: '2026-12-17T00:56:05.994697Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/palsa_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a369c928f0
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/stordalen-palsa-soil-porewater/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a369c928f0
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/stordalen-palsa-soil-porewater/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/stordalen-palsa-soil-porewater/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a369c928f0
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Within-site depth profiles of intact palsa soil water and aqueous chemistry
  outcome: supported
  summary: In 2021 two described profiles in the intact lichen-covered palsa at Stordalen
    Mire, Sweden, consisted of organic soil down to 45 cm. The mean probed thaw depth
    was 49 cm. Water-content sensors lay at 10 and 30 cm; pore water was drawn at
    10, 30 and 45 cm from three locations within the same site. At the intact palsa,
    mean volumetric water contents at 10 and 30 cm were 0.404 and 0.496 m³/m³ (pooled
    SD 0.047 and 0.086). These are means of readings from three sensors per depth
    every ten minutes from September 20 through October 7, 2021. Each depth had 7,776
    readings across 2,592 time points. Porewater electrical conductivity averaged
    about 73, 57 and 39 µS/cm at 10, 30 and 45 cm. The archived chemistry sheet has
    18 determinations at each depth, across three locations on six collection rounds.
    Section 3.2 prints 17 at 10 cm and 18 at 45 cm, with the same rounded endpoint
    means. Mean porewater pH increased from 3.83 at 10 cm to 3.99 at 30 cm and 4.24
    at 45 cm in the deposited intact-site samples. The means summarize 18 measurements
    per depth across three locations and six sampling rounds. Measured Fe in recovered
    pore water averaged 0.028, 1.14 and 1.82 mg/L at 10, 30 and 45 cm. The three means
    use 15, 18 and 18 reported concentrations from the same three locations and six
    rounds. The elemental analysis did not separate Fe oxidation states.
  target_ids:
  - habitatmech:GOLD.a369c928f0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: stordalen-palsa-soil-porewater
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field measurements document porewater geochemistry inside an intact palsa
  description: In 2021 two described profiles in the intact lichen-covered palsa at
    Stordalen Mire, Sweden, consisted of organic soil down to 45 cm. The mean probed
    thaw depth was 49 cm. Water-content sensors lay at 10 and 30 cm; pore water was
    drawn at 10, 30 and 45 cm from three locations within the same site. At the intact
    palsa, mean volumetric water contents at 10 and 30 cm were 0.404 and 0.496 m³/m³
    (pooled SD 0.047 and 0.086). These are means of readings from three sensors per
    depth every ten minutes from September 20 through October 7, 2021. Each depth
    had 7,776 readings across 2,592 time points. Porewater electrical conductivity
    averaged about 73, 57 and 39 µS/cm at 10, 30 and 45 cm. The archived chemistry
    sheet has 18 determinations at each depth, across three locations on six collection
    rounds. Section 3.2 prints 17 at 10 cm and 18 at 45 cm, with the same rounded
    endpoint means. Mean porewater pH increased from 3.83 at 10 cm to 3.99 at 30 cm
    and 4.24 at 45 cm in the deposited intact-site samples. The means summarize 18
    measurements per depth across three locations and six sampling rounds. Measured
    Fe in recovered pore water averaged 0.028, 1.14 and 1.82 mg/L at 10, 30 and 45
    cm. The three means use 15, 18 and 18 reported concentrations from the same three
    locations and six rounds. The elemental analysis did not separate Fe oxidation
    states.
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
  - habitatmech:GOLD.a369c928f0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Stordalen intact-palsa soil profile, with measured volumetric
    water content and three-depth porewater pH, electrical conductivity and iron.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the intact palsa, seasonally thawed organic horizon, depths and two earlier
    graph identities.
  - Recalculate the water, pH, conductivity and iron means from the published data
    and retain paper–data discrepancies.
  - Preserve the two prior graph and history blocks, validate the generated owner,
    source references, and scoped history.
  target_ids:
  - habitatmech:GOLD.a369c928f0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa_soil.yaml
    role: Authoritative study graph
limitations:
- One intact palsa was selected using vegetation and thaw depth. The three within-site
  sampling locations and repeated monitoring do not provide independent palsa sites
  or demonstrate temporal degradation. Two profiles confirmed organic material down
  to 45 cm.
- Methods §2.2 says the capacitance probes logged at ten-minute intervals, while the
  Figure 2 caption says five minutes. The original physical workbook confirms ten
  minutes. The 7,776 values per depth refer to three sensors over 2,592 time points.
  The SD summarizes readings and does not estimate variability among independent sites.
- The paper gives September 20–October 7, 2021 as the field campaign. The chemistry
  workbook labels the first of its six collection rounds September 19. The data contain
  18 determinations for pH and conductivity at each depth, while Results §3.2 reports
  17 upper conductivity observations and 53 pH observations overall. The archived
  samples determine the reported three-depth means.
- Porewater pH, conductivity and elemental Fe are measured properties of the recovered
  liquid. The intermediate and degraded sites have different vegetation, thaw and
  soil conditions. Iron speciation and organic complexation were modeled; there is
  no intact-site redox measurement, porewater discharge, soil Fe stock change or direct
  test of an iron-release mechanism.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T233654Z-kilpisjarvi-palsa-soil-thaw
  relationship: Previous studies tested litter effects on soil CO2 and thaw effects
    on nitrous oxide in recovered palsa peat. This field study measures water content
    and its associated porewater chemistry in place within the thawed organic horizon.
```
