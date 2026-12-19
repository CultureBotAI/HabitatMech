# Substrate-derived carbon dioxide from bulk and root-adhering soil in the Bukit Soeharto tropical forest A horizon

- Review: 20261219T215130Z-bukit-soeharto-forest-a-horizon-traced-organic-acid-mineralization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T21:50:21.151290Z
- Finished UTC: 2026-12-19T21:51:30.505511Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In both forest settings root-adhering A-horizon soil mineralized added malate more rapidly than bulk soil. Greater oxalate mineralization in root-adhering soil was confined to the dipterocarp setting. Glucose, acetate and citrate showed no detected difference between soil fractions.

## Scope And Provenance

Methods, Soil sampling and Mineralization kinetics, and Figure 4. Soil adhering closely to fine roots and bulk soil outside the rooting area were separated within the 0–10 cm A-horizon samples. The authors added individually labelled substrates to field-moist portions and measured first-hour ¹⁴CO₂ production. Rates are expressed as nmol of substrate mineralized per g dry soil per hour. The plotted equilibrium concentrations account for soil water and sorption.

Selection: Fujii, Hayakawa and Sukartiningsih sampled the 0–10 cm mineral A horizon in dipterocarp and pioneer Macaranga forest at Bukit Soeharto, East Kalimantan, in August 2012. Each vegetation setting supplied five 20 × 20 m plots. Three pits per plot supplied a composite. The earlier 2014–2015 seasonal microbial-biomass study sampled the upper 5 cm.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f9408bbc3b70b391dc3be0bc1ea9e4bdbc72b803.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.160a1f9808 | data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml | generated | tropical forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.160a1f9808 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.160a1f9808 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.160a1f9808 | The native validation passed. |

## Scientific And Domain Assessments

### Substrate-derived carbon dioxide from bulk and root-adhering soil in the Bukit Soeharto tropical forest A horizon

evidence: supported. Targets: habitatmech:GOLD.160a1f9808.

In both forest settings root-adhering A-horizon soil mineralized added malate more rapidly than bulk soil. Greater oxalate mineralization in root-adhering soil was confined to the dipterocarp setting. Glucose, acetate and citrate showed no detected difference between soil fractions. Figure 4, dipterocarp forest, and Dryad Data S3, rows 25 and 32. Under labelled malate addition, root-adhering soil had greater malate mineralization than bulk soil. At estimated equilibrium malate concentrations of 52.59 and 48.99 µM, respectively, the deposited mean rates were 65.57 and 27.72 nmol substrate g⁻¹ dry soil h⁻¹. Tests of these individual points were not reported.

## Findings

### F1: A-horizon substrate tracer comparison is missing

minor / open / confirmed; issue key: bukit-soeharto-forest-a-horizon-traced-organic-acid-mineralization.

In both forest settings root-adhering A-horizon soil mineralized added malate more rapidly than bulk soil. Greater oxalate mineralization in root-adhering soil was confined to the dipterocarp setting. Glucose, acetate and citrate showed no detected difference between soil fractions.

## Recommended Actions And Acceptance Checks

### ACT1

Add the A-horizon substrate tracer study with root-adhering and bulk soil comparisons.

