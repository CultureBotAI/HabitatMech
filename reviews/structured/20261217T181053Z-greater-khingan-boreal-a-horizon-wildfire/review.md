# Review wildfire history and boreal forest A-horizon fungal markers and nutrients

- Review: 20261217T181053Z-greater-khingan-boreal-a-horizon-wildfire
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T18:07:15.172974Z
- Finished UTC: 2026-12-17T18:10:53.000261Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across paired burned and unburned stands, fungal ITS marker abundance in mineral A soil was lower at recently burned sites and higher at sites burned 16–30 years before sampling. Recently burned soils contained less organic carbon and total nitrogen, while extractable phosphorus was higher in every postfire group.

## Scope And Provenance

Assess the paired boreal forest mineral A-horizon survey and its fungal and nutrient observations.

Selection: Shen and colleagues sampled the 0–15 cm mineral A horizon in July 2015 in the Greater Khingan Mountains, China. Sixteen locations supplied paired A-horizon soils from a high-severity wildfire footprint and a nearby unburned forest. A seventeenth pair supplied organic horizon data only. The unburned forests were dominated by larch and had no known fire in the previous century.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 81ae0da362697ac729e03dfaa0d9c83429f2e2c5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.43959eab56 | data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml | generated | boreal forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |

## Scientific And Domain Assessments

### Fungal marker abundance and soil nutrients after severe wildfires in the Greater Khingan boreal forest

evidence: supported. Targets: habitatmech:GOLD.43959eab56.

Shen and colleagues sampled the 0–15 cm mineral A horizon in July 2015 in the Greater Khingan Mountains, China. Sixteen locations supplied paired A-horizon soils from a high-severity wildfire footprint and a nearby unburned forest. A seventeenth pair supplied organic horizon data only. The unburned forests were dominated by larch and had no known fire in the previous century. The unburned comparison lay 0.2–2.0 km from each burned site. Each condition at each location contributed three 50 × 50 m plots more than 100 m apart. Each plot sample combined 50 cores. The 0–7, 7–16 and 16–30 year postfire groups comprised five, six and five A-horizon site pairs, with 15, 18 and 15 plot samples per condition (supplemental Figure S1d–f). Different sites represent different times since fire. Relative to the matched unburned forest, fungal ITS marker abundance in burned A-horizon soil was 33% lower in the 0–7 year group and 224% higher in the 16–30 year group. Section Results reports these means and Figure 3 gives the paired response ratios. Marker abundance estimates DNA copy number. The trend in the bacterial marker over time had P = 0.07. Organic carbon concentration in the burned A horizon was on average 40% lower than at the matched unburned sites in the first 0–7 years. Its response ratio increased with years since fire across the chronosequence (slope 0.0149 per year, P &lt; 0.05). Total nitrogen concentration in burned A-horizon soil was on average 49% lower in the 0–7 year group. Its fitted response ratio over time had P = 0.08. The published comparison concerns concentrations in sampled soil. Extractable phosphorus in burned A-horizon soil exceeded the paired unburned reference in all three groups. Supplemental Figure S1d–f gives mean response ratios of approximately 2.31, 1.27 and 1.8 for 0–7, 7–16 and 16–30 years. Whiskers show 95% confidence intervals, and all three contrasts are marked P &lt; 0.05. Response ratios use the local unburned value as their denominator: (burned − unburned)/unburned. This survey compared different wildfire locations on one sampling campaign. The data resolve neither the trajectory of any single plot since its fire nor a direct effect of fungal abundance on soil nutrients. Carbon and nitrogen are concentrations rather than area-based stocks.

## Findings

### F1: Sixteen paired boreal locations support a mineral A-horizon wildfire chronosequence

minor / open / confirmed; issue key: greater-khingan-boreal-a-horizon-wildfire.

Across paired burned and unburned stands, fungal ITS marker abundance in mineral A soil was lower at recently burned sites and higher at sites burned 16–30 years before sampling. Recently burned soils contained less organic carbon and total nitrogen, while extractable phosphorus was higher in every postfire group.

## Recommended Actions And Acceptance Checks

### ACT1

Add the paired field evidence for A-horizon fungal marker abundance, organic carbon, total nitrogen and extractable phosphorus.

