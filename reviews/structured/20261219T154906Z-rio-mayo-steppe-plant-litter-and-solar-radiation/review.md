# Solar radiation, microbial colonization and surface litter loss in the Río Mayo steppe

- Review: 20261219T154906Z-rio-mayo-steppe-plant-litter-and-solar-radiation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T15:47:43.007401Z
- Finished UTC: 2026-12-19T15:49:06.283024Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At one Patagonian steppe station, reducing the sunlight reaching local grass litter increased the fraction of organic matter remaining at the final harvest. An assigned biocide treatment reduced the colony counts recovered from litter. Neither that treatment nor separate soil carbon and nitrogen additions produced a detectable effect on litter decomposition.

## Scope And Provenance

Soil-contact senescent grass leaf litter in the Patagonian steppe at Río Mayo.

Selection: Recently senesced leaf litter of three native perennial grasses from the Río Mayo steppe was placed in direct contact with the soil surface. This independent field study matches the native plant litter definition. The archived source counts retain their original meanings.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b5b34532a5de481245aef36783fe833377b54608.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000628 | data/habitats/terrestrial/plant_litter.yaml | generated | plant litter |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000628 | The native validation passed. |
| overlay | passed | True | ENVO:01000628 | The native validation passed. |
| strict | passed | True | ENVO:01000628 | The native validation passed. |

## Scientific And Domain Assessments

### Solar radiation, microbial colonization and surface litter loss in the Río Mayo steppe

evidence: supported. Targets: ENVO:01000628.

At one Patagonian steppe station, reducing the sunlight reaching local grass litter increased the fraction of organic matter remaining at the final harvest. An assigned biocide treatment reduced the colony counts recovered from litter. Neither that treatment nor separate soil carbon and nitrogen additions produced a detectable effect on litter decomposition. The source distinguishes direct mass measurements, fitted rates and final litter colony counts.

## Findings

### F1: Field exposure changed litter mass and the biocide treatment reduced detectable colony counts

minor / open / confirmed; issue key: rio-mayo-steppe-plant-litter-and-solar-radiation.

At one Patagonian steppe station, reducing the sunlight reaching local grass litter increased the fraction of organic matter remaining at the final harvest. An assigned biocide treatment reduced the colony counts recovered from litter. Neither that treatment nor separate soil carbon and nitrogen additions produced a detectable effect on litter decomposition. The source distinguishes direct mass measurements, fitted rates and final litter colony counts.

## Recommended Actions And Acceptance Checks

### ACT1

Record the Río Mayo field experiments on grass litter mass and microbial colonization.