- Preserve the five earlier graph and event blocks.
- Match the response and nulls to Figure 4 and the organic acid measurements in Dryad.
- Distinguish measured gas from tracer assimilation, fitted fluxes and estimated equilibrium concentration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml; Native habitat identity, GOLD path and five prior graphs | supports | Fujii, Hayakawa and Sukartiningsih sampled the 0–10 cm mineral A horizon in dipterocarp and pioneer Macaranga forest at Bukit Soeharto, East Kalimantan, in August 2012. Each vegetation setting supplied five 20 × 20 m plots. Three pits per plot supplied a composite. The earlier 2014–2015 seasonal microbial-biomass study sampled the upper 5 cm. |
| E2 | doi:10.21203/rs.3.rs-544741/v1; Authors’ preprint, Soil sampling and Mineralization kinetics, Figure 4 | supports | Methods, Soil sampling and Mineralization kinetics, and Figure 4. Soil adhering closely to fine roots and bulk soil outside the rooting area were separated within the 0–10 cm A-horizon samples. The authors added individually labelled substrates to field-moist portions and measured first-hour ¹⁴CO₂ production. Rates are expressed as nmol of substrate mineralized per g dry soil per hour. The plotted equilibrium concentrations account for soil water and sorption. |
| E3 | doi:10.1007/s11104-021-05132-3; Publisher Figure 4, paired forests and soil fractions | supports | In both forest settings root-adhering A-horizon soil mineralized added malate more rapidly than bulk soil. Greater oxalate mineralization in root-adhering soil was confined to the dipterocarp setting. Glucose, acetate and citrate showed no detected difference between soil fractions. |
| E4 | doi:10.5061/dryad.2z34tmpmg; Data S3, Dryad3 rows 12, 19, 25, 26, 32, 33 and 35 | supports | Figure 4, dipterocarp forest, and Dryad Data S3, rows 25 and 32. Under labelled malate addition, root-adhering soil had greater malate mineralization than bulk soil. At estimated equilibrium malate concentrations of 52.59 and 48.99 µM, respectively, the deposited mean rates were 65.57 and 27.72 nmol substrate g⁻¹ dry soil h⁻¹. Tests of these individual points were not reported. Figure 4, Macaranga forest, and Dryad Data S3, rows 12 and 19. Root-adhering soil also showed greater malate mineralization in this forest. At estimated equilibrium concentrations of 193.76 and 186.66 µM, root-adhering and bulk soil gave 74.10 and 44.23 nmol substrate g⁻¹ dry soil h⁻¹, respectively. The source measured carbon from added malate in CO₂. Figure 4 and Dryad Data S3, rows 26 and 33. Greater oxalate mineralization in root-adhering soil was reported in the dipterocarp forest only. At estimated equilibrium oxalate concentrations of 371.51 and 366.24 µM, the root-adhering and bulk means were 59.00 and 37.06 nmol substrate g⁻¹ dry soil h⁻¹. The Macaranga fractions had similar oxalate responses. The authors’ preprint describes standard errors of five replicates in Figure 4. Cell B35 of the deposited organic-acid workbook says its means have N = 3. Its dispersion convention and the reason for the different denominators are unspecified. The worksheet gives summary values. |
| E5 | reviews/structured/20261219T054935Z-kalimantan-tropical-forest-a-horizon-and-microbial-biomass/review.yaml; Earlier seasonal biomass measurements in 2014–2015 | supports | Fujii, Hayakawa and Sukartiningsih sampled the 0–10 cm mineral A horizon in dipterocarp and pioneer Macaranga forest at Bukit Soeharto, East Kalimantan, in August 2012. Each vegetation setting supplied five 20 × 20 m plots. Three pits per plot supplied a composite. The earlier 2014–2015 seasonal microbial-biomass study sampled the upper 5 cm. |

## Limits And Additional Notes

- Five plot composites per vegetation setting came from one landscape. The vegetation and the position of soil relative to roots were observed field conditions. The substrate additions took place in the laboratory.
- The authors’ preprint describes standard errors of five replicates in Figure 4. Cell B35 of the deposited organic-acid workbook says its means have N = 3. Its dispersion convention and the reason for the different denominators are unspecified. The worksheet gives summary values.
- The tracer measures substrate carbon recovered as CO₂. It supplies no measurement of tracer assimilation into microbial biomass and no matched sterile comparison for the gas outcome. Fumigated soils supplied a separate sorption assay.
- Equilibrium solution concentrations were calculated and differ slightly between fractions. The fitted maximum rates and half-saturation constants, field flux estimates and putative microbial malate production are separate analyses.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T215130Z-bukit-soeharto-forest-a-horizon-traced-organic-acid-mineralization
kind: record
repository: CultureBotAI/HabitatMech
title: Substrate-derived carbon dioxide from bulk and root-adhering soil in the Bukit
  Soeharto tropical forest A horizon
started_at: '2026-12-19T21:50:21.151290Z'
finished_at: '2026-12-19T21:51:30.505511Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the authors’ manuscript, published Figure 4 and Dryad mineralization
    worksheet. A second reader checked the units, radiolabelled product, deposited
    data and the separate sorption series.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In both forest settings root-adhering A-horizon soil mineralized added malate
  more rapidly than bulk soil. Greater oxalate mineralization in root-adhering soil
  was confined to the dipterocarp setting. Glucose, acetate and citrate showed no
  detected difference between soil fractions.