- Preserve the earlier two boreal A-horizon graphs and their history.
- Record the missing A-horizon site pair and the placement of plots within fire locations.
- Separate marker copy abundance and soil nutrient concentration from flux, stock and longitudinal recovery.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.43959eab56; Native boreal forest soil A-horizon identity and earlier studies. | supports | Shen and colleagues sampled the 0–15 cm mineral A horizon in July 2015 in the Greater Khingan Mountains, China. Sixteen locations supplied paired A-horizon soils from a high-severity wildfire footprint and a nearby unburned forest. A seventeenth pair supplied organic horizon data only. The unburned forests were dominated by larch and had no known fire in the previous century. |
| E2 | DOI:10.1021/acs.est.4c08790; Soil Sampling and Supporting Information Fig. S1d–f and Table S1. | supports | The unburned comparison lay 0.2–2.0 km from each burned site. Each condition at each location contributed three 50 × 50 m plots more than 100 m apart. Each plot sample combined 50 cores. The 0–7, 7–16 and 16–30 year postfire groups comprised five, six and five A-horizon site pairs, with 15, 18 and 15 plot samples per condition (supplemental Figure S1d–f). Different sites represent different times since fire. |
| E3 | DOI:10.1021/acs.est.4c08790; Results alongside Figs. 1 and 3, and Supporting Information Fig. S1d–f. | supports | Relative to the matched unburned forest, fungal ITS marker abundance in burned A-horizon soil was 33% lower in the 0–7 year group and 224% higher in the 16–30 year group. Section Results reports these means and Figure 3 gives the paired response ratios. Marker abundance estimates DNA copy number. The trend in the bacterial marker over time had P = 0.07. Organic carbon concentration in the burned A horizon was on average 40% lower than at the matched unburned sites in the first 0–7 years. Its response ratio increased with years since fire across the chronosequence (slope 0.0149 per year, P &lt; 0.05). Total nitrogen concentration in burned A-horizon soil was on average 49% lower in the 0–7 year group. Its fitted response ratio over time had P = 0.08. The published comparison concerns concentrations in sampled soil. Extractable phosphorus in burned A-horizon soil exceeded the paired unburned reference in all three groups. Supplemental Figure S1d–f gives mean response ratios of approximately 2.31, 1.27 and 1.8 for 0–7, 7–16 and 16–30 years. Whiskers show 95% confidence intervals, and all three contrasts are marked P &lt; 0.05. Response ratios use the local unburned value as their denominator: (burned − unburned)/unburned. This survey compared different wildfire locations on one sampling campaign. The data resolve neither the trajectory of any single plot since its fire nor a direct effect of fungal abundance on soil nutrients. Carbon and nitrogen are concentrations rather than area-based stocks. |
| E4 | 20261216T091453Z-finnish-boreal-a-horizon-nitrogen; Finnish boreal spruce A-horizon fertilization study. | supports | The earlier studies contain a laboratory substrate-respiration comparison and a Finnish field nitrogen addition. This chronosequence compares aggregate fungal markers and mineral-soil chemistry in burned and nearby unburned forests. |

## Limits And Additional Notes

- Response ratios use the local unburned value as their denominator: (burned − unburned)/unburned. This survey compared different wildfire locations on one sampling campaign. The data resolve neither the trajectory of any single plot since its fire nor a direct effect of fungal abundance on soil nutrients. Carbon and nitrogen are concentrations rather than area-based stocks.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T181053Z-greater-khingan-boreal-a-horizon-wildfire
kind: record
repository: CultureBotAI/HabitatMech
title: Review wildfire history and boreal forest A-horizon fungal markers and nutrients
started_at: '2026-12-17T18:07:15.172974Z'
finished_at: '2026-12-17T18:10:53.000261Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the Results for the A-horizon group, verified the
    plot counts and compartment in the ACS supplement, and distinguished community
    marker copies and nutrient concentrations from process rates. A second reader
    independently checked the source and stage-specific contrasts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across paired burned and unburned stands, fungal ITS marker abundance in
  mineral A soil was lower at recently burned sites and higher at sites burned 16–30
  years before sampling. Recently burned soils contained less organic carbon and total
  nitrogen, while extractable phosphorus was higher in every postfire group.
