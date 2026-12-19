# Whole-crust carbon exchange in the Tabernas physical soil crust rainfall experiment

- Review: 20261219T173319Z-tabernas-physical-crust-treatment-and-carbon-exchange
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T17:32:05.761496Z
- Finished UTC: 2026-12-19T17:33:19.806281Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Cyanobacterial cover fell in rain-excluded plots over three years. The treatment comparisons for whole-crust net photosynthesis and dark respiration each shared a significance group across the three rainfall regimes.

## Scope And Provenance

Condition-specific carbon dioxide exchange of intact plots classified as physical soil crust before rainfall manipulation.

Selection: GOLD physical soil crust. Exact El Cautivo field study and physical-crust subgroup already recorded for photographic cover.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9fbead7a397f112decd7b41605d01faf5fbf5104.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e7812ea290 | data/habitats/terrestrial/physical.yaml | generated | physical soil crust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e7812ea290 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e7812ea290 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e7812ea290 | The native validation passed. |

## Scientific And Domain Assessments

### Do the changes in cyanobacterial cover have a corresponding measured crust-level gas exchange response?

evidence: concern. Targets: habitatmech:GOLD.e7812ea290.

At El Cautivo, two areas of initially physical soil crust each contained three sets of three field plots. Each set included ambient precipitation, additional water to double natural rainfall, and a transparent roof to exclude rain. This gave six plots per treatment across the two areas. Ten campaigns over three years revisited those plots; five consecutive chamber readings were averaged for each plot and measurement condition at each visit. Cyanobacterial cover fell in rain-excluded plots over three years. The treatment comparisons for whole-crust net photosynthesis and dark respiration each shared a significance group across the three rainfall regimes. The infrared chamber measured CO₂ exchange over the entire ring under light and then in darkness. The measurements integrate organisms and soil within the chamber footprint. They do not isolate cyanobacterial flux or quantify a mechanism for the cover decline. In the original figures the flux axes print mmol m⁻² s⁻¹, whereas the quantitative Results use µmol m⁻² s⁻¹. The treatment letters and signed observations do not require choosing between those units.

## Findings

### F1: The cover graph omits the paired light and dark chamber measurements

minor / open / confirmed; issue key: tabernas-physical-crust-treatment-and-carbon-exchange.

Cyanobacterial cover fell in rain-excluded plots over three years. The treatment comparisons for whole-crust net photosynthesis and dark respiration each shared a significance group across the three rainfall regimes. The infrared chamber measured CO₂ exchange over the entire ring under light and then in darkness. The measurements integrate organisms and soil within the chamber footprint. They do not isolate cyanobacterial flux or quantify a mechanism for the cover decline. In the original figures the flux axes print mmol m⁻² s⁻¹, whereas the quantitative Results use µmol m⁻² s⁻¹. The treatment letters and signed observations do not require choosing between those units.

## Recommended Actions And Acceptance Checks

### ACT1

Retain the cover measurements and add the treatment comparisons for intact physical-crust net photosynthesis and dark respiration.

- Preserve the original three field edges, the other four graphs and the native identity, attestations and history.
- Retain six physical-crust plots per treatment and report the repeated measurements separately.
- Keep the contrast within physical crust and distinguish the chamber endpoint from the photographic taxa observations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/physical.yaml; tabernas_physical_soil_crust_rainfall_and_cyanobacterial_cover | supports | Cyanobacterial cover fell in rain-excluded plots over three years. The treatment comparisons for whole-crust net photosynthesis and dark respiration each shared a significance group across the three rainfall regimes. |
| E2 | DOI:10.1017/dry.2025.5; Materials and methods pp. 2–3, CO₂ fluxes measurement, statistical analysis, Changes in CO₂ fluxes p. 5 and Figs. 2–3 pp. 6–7 | supports | At El Cautivo, two areas of initially physical soil crust each contained three sets of three field plots. Each set included ambient precipitation, additional water to double natural rainfall, and a transparent roof to exclude rain. This gave six plots per treatment across the two areas. Ten campaigns over three years revisited those plots; five consecutive chamber readings were averaged for each plot and measurement condition at each visit. The infrared chamber measured CO₂ exchange over the entire ring under light and then in darkness. The measurements integrate organisms and soil within the chamber footprint. They do not isolate cyanobacterial flux or quantify a mechanism for the cover decline. In the original figures the flux axes print mmol m⁻² s⁻¹, whereas the quantitative Results use µmol m⁻² s⁻¹. The treatment letters and signed observations do not require choosing between those units. |
| E3 | DOI:10.1017/dry.2025.5; Fig. 2, Physical, three treatment letters and January 2021 markers | supports | Figure 2, top Physical panel, and Results, Changes in CO₂ fluxes. Across ten campaigns over three years, the ambient, doubled-rainfall and rain-exclusion arms shared group a for net photosynthesis measured in the light. At the final January 2021 visit the watered mean lay just above zero and the other two means below zero. The treatment comparison detected no difference at the authors’ 0.05 threshold. Each arm had six plots. Symbols are date-specific means with 95% intervals; the letters compare treatments across the physical-crust series. Positive flux denotes net CO₂ uptake. |
| E4 | DOI:10.1017/dry.2025.5; Fig. 3, Physical, three treatment letters | supports | Figure 3, top Physical panel, and Results, Changes in CO₂ fluxes. Dark-chamber respiration had the same group a for all three water treatments across the three-year physical-crust series. This comparison detected no treatment difference at the authors’ 0.05 threshold. Negative flux denotes CO₂ loss. Each dark measurement followed the light measurement on the same plot. Five consecutive readings made one record and six plots per treatment were revisited in ten campaigns. The panel supplies no date-specific pairwise P values or cyanobacteria-specific rates. |