source:
  git_revision: f9408bbc3b70b391dc3be0bc1ea9e4bdbc72b803
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
    sha256: 82b5a099762e57c5244418ef0cca34db17a53746be6032e02ae493bab614149e
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261219T054935Z-kalimantan-tropical-forest-a-horizon-and-microbial-biomass/review.yaml
    sha256: 392a5ac65ed4b33a34845731b8555c03273cb9054812b6aa7de132d228033784
    role: context
targets:
- target_id: habitatmech:GOLD.160a1f9808
  label: tropical forest soil A horizon
  path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: Methods, Soil sampling and Mineralization kinetics, and Figure 4. Soil
    adhering closely to fine roots and bulk soil outside the rooting area were separated
    within the 0–10 cm A-horizon samples. The authors added individually labelled
    substrates to field-moist portions and measured first-hour ¹⁴CO₂ production. Rates
    are expressed as nmol of substrate mineralized per g dry soil per hour. The plotted
    equilibrium concentrations account for soil water and sorption.
  selection: Fujii, Hayakawa and Sukartiningsih sampled the 0–10 cm mineral A horizon
    in dipterocarp and pioneer Macaranga forest at Bukit Soeharto, East Kalimantan,
    in August 2012. Each vegetation setting supplied five 20 × 20 m plots. Three pits
    per plot supplied a composite. The earlier 2014–2015 seasonal microbial-biomass
    study sampled the upper 5 cm.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.160a1f9808
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  locator: Native habitat identity, GOLD path and five prior graphs
  summary: Fujii, Hayakawa and Sukartiningsih sampled the 0–10 cm mineral A horizon
    in dipterocarp and pioneer Macaranga forest at Bukit Soeharto, East Kalimantan,
    in August 2012. Each vegetation setting supplied five 20 × 20 m plots. Three pits
    per plot supplied a composite. The earlier 2014–2015 seasonal microbial-biomass
    study sampled the upper 5 cm.
  snapshot_sha256: 82b5a099762e57c5244418ef0cca34db17a53746be6032e02ae493bab614149e
  accessed_at: '2026-12-19T21:51:30.505511Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: doi:10.21203/rs.3.rs-544741/v1
  locator: Authors’ preprint, Soil sampling and Mineralization kinetics, Figure 4
  summary: Methods, Soil sampling and Mineralization kinetics, and Figure 4. Soil
    adhering closely to fine roots and bulk soil outside the rooting area were separated
    within the 0–10 cm A-horizon samples. The authors added individually labelled
    substrates to field-moist portions and measured first-hour ¹⁴CO₂ production. Rates
    are expressed as nmol of substrate mineralized per g dry soil per hour. The plotted
    equilibrium concentrations account for soil water and sorption.
  snapshot_sha256: 64cee1a69b6cad5ba4d148f9d819fd2fedc38f6497c07b40a31aa96a75710581
  accessed_at: '2026-12-19T21:51:30.505511Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: doi:10.1007/s11104-021-05132-3
  locator: Publisher Figure 4, paired forests and soil fractions
  summary: In both forest settings root-adhering A-horizon soil mineralized added
    malate more rapidly than bulk soil. Greater oxalate mineralization in root-adhering
    soil was confined to the dipterocarp setting. Glucose, acetate and citrate showed
    no detected difference between soil fractions.
  snapshot_sha256: 8ae5605e0a07fd9e0e336a40fcfb65c6578084176cb8c2bbd2168d3c6c9a5e76
  accessed_at: '2026-12-19T21:51:30.505511Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: doi:10.5061/dryad.2z34tmpmg
  locator: Data S3, Dryad3 rows 12, 19, 25, 26, 32, 33 and 35
  summary: Figure 4, dipterocarp forest, and Dryad Data S3, rows 25 and 32. Under
    labelled malate addition, root-adhering soil had greater malate mineralization
    than bulk soil. At estimated equilibrium malate concentrations of 52.59 and 48.99
    µM, respectively, the deposited mean rates were 65.57 and 27.72 nmol substrate
    g⁻¹ dry soil h⁻¹. Tests of these individual points were not reported. Figure 4,
    Macaranga forest, and Dryad Data S3, rows 12 and 19. Root-adhering soil also showed
    greater malate mineralization in this forest. At estimated equilibrium concentrations
    of 193.76 and 186.66 µM, root-adhering and bulk soil gave 74.10 and 44.23 nmol
    substrate g⁻¹ dry soil h⁻¹, respectively. The source measured carbon from added
    malate in CO₂. Figure 4 and Dryad Data S3, rows 26 and 33. Greater oxalate mineralization
    in root-adhering soil was reported in the dipterocarp forest only. At estimated
    equilibrium oxalate concentrations of 371.51 and 366.24 µM, the root-adhering
    and bulk means were 59.00 and 37.06 nmol substrate g⁻¹ dry soil h⁻¹. The Macaranga
    fractions had similar oxalate responses. The authors’ preprint describes standard
    errors of five replicates in Figure 4. Cell B35 of the deposited organic-acid
    workbook says its means have N = 3. Its dispersion convention and the reason for
    the different denominators are unspecified. The worksheet gives summary values.
  snapshot_sha256: 276a8137941e33bd39e8c9511b0c4b3a7406c72d4b408da66be756693fc6732c
  accessed_at: '2026-12-19T21:51:30.505511Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261219T054935Z-kalimantan-tropical-forest-a-horizon-and-microbial-biomass/review.yaml
  locator: Earlier seasonal biomass measurements in 2014–2015
  summary: Fujii, Hayakawa and Sukartiningsih sampled the 0–10 cm mineral A horizon
    in dipterocarp and pioneer Macaranga forest at Bukit Soeharto, East Kalimantan,
    in August 2012. Each vegetation setting supplied five 20 × 20 m plots. Three pits
    per plot supplied a composite. The earlier 2014–2015 seasonal microbial-biomass
    study sampled the upper 5 cm.
  snapshot_sha256: 392a5ac65ed4b33a34845731b8555c03273cb9054812b6aa7de132d228033784
  accessed_at: '2026-12-19T21:51:30.505511Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/bukit-soeharto-forest-a-horizon-traced-organic-acid-mineralization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/bukit-soeharto-forest-a-horizon-traced-organic-acid-mineralization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/bukit-soeharto-forest-a-horizon-traced-organic-acid-mineralization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Substrate-derived carbon dioxide from bulk and root-adhering soil in the
    Bukit Soeharto tropical forest A horizon
  outcome: supported
  summary: In both forest settings root-adhering A-horizon soil mineralized added
    malate more rapidly than bulk soil. Greater oxalate mineralization in root-adhering
    soil was confined to the dipterocarp setting. Glucose, acetate and citrate showed
    no detected difference between soil fractions. Figure 4, dipterocarp forest, and
    Dryad Data S3, rows 25 and 32. Under labelled malate addition, root-adhering soil
    had greater malate mineralization than bulk soil. At estimated equilibrium malate
    concentrations of 52.59 and 48.99 µM, respectively, the deposited mean rates were
    65.57 and 27.72 nmol substrate g⁻¹ dry soil h⁻¹. Tests of these individual points
    were not reported.
  target_ids:
  - habitatmech:GOLD.160a1f9808
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: bukit-soeharto-forest-a-horizon-traced-organic-acid-mineralization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A-horizon substrate tracer comparison is missing
  description: In both forest settings root-adhering A-horizon soil mineralized added
    malate more rapidly than bulk soil. Greater oxalate mineralization in root-adhering
    soil was confined to the dipterocarp setting. Glucose, acetate and citrate showed
    no detected difference between soil fractions.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.160a1f9808
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the A-horizon substrate tracer study with root-adhering and bulk
    soil comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the five earlier graph and event blocks.
  - Match the response and nulls to Figure 4 and the organic acid measurements in
    Dryad.
  - Distinguish measured gas from tracer assimilation, fitted fluxes and estimated
    equilibrium concentration.
  target_ids:
  - habitatmech:GOLD.160a1f9808
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- Five plot composites per vegetation setting came from one landscape. The vegetation
  and the position of soil relative to roots were observed field conditions. The substrate
  additions took place in the laboratory.
- The authors’ preprint describes standard errors of five replicates in Figure 4.
  Cell B35 of the deposited organic-acid workbook says its means have N = 3. Its dispersion
  convention and the reason for the different denominators are unspecified. The worksheet
  gives summary values.
- The tracer measures substrate carbon recovered as CO₂. It supplies no measurement
  of tracer assimilation into microbial biomass and no matched sterile comparison
  for the gas outcome. Fumigated soils supplied a separate sorption assay.
- Equilibrium solution concentrations were calculated and differ slightly between
  fractions. The fitted maximum rates and half-saturation constants, field flux estimates
  and putative microbial malate production are separate analyses.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T054935Z-kalimantan-tropical-forest-a-horizon-and-microbial-biomass
  relationship: follows_up
```
