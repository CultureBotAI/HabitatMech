# Nitrous oxide emissions from crab-exclusion and naturally burrowed mangrove soils at Aracati

- Review: 20261217T180845Z-aracati-mangrove-soil-and-crab-exclusion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T18:07:17.073440Z
- Finished UTC: 2026-12-17T18:08:45.890942Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the rainy-season visit, mean nitrous oxide flux was 47.3 µg m⁻² h⁻¹ in crab-exclusion plots and 36.5 µg m⁻² h⁻¹ in naturally burrowed plots. At the dry-season visit, the corresponding means were 8.9 and 4.5 µg m⁻² h⁻¹. Both treatments showed greater mean flux at the rainy-season visit.

## Scope And Provenance

Surface soil and gas flux beneath red mangrove trees at low tide in the Jaguaribe estuary.

Selection: The field study measured mangrove soil in place beneath trees in the estuary. The terrestrial GOLD mangrove soil record has a reviewed close mapping to the ENVO class.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4c66e767f7a9571d2ad1b21d5edd0b7cb8178bf4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:02000138 | data/habitats/terrestrial/mangrove_biome_soil.yaml | generated | mangrove biome soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:02000138 | The native validation passed. |
| overlay | passed | True | ENVO:02000138 | The native validation passed. |
| strict | passed | True | ENVO:02000138 | The native validation passed. |

## Scientific And Domain Assessments

### Crab-exclusion plots, seasonal redox conditions and soil nitrous oxide emissions

evidence: supported. Targets: ENVO:02000138.

Researchers compared soil beneath red mangroves in the Jaguaribe estuary near Aracati, Brazil, in plots that excluded burrowing crabs and nearby plots with natural burrows. At low tide near the ends of the rainy and dry seasons, static chambers measured nitrous oxide flux. Three plots per treatment survived for measurement. The authors resampled those observations statistically. At the rainy-season visit, mean nitrous oxide flux was 47.3 µg m⁻² h⁻¹ in crab-exclusion plots and 36.5 µg m⁻² h⁻¹ in naturally burrowed plots. At the dry-season visit, the corresponding means were 8.9 and 4.5 µg m⁻² h⁻¹. Both treatments showed greater mean flux at the rainy-season visit. Measured redox potential was lower in the rainy season. Neither redox potential nor pH differed significantly between treatments.

## Findings

### F1: Season and crab-exclusion plots differed in measured soil nitrous oxide flux

minor / open / confirmed; issue key: aracati-mangrove-soil-and-crab-exclusion.

Researchers compared soil beneath red mangroves in the Jaguaribe estuary near Aracati, Brazil, in plots that excluded burrowing crabs and nearby plots with natural burrows. At low tide near the ends of the rainy and dry seasons, static chambers measured nitrous oxide flux. Three plots per treatment survived for measurement. The authors resampled those observations statistically. At the rainy-season visit, mean nitrous oxide flux was 47.3 µg m⁻² h⁻¹ in crab-exclusion plots and 36.5 µg m⁻² h⁻¹ in naturally burrowed plots. At the dry-season visit, the corresponding means were 8.9 and 4.5 µg m⁻² h⁻¹. Both treatments showed greater mean flux at the rainy-season visit. Measured redox potential was lower in the rainy season. Neither redox potential nor pH differed significantly between treatments.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field measurements with their treatment and seasonal comparisons.

- Confirm the number of surviving field plots separately from the bootstrap sample size.
- Compare the main-results fluxes, reporting units and excluded versus natural treatment order.
- Distinguish the null treatment contrast for redox and pH from the observed seasonal signal.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mangrove_biome_soil.yaml; Native identity and source attestation | supports | The field study measured mangrove soil in place beneath trees in the estuary. The terrestrial GOLD mangrove soil record has a reviewed close mapping to the ENVO class. |
| E2 | https://doi.org/10.3390/app10072215; Sections 2.1–2.5, study site, experimental design, field sampling and plot loss | supports | Researchers compared soil beneath red mangroves in the Jaguaribe estuary near Aracati, Brazil, in plots that excluded burrowing crabs and nearby plots with natural burrows. At low tide near the ends of the rainy and dry seasons, static chambers measured nitrous oxide flux. Three plots per treatment survived for measurement. The authors resampled those observations statistically. |
| E3 | https://doi.org/10.3390/app10072215; Section 3.3 and Figure 4, main text and abstract | supports | At the rainy-season visit, mean nitrous oxide flux was 47.3 µg m⁻² h⁻¹ in crab-exclusion plots and 36.5 µg m⁻² h⁻¹ in naturally burrowed plots. At the dry-season visit, the corresponding means were 8.9 and 4.5 µg m⁻² h⁻¹. Both treatments showed greater mean flux at the rainy-season visit. |
| E4 | https://doi.org/10.3390/app10072215; Section 3.2 and Figure 3, redox potential and pH | supports | Measured redox potential was lower in the rainy season. Neither redox potential nor pH differed significantly between treatments. |