- Verify the field allocation, physical litter fraction and site-specific sampled material.
- Read final mass and fitted-rate panels independently and retain the blocked-light reporting discrepancy.
- Confirm the final litter counts, their printed denominator and the null responses in both experiments.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/plant_litter.yaml; Native identity and source attestation | supports | Recently senesced leaf litter of three native perennial grasses from the Río Mayo steppe was placed in direct contact with the soil surface. This independent field study matches the native plant litter definition. The archived source counts retain their original meanings. |
| E2 | https://doi.org/10.1038/nature05038; Methods, pp. 557–558, Study site and Field methods. | supports | At the INTA Río Mayo experimental station in Chubut, Argentina, recently senesced leaves of Stipa speciosa, Poa ligularis and Stipa humilis supplied the litter mixture. The researchers established 50 plots of 1 m² in one grazing exclosure. Five plots supplied each condition. In the radiation experiment, litter in boxes remained in direct contact with soil. Ash-free dry matter was measured after 3.5, 7, 12 and 18 months. |
| E3 | https://doi.org/10.1038/nature05038; Methods, p. 557, Field methods, and Fig. 1 caption. | supports | Randomly assigned field plots received full sunlight, a filter attenuating wavelengths below 310 nm, or a screen blocking more than 90% of sunlight. Each light condition included plots assigned to the biocide treatment and water controls. Each plot began with five litterboxes. Figure 1 reports five plot replicates per condition with standard errors. |
| E4 | https://doi.org/10.1038/nature05038; Fig. 1a and Results, p. 556, final harvest. | supports | At the final harvest, untreated litter under full sunlight, reduced UV-B or blocked total radiation retained approximately 60%, 73% and 81–82% of its initial organic matter, respectively. The corresponding biocide-treated means were about 58%, 75% and 81–82%. The radiation effect on decomposition was significant (P &lt; 0.001). The plotted blocked-total values imply roughly 18–19% loss. The adjacent text gives 10% loss. |
| E5 | https://doi.org/10.1038/nature05038; Fig. 1b, caption and Results, p. 556. | supports | Fitting remaining organic matter over time gave the positive decay constant k, in yr⁻¹. The authors report k was 33% lower under reduced UV-B and 60% lower under blocked total radiation relative to full sunlight (P &lt; 0.0001). The control plots without biocide gave approximate fitted means of 0.34, 0.27 and 0.16 yr⁻¹, in light-treatment order. The percentage reductions summarize the experiment across both biocide conditions. |
| E6 | https://doi.org/10.1038/nature05038; Table 2 and Results, p. 556, final-harvest litter. | supports | In full sun, reduced UV-B and blocked total radiation, respectively, untreated litter yielded fungal counts of 9,050 ± 3,460, 3,037 ± 545 and 22,470 ± 3,865. Treated litter yielded zero in each light condition. Bacterial counts in the water controls were 195 ± 92, 153 ± 66 and 361 ± 104, versus 3 ± 1, 20 ± 9 and 22 ± 10 in treated litter. The table reports colony-forming units per day, mean ± SEM, five plots per cell. Biocide had a significant overall effect on both culturable groups (P &lt; 0.001). |
| E7 | https://doi.org/10.1038/nature05038; Fig. 1a–b and Results, p. 556, soil and litter biocide versus water. | supports | Despite the lower microbial counts on treated litter, the field study detected no main effect of biocide on litter organic matter loss or k (P &gt; 0.05). The radiation-by-biocide interaction for litter mass loss was also nonsignificant (P &gt; 0.05). The tests do not quantify the fraction of litter carbon respired by microbes. |
| E8 | https://doi.org/10.1038/nature05038; Fig. 2a–b, Results p. 556 and Field methods p. 557. | supports | A separate factorial experiment placed litterbags on plots receiving carbon, nitrogen, both or neither in the underlying soil. At the final harvest, all four groups retained about 52–57% of their initial organic matter. The authors detected no significant effect of substrate additions on litter decomposition (P &gt; 0.05). These plots had no radiation or biocide treatment. |

## Limits And Additional Notes

- Fifty plots were established in a single grazing exclosure. Five plots supplied each condition. Litter containers and harvest dates within a plot add no independent sites. The radiation experiment used litterboxes and the separate substrate-addition experiment used litterbags.
- The mass endpoint is ash-free dry matter. Figure 1a places the last collection near 1.6 yr, while Methods call it 18 months. Blocked-total markers there show about 81–82% remaining, equivalent to roughly 18–19% loss, while the Results describe 10% loss at the end. Both readings are retained.
- The fractional reductions of 33% and 60% apply to fitted decomposition constants. The experiment measured neither gas flux from the leaves nor photochemical products. Fragmentation, leaching and gas loss were not separately quantified in the mass balance.
- Colony counts in Table 2 measure the culturable fraction recovered from final-harvest litter. The headings use CFU per day for the stated 24-hour count. They give neither a count per gram of litter nor total microbial biomass. Table 1 assays soil independently.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T154906Z-rio-mayo-steppe-plant-litter-and-solar-radiation
kind: record
repository: CultureBotAI/HabitatMech
title: Solar radiation, microbial colonization and surface litter loss in the Río
  Mayo steppe
started_at: '2026-12-19T15:47:43.007401Z'
finished_at: '2026-12-19T15:49:06.283024Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher original, both figures and Table 2. Compared
    each treatment and endpoint with the three native graphs and original source membership.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At one Patagonian steppe station, reducing the sunlight reaching local grass
  litter increased the fraction of organic matter remaining at the final harvest.
  An assigned biocide treatment reduced the colony counts recovered from litter. Neither
  that treatment nor separate soil carbon and nitrogen additions produced a detectable
  effect on litter decomposition.
source:
  git_revision: b5b34532a5de481245aef36783fe833377b54608
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/plant_litter.yaml
    sha256: 294f07d6aaa0b13fdb79d7a4506fb491b39f13a7e67cf7ecfa847dc9c3326f18
    role: target
  - path: reviews/structured/20261218T084437Z-gobabeb-sand-burial-and-grass-litter-moisture/review.yaml
    sha256: e90c4d28cc53dc6ce0bd02c6a71481456d9e1c54e726ac5f7dccb03e9f16f43c
    role: context