## Limits And Additional Notes

- The infrared chamber measured CO₂ exchange over the entire ring under light and then in darkness. The measurements integrate organisms and soil within the chamber footprint. They do not isolate cyanobacterial flux or quantify a mechanism for the cover decline. In the original figures the flux axes print mmol m⁻² s⁻¹, whereas the quantitative Results use µmol m⁻² s⁻¹. The treatment letters and signed observations do not require choosing between those units.
- Each date-specific symbol gives a mean and 95% interval. The treatment comparison spans campaigns. The results do not establish physiological equivalence, differences on particular dates, or an annual carbon budget.
- The authors selected representative plots in two areas and do not state that treatments were randomly assigned.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T173319Z-tabernas-physical-crust-treatment-and-carbon-exchange
kind: record
repository: CultureBotAI/HabitatMech
title: Whole-crust carbon exchange in the Tabernas physical soil crust rainfall experiment
started_at: '2026-12-19T17:32:05.761496Z'
finished_at: '2026-12-19T17:33:19.806281Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original Methods, Results and the two Physical panel
    legends. Verified the signed plot interpretation and the scope of the repeated
    field measurements independently of the earlier photographic-cover review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Cyanobacterial cover fell in rain-excluded plots over three years. The treatment
  comparisons for whole-crust net photosynthesis and dark respiration each shared
  a significance group across the three rainfall regimes.
source:
  git_revision: 9fbead7a397f112decd7b41605d01faf5fbf5104
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/physical.yaml
    sha256: 773174c93c36133a0536f69c38c6b40edd7bb151bf9aa4c2e613cd74729b800a
    role: target
  - path: reviews/structured/20261219T023516Z-tabernas-physical-soil-crust-rain-exclusion-and-cyanobacterial-cover/review.yaml
    sha256: d72952aa776180042884496994679ca7d711dc09839598cc98be5b261461825b
    role: context
targets:
- target_id: habitatmech:GOLD.e7812ea290
  label: physical soil crust
  path: data/habitats/terrestrial/physical.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative study graph