source:
  git_revision: 81ae0da362697ac729e03dfaa0d9c83429f2e2c5
  state: git_commit
  inputs:
  - path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    sha256: c27ebf49c57153c03288a8d0a837a0d3f5192a47bdd73929e36ff0fd0cd39191
    role: context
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
  - path: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
    sha256: 64a52ceb10d892e50a0ebf1e2ecdd0e1abb6586cc2d4b28f1121b6d72fb803e4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T091453Z-finnish-boreal-a-horizon-nitrogen/review.yaml
    sha256: fdda669b591e8139a0762df1da8935010c7a80657b29163a69ad851c4fb1bff9
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.43959eab56
  label: boreal forest soil A horizon
  path: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: Assess the paired boreal forest mineral A-horizon survey and its fungal
    and nutrient observations.
  selection: Shen and colleagues sampled the 0–15 cm mineral A horizon in July 2015
    in the Greater Khingan Mountains, China. Sixteen locations supplied paired A-horizon
    soils from a high-severity wildfire footprint and a nearby unburned forest. A
    seventeenth pair supplied organic horizon data only. The unburned forests were
    dominated by larch and had no known fire in the previous century.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.43959eab56
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.43959eab56
  locator: Native boreal forest soil A-horizon identity and earlier studies.
  summary: Shen and colleagues sampled the 0–15 cm mineral A horizon in July 2015
    in the Greater Khingan Mountains, China. Sixteen locations supplied paired A-horizon
    soils from a high-severity wildfire footprint and a nearby unburned forest. A
    seventeenth pair supplied organic horizon data only. The unburned forests were
    dominated by larch and had no known fire in the previous century.
  snapshot_sha256: 64a52ceb10d892e50a0ebf1e2ecdd0e1abb6586cc2d4b28f1121b6d72fb803e4
  accessed_at: '2026-12-17T18:10:53.000261Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1021/acs.est.4c08790
  locator: Soil Sampling and Supporting Information Fig. S1d–f and Table S1.
  summary: The unburned comparison lay 0.2–2.0 km from each burned site. Each condition
    at each location contributed three 50 × 50 m plots more than 100 m apart. Each
    plot sample combined 50 cores. The 0–7, 7–16 and 16–30 year postfire groups comprised
    five, six and five A-horizon site pairs, with 15, 18 and 15 plot samples per condition
    (supplemental Figure S1d–f). Different sites represent different times since fire.
  snapshot_sha256: dd672bbbe3f04bfd25f52e5a0075de197a82d83004e3809f9803761bd5c93d53
  accessed_at: '2026-12-17T18:10:53.000261Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1021/acs.est.4c08790
  locator: Results alongside Figs. 1 and 3, and Supporting Information Fig. S1d–f.
  summary: 'Relative to the matched unburned forest, fungal ITS marker abundance in
    burned A-horizon soil was 33% lower in the 0–7 year group and 224% higher in the
    16–30 year group. Section Results reports these means and Figure 3 gives the paired
    response ratios. Marker abundance estimates DNA copy number. The trend in the
    bacterial marker over time had P = 0.07. Organic carbon concentration in the burned
    A horizon was on average 40% lower than at the matched unburned sites in the first
    0–7 years. Its response ratio increased with years since fire across the chronosequence
    (slope 0.0149 per year, P < 0.05). Total nitrogen concentration in burned A-horizon
    soil was on average 49% lower in the 0–7 year group. Its fitted response ratio
    over time had P = 0.08. The published comparison concerns concentrations in sampled
    soil. Extractable phosphorus in burned A-horizon soil exceeded the paired unburned
    reference in all three groups. Supplemental Figure S1d–f gives mean response ratios
    of approximately 2.31, 1.27 and 1.8 for 0–7, 7–16 and 16–30 years. Whiskers show
    95% confidence intervals, and all three contrasts are marked P < 0.05. Response
    ratios use the local unburned value as their denominator: (burned − unburned)/unburned.
    This survey compared different wildfire locations on one sampling campaign. The
    data resolve neither the trajectory of any single plot since its fire nor a direct
    effect of fungal abundance on soil nutrients. Carbon and nitrogen are concentrations
    rather than area-based stocks.'
  snapshot_sha256: b2c5f55d3e7bf77019e49aa1cfb7544d29669fd8e4acc147685518dd75400bbc
  accessed_at: '2026-12-17T18:10:53.000261Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T091453Z-finnish-boreal-a-horizon-nitrogen
  locator: Finnish boreal spruce A-horizon fertilization study.
  summary: The earlier studies contain a laboratory substrate-respiration comparison
    and a Finnish field nitrogen addition. This chronosequence compares aggregate
    fungal markers and mineral-soil chemistry in burned and nearby unburned forests.
  snapshot_sha256: fdda669b591e8139a0762df1da8935010c7a80657b29163a69ad851c4fb1bff9
  accessed_at: '2026-12-17T18:10:53.000261Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/greater-khingan-boreal-a-horizon-wildfire/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/greater-khingan-boreal-a-horizon-wildfire/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/greater-khingan-boreal-a-horizon-wildfire/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Fungal marker abundance and soil nutrients after severe wildfires in the
    Greater Khingan boreal forest
  outcome: supported
  summary: 'Shen and colleagues sampled the 0–15 cm mineral A horizon in July 2015
    in the Greater Khingan Mountains, China. Sixteen locations supplied paired A-horizon
    soils from a high-severity wildfire footprint and a nearby unburned forest. A
    seventeenth pair supplied organic horizon data only. The unburned forests were
    dominated by larch and had no known fire in the previous century. The unburned
    comparison lay 0.2–2.0 km from each burned site. Each condition at each location
    contributed three 50 × 50 m plots more than 100 m apart. Each plot sample combined
    50 cores. The 0–7, 7–16 and 16–30 year postfire groups comprised five, six and
    five A-horizon site pairs, with 15, 18 and 15 plot samples per condition (supplemental
    Figure S1d–f). Different sites represent different times since fire. Relative
    to the matched unburned forest, fungal ITS marker abundance in burned A-horizon
    soil was 33% lower in the 0–7 year group and 224% higher in the 16–30 year group.
    Section Results reports these means and Figure 3 gives the paired response ratios.
    Marker abundance estimates DNA copy number. The trend in the bacterial marker
    over time had P = 0.07. Organic carbon concentration in the burned A horizon was
    on average 40% lower than at the matched unburned sites in the first 0–7 years.
    Its response ratio increased with years since fire across the chronosequence (slope
    0.0149 per year, P < 0.05). Total nitrogen concentration in burned A-horizon soil
    was on average 49% lower in the 0–7 year group. Its fitted response ratio over
    time had P = 0.08. The published comparison concerns concentrations in sampled
    soil. Extractable phosphorus in burned A-horizon soil exceeded the paired unburned
    reference in all three groups. Supplemental Figure S1d–f gives mean response ratios
    of approximately 2.31, 1.27 and 1.8 for 0–7, 7–16 and 16–30 years. Whiskers show
    95% confidence intervals, and all three contrasts are marked P < 0.05. Response
    ratios use the local unburned value as their denominator: (burned − unburned)/unburned.
    This survey compared different wildfire locations on one sampling campaign. The
    data resolve neither the trajectory of any single plot since its fire nor a direct
    effect of fungal abundance on soil nutrients. Carbon and nitrogen are concentrations
    rather than area-based stocks.'
  target_ids:
  - habitatmech:GOLD.43959eab56
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: greater-khingan-boreal-a-horizon-wildfire
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Sixteen paired boreal locations support a mineral A-horizon wildfire chronosequence
  description: Across paired burned and unburned stands, fungal ITS marker abundance
    in mineral A soil was lower at recently burned sites and higher at sites burned
    16–30 years before sampling. Recently burned soils contained less organic carbon
    and total nitrogen, while extractable phosphorus was higher in every postfire
    group.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.43959eab56
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the paired field evidence for A-horizon fungal marker abundance,
    organic carbon, total nitrogen and extractable phosphorus.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the earlier two boreal A-horizon graphs and their history.
  - Record the missing A-horizon site pair and the placement of plots within fire
    locations.
  - Separate marker copy abundance and soil nutrient concentration from flux, stock
    and longitudinal recovery.
  target_ids:
  - habitatmech:GOLD.43959eab56
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- 'Response ratios use the local unburned value as their denominator: (burned − unburned)/unburned.
  This survey compared different wildfire locations on one sampling campaign. The
  data resolve neither the trajectory of any single plot since its fire nor a direct
  effect of fungal abundance on soil nutrients. Carbon and nitrogen are concentrations
  rather than area-based stocks.'
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T091453Z-finnish-boreal-a-horizon-nitrogen
  relationship: The earlier studies contain a laboratory substrate-respiration comparison
    and a Finnish field nitrogen addition. This chronosequence compares aggregate
    fungal markers and mineral-soil chemistry in burned and nearby unburned forests.
```