## Limits And Additional Notes

- Of six initially selected plots per treatment only three were available for measurement. Bootstrap draws do not add independent field plots.
- Exclusion used buried mesh, while the naturally burrowed plots lacked a mesh disturbance control. Seasonal visits combined weather and sampling date.
- The fluxes come from Section 3.3, also reported in the abstract. The comparison table gives differing summaries for some cells. Denitrification and nitrification rates were not measured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T180845Z-aracati-mangrove-soil-and-crab-exclusion
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrous oxide emissions from crab-exclusion and naturally burrowed mangrove
  soils at Aracati
started_at: '2026-12-17T18:07:17.073440Z'
finished_at: '2026-12-17T18:08:45.890942Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the publisher PDF field methods, plot attrition, the
    main results of Sections 3.2 and 3.3, the abstract and the differing comparison
    table.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the rainy-season visit, mean nitrous oxide flux was 47.3 µg m⁻² h⁻¹ in
  crab-exclusion plots and 36.5 µg m⁻² h⁻¹ in naturally burrowed plots. At the dry-season
  visit, the corresponding means were 8.9 and 4.5 µg m⁻² h⁻¹. Both treatments showed
  greater mean flux at the rainy-season visit.
source:
  git_revision: 4c66e767f7a9571d2ad1b21d5edd0b7cb8178bf4
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mangrove_biome_soil.yaml
    sha256: 6a9582df4b42b1f265ff1868bc080da2b58203ab435588e30d03364b1e6e53b3
    role: target
  - path: reviews/structured/20261216T015545Z-shark-river-mangrove-soil-wilma/review.yaml
    sha256: ec542cd5d5402e7b10c9114e0a6c25231d2f15ca4d49982d83c25ae82bf39c2c
    role: context
targets:
- target_id: ENVO:02000138
  label: mangrove biome soil
  path: data/habitats/terrestrial/mangrove_biome_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Authoritative study graph