targets:
- target_id: ENVO:01000628
  label: plant litter
  path: data/habitats/terrestrial/plant_litter.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plant_litter.yaml
    role: Authoritative study graph
scope:
  description: Soil-contact senescent grass leaf litter in the Patagonian steppe at
    Río Mayo.
  selection: Recently senesced leaf litter of three native perennial grasses from
    the Río Mayo steppe was placed in direct contact with the soil surface. This independent
    field study matches the native plant litter definition. The archived source counts
    retain their original meanings.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000628
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/plant_litter.yaml
  locator: Native identity and source attestation
  summary: Recently senesced leaf litter of three native perennial grasses from the
    Río Mayo steppe was placed in direct contact with the soil surface. This independent
    field study matches the native plant litter definition. The archived source counts
    retain their original meanings.
  snapshot_sha256: 294f07d6aaa0b13fdb79d7a4506fb491b39f13a7e67cf7ecfa847dc9c3326f18
  accessed_at: '2026-12-19T15:49:06.283024Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/nature05038
  locator: Methods, pp. 557–558, Study site and Field methods.
  summary: At the INTA Río Mayo experimental station in Chubut, Argentina, recently
    senesced leaves of Stipa speciosa, Poa ligularis and Stipa humilis supplied the
    litter mixture. The researchers established 50 plots of 1 m² in one grazing exclosure.
    Five plots supplied each condition. In the radiation experiment, litter in boxes
    remained in direct contact with soil. Ash-free dry matter was measured after 3.5,
    7, 12 and 18 months.
  snapshot_sha256: 1287a20bcd3bf4fc469d0da6129df55b4ecb7267b65c539381e394bc24ed138a
  accessed_at: '2026-12-19T15:49:06.283024Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/nature05038
  locator: Methods, p. 557, Field methods, and Fig. 1 caption.
  summary: Randomly assigned field plots received full sunlight, a filter attenuating
    wavelengths below 310 nm, or a screen blocking more than 90% of sunlight. Each
    light condition included plots assigned to the biocide treatment and water controls.
    Each plot began with five litterboxes. Figure 1 reports five plot replicates per
    condition with standard errors.
  snapshot_sha256: 1287a20bcd3bf4fc469d0da6129df55b4ecb7267b65c539381e394bc24ed138a
  accessed_at: '2026-12-19T15:49:06.283024Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/nature05038
  locator: Fig. 1a and Results, p. 556, final harvest.
  summary: At the final harvest, untreated litter under full sunlight, reduced UV-B
    or blocked total radiation retained approximately 60%, 73% and 81–82% of its initial
    organic matter, respectively. The corresponding biocide-treated means were about
    58%, 75% and 81–82%. The radiation effect on decomposition was significant (P
    < 0.001). The plotted blocked-total values imply roughly 18–19% loss. The adjacent
    text gives 10% loss.
  snapshot_sha256: 1287a20bcd3bf4fc469d0da6129df55b4ecb7267b65c539381e394bc24ed138a
  accessed_at: '2026-12-19T15:49:06.283024Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/nature05038
  locator: Fig. 1b, caption and Results, p. 556.
  summary: Fitting remaining organic matter over time gave the positive decay constant
    k, in yr⁻¹. The authors report k was 33% lower under reduced UV-B and 60% lower
    under blocked total radiation relative to full sunlight (P < 0.0001). The control
    plots without biocide gave approximate fitted means of 0.34, 0.27 and 0.16 yr⁻¹,
    in light-treatment order. The percentage reductions summarize the experiment across
    both biocide conditions.
  snapshot_sha256: 1287a20bcd3bf4fc469d0da6129df55b4ecb7267b65c539381e394bc24ed138a
  accessed_at: '2026-12-19T15:49:06.283024Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/nature05038
  locator: Table 2 and Results, p. 556, final-harvest litter.
  summary: In full sun, reduced UV-B and blocked total radiation, respectively, untreated
    litter yielded fungal counts of 9,050 ± 3,460, 3,037 ± 545 and 22,470 ± 3,865.
    Treated litter yielded zero in each light condition. Bacterial counts in the water
    controls were 195 ± 92, 153 ± 66 and 361 ± 104, versus 3 ± 1, 20 ± 9 and 22 ±
    10 in treated litter. The table reports colony-forming units per day, mean ± SEM,
    five plots per cell. Biocide had a significant overall effect on both culturable
    groups (P < 0.001).
  snapshot_sha256: 1287a20bcd3bf4fc469d0da6129df55b4ecb7267b65c539381e394bc24ed138a
  accessed_at: '2026-12-19T15:49:06.283024Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1038/nature05038
  locator: Fig. 1a–b and Results, p. 556, soil and litter biocide versus water.
  summary: Despite the lower microbial counts on treated litter, the field study detected
    no main effect of biocide on litter organic matter loss or k (P > 0.05). The radiation-by-biocide
    interaction for litter mass loss was also nonsignificant (P > 0.05). The tests
    do not quantify the fraction of litter carbon respired by microbes.
  snapshot_sha256: 1287a20bcd3bf4fc469d0da6129df55b4ecb7267b65c539381e394bc24ed138a
  accessed_at: '2026-12-19T15:49:06.283024Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1038/nature05038
  locator: Fig. 2a–b, Results p. 556 and Field methods p. 557.
  summary: A separate factorial experiment placed litterbags on plots receiving carbon,
    nitrogen, both or neither in the underlying soil. At the final harvest, all four
    groups retained about 52–57% of their initial organic matter. The authors detected
    no significant effect of substrate additions on litter decomposition (P > 0.05).
    These plots had no radiation or biocide treatment.
  snapshot_sha256: 1287a20bcd3bf4fc469d0da6129df55b4ecb7267b65c539381e394bc24ed138a
  accessed_at: '2026-12-19T15:49:06.283024Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/plant_litter.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000628
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/rio-mayo-steppe-plant-litter-and-solar-radiation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000628
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/rio-mayo-steppe-plant-litter-and-solar-radiation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/rio-mayo-steppe-plant-litter-and-solar-radiation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000628
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Solar radiation, microbial colonization and surface litter loss in the Río
    Mayo steppe
  outcome: supported
  summary: At one Patagonian steppe station, reducing the sunlight reaching local
    grass litter increased the fraction of organic matter remaining at the final harvest.
    An assigned biocide treatment reduced the colony counts recovered from litter.
    Neither that treatment nor separate soil carbon and nitrogen additions produced
    a detectable effect on litter decomposition. The source distinguishes direct mass
    measurements, fitted rates and final litter colony counts.
  target_ids:
  - ENVO:01000628
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: rio-mayo-steppe-plant-litter-and-solar-radiation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field exposure changed litter mass and the biocide treatment reduced detectable
    colony counts
  description: At one Patagonian steppe station, reducing the sunlight reaching local
    grass litter increased the fraction of organic matter remaining at the final harvest.
    An assigned biocide treatment reduced the colony counts recovered from litter.
    Neither that treatment nor separate soil carbon and nitrogen additions produced
    a detectable effect on litter decomposition. The source distinguishes direct mass
    measurements, fitted rates and final litter colony counts.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  target_ids:
  - ENVO:01000628
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plant_litter.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the Río Mayo field experiments on grass litter mass and microbial
    colonization.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the field allocation, physical litter fraction and site-specific sampled
    material.
  - Read final mass and fitted-rate panels independently and retain the blocked-light
    reporting discrepancy.
  - Confirm the final litter counts, their printed denominator and the null responses
    in both experiments.
  target_ids:
  - ENVO:01000628
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plant_litter.yaml
    role: Authoritative study graph
limitations:
- Fifty plots were established in a single grazing exclosure. Five plots supplied
  each condition. Litter containers and harvest dates within a plot add no independent
  sites. The radiation experiment used litterboxes and the separate substrate-addition
  experiment used litterbags.
- The mass endpoint is ash-free dry matter. Figure 1a places the last collection near
  1.6 yr, while Methods call it 18 months. Blocked-total markers there show about
  81–82% remaining, equivalent to roughly 18–19% loss, while the Results describe
  10% loss at the end. Both readings are retained.
- The fractional reductions of 33% and 60% apply to fitted decomposition constants.
  The experiment measured neither gas flux from the leaves nor photochemical products.
  Fragmentation, leaching and gas loss were not separately quantified in the mass
  balance.
- Colony counts in Table 2 measure the culturable fraction recovered from final-harvest
  litter. The headings use CFU per day for the stated 24-hour count. They give neither
  a count per gram of litter nor total microbial biomass. Table 1 assays soil independently.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T084437Z-gobabeb-sand-burial-and-grass-litter-moisture
  relationship: follows_up
```