scope:
  description: Condition-specific carbon dioxide exchange of intact plots classified
    as physical soil crust before rainfall manipulation.
  selection: GOLD physical soil crust. Exact El Cautivo field study and physical-crust
    subgroup already recorded for photographic cover.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e7812ea290
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/physical.yaml
  locator: tabernas_physical_soil_crust_rainfall_and_cyanobacterial_cover
  summary: Cyanobacterial cover fell in rain-excluded plots over three years. The
    treatment comparisons for whole-crust net photosynthesis and dark respiration
    each shared a significance group across the three rainfall regimes.
  snapshot_sha256: 06783942ddf0b2c786438dd35abb301e1df6e430e7800a123604092d5735067e
  accessed_at: '2026-12-19T17:33:19.806281Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1017/dry.2025.5
  locator: Materials and methods pp. 2–3, CO₂ fluxes measurement, statistical analysis,
    Changes in CO₂ fluxes p. 5 and Figs. 2–3 pp. 6–7
  summary: At El Cautivo, two areas of initially physical soil crust each contained
    three sets of three field plots. Each set included ambient precipitation, additional
    water to double natural rainfall, and a transparent roof to exclude rain. This
    gave six plots per treatment across the two areas. Ten campaigns over three years
    revisited those plots; five consecutive chamber readings were averaged for each
    plot and measurement condition at each visit. The infrared chamber measured CO₂
    exchange over the entire ring under light and then in darkness. The measurements
    integrate organisms and soil within the chamber footprint. They do not isolate
    cyanobacterial flux or quantify a mechanism for the cover decline. In the original
    figures the flux axes print mmol m⁻² s⁻¹, whereas the quantitative Results use
    µmol m⁻² s⁻¹. The treatment letters and signed observations do not require choosing
    between those units.
  snapshot_sha256: 405ecad6e1cfae7a2696d8559e149908fd0ddde475f3e0db19a5f8166f951f9c
  accessed_at: '2026-12-19T17:33:19.806281Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1017/dry.2025.5
  locator: Fig. 2, Physical, three treatment letters and January 2021 markers
  summary: Figure 2, top Physical panel, and Results, Changes in CO₂ fluxes. Across
    ten campaigns over three years, the ambient, doubled-rainfall and rain-exclusion
    arms shared group a for net photosynthesis measured in the light. At the final
    January 2021 visit the watered mean lay just above zero and the other two means
    below zero. The treatment comparison detected no difference at the authors’ 0.05
    threshold. Each arm had six plots. Symbols are date-specific means with 95% intervals;
    the letters compare treatments across the physical-crust series. Positive flux
    denotes net CO₂ uptake.
  snapshot_sha256: 4aa740fe9f8a58299c65cf2212753345e2350da8e6626b1ca21c422312f1359d
  accessed_at: '2026-12-19T17:33:19.806281Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1017/dry.2025.5
  locator: Fig. 3, Physical, three treatment letters
  summary: Figure 3, top Physical panel, and Results, Changes in CO₂ fluxes. Dark-chamber
    respiration had the same group a for all three water treatments across the three-year
    physical-crust series. This comparison detected no treatment difference at the
    authors’ 0.05 threshold. Negative flux denotes CO₂ loss. Each dark measurement
    followed the light measurement on the same plot. Five consecutive readings made
    one record and six plots per treatment were revisited in ten campaigns. The panel
    supplies no date-specific pairwise P values or cyanobacteria-specific rates.
  snapshot_sha256: 13bfe23a812cdd377fee21ccbe9f89d8187d9484555ed2bf8b1b09d0bcb00fec
  accessed_at: '2026-12-19T17:33:19.806281Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/physical.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Do the changes in cyanobacterial cover have a corresponding measured crust-level
    gas exchange response?
  outcome: concern
  summary: At El Cautivo, two areas of initially physical soil crust each contained
    three sets of three field plots. Each set included ambient precipitation, additional
    water to double natural rainfall, and a transparent roof to exclude rain. This
    gave six plots per treatment across the two areas. Ten campaigns over three years
    revisited those plots; five consecutive chamber readings were averaged for each
    plot and measurement condition at each visit. Cyanobacterial cover fell in rain-excluded
    plots over three years. The treatment comparisons for whole-crust net photosynthesis
    and dark respiration each shared a significance group across the three rainfall
    regimes. The infrared chamber measured CO₂ exchange over the entire ring under
    light and then in darkness. The measurements integrate organisms and soil within
    the chamber footprint. They do not isolate cyanobacterial flux or quantify a mechanism
    for the cover decline. In the original figures the flux axes print mmol m⁻² s⁻¹,
    whereas the quantitative Results use µmol m⁻² s⁻¹. The treatment letters and signed
    observations do not require choosing between those units.
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: tabernas-physical-crust-treatment-and-carbon-exchange
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The cover graph omits the paired light and dark chamber measurements
  description: Cyanobacterial cover fell in rain-excluded plots over three years.
    The treatment comparisons for whole-crust net photosynthesis and dark respiration
    each shared a significance group across the three rainfall regimes. The infrared
    chamber measured CO₂ exchange over the entire ring under light and then in darkness.
    The measurements integrate organisms and soil within the chamber footprint. They
    do not isolate cyanobacterial flux or quantify a mechanism for the cover decline.
    In the original figures the flux axes print mmol m⁻² s⁻¹, whereas the quantitative
    Results use µmol m⁻² s⁻¹. The treatment letters and signed observations do not
    require choosing between those units.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.e7812ea290
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Retain the cover measurements and add the treatment comparisons for
    intact physical-crust net photosynthesis and dark respiration.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the original three field edges, the other four graphs and the native
    identity, attestations and history.
  - Retain six physical-crust plots per treatment and report the repeated measurements
    separately.
  - Keep the contrast within physical crust and distinguish the chamber endpoint from
    the photographic taxa observations.
  target_ids:
  - habitatmech:GOLD.e7812ea290
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative study graph
limitations:
- The infrared chamber measured CO₂ exchange over the entire ring under light and
  then in darkness. The measurements integrate organisms and soil within the chamber
  footprint. They do not isolate cyanobacterial flux or quantify a mechanism for the
  cover decline. In the original figures the flux axes print mmol m⁻² s⁻¹, whereas
  the quantitative Results use µmol m⁻² s⁻¹. The treatment letters and signed observations
  do not require choosing between those units.
- Each date-specific symbol gives a mean and 95% interval. The treatment comparison
  spans campaigns. The results do not establish physiological equivalence, differences
  on particular dates, or an annual carbon budget.
- The authors selected representative plots in two areas and do not state that treatments
  were randomly assigned.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T023516Z-tabernas-physical-soil-crust-rain-exclusion-and-cyanobacterial-cover
  relationship: follows_up
```