scope:
  description: Surface soil and gas flux beneath red mangrove trees at low tide in
    the Jaguaribe estuary.
  selection: The field study measured mangrove soil in place beneath trees in the
    estuary. The terrestrial GOLD mangrove soil record has a reviewed close mapping
    to the ENVO class.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:02000138
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mangrove_biome_soil.yaml
  locator: Native identity and source attestation
  summary: The field study measured mangrove soil in place beneath trees in the estuary.
    The terrestrial GOLD mangrove soil record has a reviewed close mapping to the
    ENVO class.
  snapshot_sha256: 6a9582df4b42b1f265ff1868bc080da2b58203ab435588e30d03364b1e6e53b3
  accessed_at: '2026-12-17T18:08:45.890942Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/app10072215
  locator: Sections 2.1–2.5, study site, experimental design, field sampling and plot
    loss
  summary: Researchers compared soil beneath red mangroves in the Jaguaribe estuary
    near Aracati, Brazil, in plots that excluded burrowing crabs and nearby plots
    with natural burrows. At low tide near the ends of the rainy and dry seasons,
    static chambers measured nitrous oxide flux. Three plots per treatment survived
    for measurement. The authors resampled those observations statistically.
  snapshot_sha256: 9e453e292da1abd7deb3c13fbc51bfae2ee74a4b4710f5e58a2abecd9f16101d
  accessed_at: '2026-12-17T18:08:45.890942Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/app10072215
  locator: Section 3.3 and Figure 4, main text and abstract
  summary: At the rainy-season visit, mean nitrous oxide flux was 47.3 µg m⁻² h⁻¹
    in crab-exclusion plots and 36.5 µg m⁻² h⁻¹ in naturally burrowed plots. At the
    dry-season visit, the corresponding means were 8.9 and 4.5 µg m⁻² h⁻¹. Both treatments
    showed greater mean flux at the rainy-season visit.
  snapshot_sha256: 9e453e292da1abd7deb3c13fbc51bfae2ee74a4b4710f5e58a2abecd9f16101d
  accessed_at: '2026-12-17T18:08:45.890942Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/app10072215
  locator: Section 3.2 and Figure 3, redox potential and pH
  summary: Measured redox potential was lower in the rainy season. Neither redox potential
    nor pH differed significantly between treatments.
  snapshot_sha256: 9e453e292da1abd7deb3c13fbc51bfae2ee74a4b4710f5e58a2abecd9f16101d
  accessed_at: '2026-12-17T18:08:45.890942Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mangrove_biome_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000138
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/aracati-mangrove-soil-and-crab-exclusion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000138
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/aracati-mangrove-soil-and-crab-exclusion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/aracati-mangrove-soil-and-crab-exclusion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000138
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Crab-exclusion plots, seasonal redox conditions and soil nitrous oxide emissions
  outcome: supported
  summary: Researchers compared soil beneath red mangroves in the Jaguaribe estuary
    near Aracati, Brazil, in plots that excluded burrowing crabs and nearby plots
    with natural burrows. At low tide near the ends of the rainy and dry seasons,
    static chambers measured nitrous oxide flux. Three plots per treatment survived
    for measurement. The authors resampled those observations statistically. At the
    rainy-season visit, mean nitrous oxide flux was 47.3 µg m⁻² h⁻¹ in crab-exclusion
    plots and 36.5 µg m⁻² h⁻¹ in naturally burrowed plots. At the dry-season visit,
    the corresponding means were 8.9 and 4.5 µg m⁻² h⁻¹. Both treatments showed greater
    mean flux at the rainy-season visit. Measured redox potential was lower in the
    rainy season. Neither redox potential nor pH differed significantly between treatments.
  target_ids:
  - ENVO:02000138
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: aracati-mangrove-soil-and-crab-exclusion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Season and crab-exclusion plots differed in measured soil nitrous oxide flux
  description: Researchers compared soil beneath red mangroves in the Jaguaribe estuary
    near Aracati, Brazil, in plots that excluded burrowing crabs and nearby plots
    with natural burrows. At low tide near the ends of the rainy and dry seasons,
    static chambers measured nitrous oxide flux. Three plots per treatment survived
    for measurement. The authors resampled those observations statistically. At the
    rainy-season visit, mean nitrous oxide flux was 47.3 µg m⁻² h⁻¹ in crab-exclusion
    plots and 36.5 µg m⁻² h⁻¹ in naturally burrowed plots. At the dry-season visit,
    the corresponding means were 8.9 and 4.5 µg m⁻² h⁻¹. Both treatments showed greater
    mean flux at the rainy-season visit. Measured redox potential was lower in the
    rainy season. Neither redox potential nor pH differed significantly between treatments.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:02000138
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field measurements with their treatment and seasonal comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the number of surviving field plots separately from the bootstrap sample
    size.
  - Compare the main-results fluxes, reporting units and excluded versus natural treatment
    order.
  - Distinguish the null treatment contrast for redox and pH from the observed seasonal
    signal.
  target_ids:
  - ENVO:02000138
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Authoritative study graph
limitations:
- Of six initially selected plots per treatment only three were available for measurement.
  Bootstrap draws do not add independent field plots.
- Exclusion used buried mesh, while the naturally burrowed plots lacked a mesh disturbance
  control. Seasonal visits combined weather and sampling date.
- The fluxes come from Section 3.3, also reported in the abstract. The comparison
  table gives differing summaries for some cells. Denitrification and nitrification
  rates were not measured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T015545Z-shark-river-mangrove-soil-wilma
  relationship: The Shark River review dealt with deposition following a hurricane.
    The present evidence concerns low-tide measurements in an exclusion experiment
    at another site.
```
