# Carbon, bulk density and cation exchange capacity in a cultivated green-roof soil in Paris

- Review: 20261217T065115Z-paris-rooftop-compost-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T06:49:16.091551Z
- Finished UTC: 2026-12-17T06:51:15.035096Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The upper soil layer of three planted rooftop beds in Paris had a lower organic carbon concentration at year five than at year two. Its year-five bulk density and its cation exchange capacity at both sampling dates exceeded the values measured in the compost used to form that layer. Each spring the researchers restored the bed height with fresh compost.

## Scope And Provenance

The upper soil layer in three planted green-roof beds established in 2012 at AgroParisTech, Paris, France, and its compost parent material.

Selection: The soil supported vegetation on a building roof and was sampled independently of the lower layer. The native GOLD 7135 path and soil-only definition support this independent example. The garden-soil parent exclusion was retained.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d7d64a1db48cd692fb1678e6a676811c9d5040b0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5d6193a7b8 | data/habitats/terrestrial/green_roof.yaml | generated | green roof soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |

## Scientific And Domain Assessments

### Development of organic carbon concentration, bulk density and cation exchange capacity in green-roof soil

evidence: supported. Targets: habitatmech:GOLD.5d6193a7b8.

In March 2012 three planted beds on an AgroParisTech rooftop in Paris received a 15 cm layer of green-waste compost over 15 cm of crushed wood. From this design, designated L, the researchers cored the upper and lower soil layers separately after two and five years. Fresh compost was added at the start of each cropping season to restore bed height. Organic carbon in the upper soil layer declined from 234.7 ± 16.3 g/kg dry matter at year two to 184.3 ± 21.5 at year five. Dry combustion supplied the concentrations. The original compost had 230 ± 22.6 g/kg. Table 4 places the parent compost and year-two soil in group c and the year-five soil in group d (P &lt; 0.05 for groups with no letter in common). The upper soil layer at year five had a bulk density of 0.40 ± 0.01 g/cm³, compared with 0.20 ± 0.02 g/cm³ in its green-waste-compost parent material. The Table 4 groups a and cd differ at P &lt; 0.05. The year-two upper-layer bulk density cell is empty. Cation exchange capacity was 40.6 ± 1.3 cmol of charge/kg in the compost parent material, 53.4 ± 2.6 in the upper soil layer at year two and 54.2 ± 2.7 at year five. Table 4 assigns the parent compost to group c and both roof-soil measurements to group b (P &lt; 0.05 for groups with no letter in common).

## Findings

### F1: The Paris upper soil layer has directly measured changes during five years of rooftop cultivation

minor / open / confirmed; issue key: paris-rooftop-compost-soil.

In March 2012 three planted beds on an AgroParisTech rooftop in Paris received a 15 cm layer of green-waste compost over 15 cm of crushed wood. From this design, designated L, the researchers cored the upper and lower soil layers separately after two and five years. Fresh compost was added at the start of each cropping season to restore bed height. Organic carbon in the upper soil layer declined from 234.7 ± 16.3 g/kg dry matter at year two to 184.3 ± 21.5 at year five. Dry combustion supplied the concentrations. The original compost had 230 ± 22.6 g/kg. Table 4 places the parent compost and year-two soil in group c and the year-five soil in group d (P &lt; 0.05 for groups with no letter in common). The upper soil layer at year five had a bulk density of 0.40 ± 0.01 g/cm³, compared with 0.20 ± 0.02 g/cm³ in its green-waste-compost parent material. The Table 4 groups a and cd differ at P &lt; 0.05. The year-two upper-layer bulk density cell is empty. Cation exchange capacity was 40.6 ± 1.3 cmol of charge/kg in the compost parent material, 53.4 ± 2.6 in the upper soil layer at year two and 54.2 ± 2.7 at year five. Table 4 assigns the parent compost to group c and both roof-soil measurements to group b (P &lt; 0.05 for groups with no letter in common).

## Recommended Actions And Acceptance Checks

### ACT1

Add the Paris upper-layer measurements with distinct comparisons to the parent compost and between the two soil sampling years.

- Preserve all three existing graphs, their history, the GOLD path and the garden-soil parent exclusion.
- Compare the year-two and year-five upper-layer rows and bulk-density reference directly against Table 4.
- Run the forced one-owner canary, closed schema and strict evidence checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/green_roof.yaml; Native identity and source attestation | supports | The soil supported vegetation on a building roof and was sampled independently of the lower layer. The native GOLD 7135 path and soil-only definition support this independent example. The garden-soil parent exclusion was retained. |
| E2 | https://doi.org/10.3390/ijerph17093210; Sections 2.1.1–2.2.2 and Figure 3, L plots and soil sampling | supports | In March 2012 three planted beds on an AgroParisTech rooftop in Paris received a 15 cm layer of green-waste compost over 15 cm of crushed wood. From this design, designated L, the researchers cored the upper and lower soil layers separately after two and five years. Fresh compost was added at the start of each cropping season to restore bed height. |
| E3 | https://doi.org/10.3390/ijerph17093210; Table 4, organic carbon column, GW compost and L Upper rows | supports | Organic carbon in the upper soil layer declined from 234.7 ± 16.3 g/kg dry matter at year two to 184.3 ± 21.5 at year five. Dry combustion supplied the concentrations. The original compost had 230 ± 22.6 g/kg. Table 4 places the parent compost and year-two soil in group c and the year-five soil in group d (P &lt; 0.05 for groups with no letter in common). |
| E4 | https://doi.org/10.3390/ijerph17093210; Table 4, bulk density column, GW compost and L Upper rows | supports | The upper soil layer at year five had a bulk density of 0.40 ± 0.01 g/cm³, compared with 0.20 ± 0.02 g/cm³ in its green-waste-compost parent material. The Table 4 groups a and cd differ at P &lt; 0.05. The year-two upper-layer bulk density cell is empty. |
| E5 | https://doi.org/10.3390/ijerph17093210; Table 4, CEC column, GW compost and L Upper rows | supports | Cation exchange capacity was 40.6 ± 1.3 cmol of charge/kg in the compost parent material, 53.4 ± 2.6 in the upper soil layer at year two and 54.2 ± 2.7 at year five. Table 4 assigns the parent compost to group c and both roof-soil measurements to group b (P &lt; 0.05 for groups with no letter in common). |

## Limits And Additional Notes

- Three 0.64 m² beds of the layered design were studied on one rooftop. Samples at years two and five came from the same set of beds. The researchers assayed the green-waste compost parent material separately. The source gives a triplicate bed design and does not specify a separate number of independent compost batches.
- Table 4 gives the upper soil layer separately from the crushed-wood lower layer. Its comparisons apply within a bed design and against the parent materials. It does not identify the dispersion statistic beside the means. Table 5 stocks combine concentration, volume and density, and Figure 4 monitors thickness of the entire bed.
- Compost replenishment, changing crops, irrigation and biological activity co-occurred during the field experiment. It does not apportion the carbon, density or exchange-capacity changes among these processes. A concentration decline alone does not measure carbon loss per bed or mineralization.
- The field study is independent of the GOLD source path. The existing exclusion of a garden-soil parent remains justified for the broader green-roof soil record.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T065115Z-paris-rooftop-compost-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon, bulk density and cation exchange capacity in a cultivated green-roof
  soil in Paris
started_at: '2026-12-17T06:49:16.091551Z'
finished_at: '2026-12-17T06:51:15.035096Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the author original, Table 4 and its within-treatment
    statistical scope to the experimental units and sampling Methods. A second reader
    checked the source rows and separate measurement of the upper layer.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The upper soil layer of three planted rooftop beds in Paris had a lower organic
  carbon concentration at year five than at year two. Its year-five bulk density and
  its cation exchange capacity at both sampling dates exceeded the values measured
  in the compost used to form that layer. Each spring the researchers restored the
  bed height with fresh compost.
source:
  git_revision: d7d64a1db48cd692fb1678e6a676811c9d5040b0
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/green_roof.yaml
    sha256: b30f33f973f6dba2e9d304eddd1e6cd172b3f0da4652f07c89e7882028c53996
    role: target
  - path: reviews/structured/20261216T231334Z-corvallis-green-roof-shade/review.yaml
    sha256: cb7efe79c27ce3e1f86a6485048fd9bb3605428840eb631150b88dc71acc004e
    role: context
targets:
- target_id: habitatmech:GOLD.5d6193a7b8
  label: green roof soil
  path: data/habitats/terrestrial/green_roof.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
scope:
  description: The upper soil layer in three planted green-roof beds established in
    2012 at AgroParisTech, Paris, France, and its compost parent material.
  selection: The soil supported vegetation on a building roof and was sampled independently
    of the lower layer. The native GOLD 7135 path and soil-only definition support
    this independent example. The garden-soil parent exclusion was retained.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5d6193a7b8
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/green_roof.yaml
  locator: Native identity and source attestation
  summary: The soil supported vegetation on a building roof and was sampled independently
    of the lower layer. The native GOLD 7135 path and soil-only definition support
    this independent example. The garden-soil parent exclusion was retained.
  snapshot_sha256: b30f33f973f6dba2e9d304eddd1e6cd172b3f0da4652f07c89e7882028c53996
  accessed_at: '2026-12-17T06:51:15.035096Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph17093210
  locator: Sections 2.1.1–2.2.2 and Figure 3, L plots and soil sampling
  summary: In March 2012 three planted beds on an AgroParisTech rooftop in Paris received
    a 15 cm layer of green-waste compost over 15 cm of crushed wood. From this design,
    designated L, the researchers cored the upper and lower soil layers separately
    after two and five years. Fresh compost was added at the start of each cropping
    season to restore bed height.
  snapshot_sha256: 278bc7a7870e76fe6def21e875b448e8c9773e3548a5d4651b386de775c14f90
  accessed_at: '2026-12-17T06:51:15.035096Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph17093210
  locator: Table 4, organic carbon column, GW compost and L Upper rows
  summary: Organic carbon in the upper soil layer declined from 234.7 ± 16.3 g/kg
    dry matter at year two to 184.3 ± 21.5 at year five. Dry combustion supplied the
    concentrations. The original compost had 230 ± 22.6 g/kg. Table 4 places the parent
    compost and year-two soil in group c and the year-five soil in group d (P < 0.05
    for groups with no letter in common).
  snapshot_sha256: 278bc7a7870e76fe6def21e875b448e8c9773e3548a5d4651b386de775c14f90
  accessed_at: '2026-12-17T06:51:15.035096Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph17093210
  locator: Table 4, bulk density column, GW compost and L Upper rows
  summary: The upper soil layer at year five had a bulk density of 0.40 ± 0.01 g/cm³,
    compared with 0.20 ± 0.02 g/cm³ in its green-waste-compost parent material. The
    Table 4 groups a and cd differ at P < 0.05. The year-two upper-layer bulk density
    cell is empty.
  snapshot_sha256: 278bc7a7870e76fe6def21e875b448e8c9773e3548a5d4651b386de775c14f90
  accessed_at: '2026-12-17T06:51:15.035096Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph17093210
  locator: Table 4, CEC column, GW compost and L Upper rows
  summary: Cation exchange capacity was 40.6 ± 1.3 cmol of charge/kg in the compost
    parent material, 53.4 ± 2.6 in the upper soil layer at year two and 54.2 ± 2.7
    at year five. Table 4 assigns the parent compost to group c and both roof-soil
    measurements to group b (P < 0.05 for groups with no letter in common).
  snapshot_sha256: 278bc7a7870e76fe6def21e875b448e8c9773e3548a5d4651b386de775c14f90
  accessed_at: '2026-12-17T06:51:15.035096Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/green_roof.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/paris-rooftop-compost-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/paris-rooftop-compost-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/paris-rooftop-compost-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Development of organic carbon concentration, bulk density and cation exchange
    capacity in green-roof soil
  outcome: supported
  summary: In March 2012 three planted beds on an AgroParisTech rooftop in Paris received
    a 15 cm layer of green-waste compost over 15 cm of crushed wood. From this design,
    designated L, the researchers cored the upper and lower soil layers separately
    after two and five years. Fresh compost was added at the start of each cropping
    season to restore bed height. Organic carbon in the upper soil layer declined
    from 234.7 ± 16.3 g/kg dry matter at year two to 184.3 ± 21.5 at year five. Dry
    combustion supplied the concentrations. The original compost had 230 ± 22.6 g/kg.
    Table 4 places the parent compost and year-two soil in group c and the year-five
    soil in group d (P < 0.05 for groups with no letter in common). The upper soil
    layer at year five had a bulk density of 0.40 ± 0.01 g/cm³, compared with 0.20
    ± 0.02 g/cm³ in its green-waste-compost parent material. The Table 4 groups a
    and cd differ at P < 0.05. The year-two upper-layer bulk density cell is empty.
    Cation exchange capacity was 40.6 ± 1.3 cmol of charge/kg in the compost parent
    material, 53.4 ± 2.6 in the upper soil layer at year two and 54.2 ± 2.7 at year
    five. Table 4 assigns the parent compost to group c and both roof-soil measurements
    to group b (P < 0.05 for groups with no letter in common).
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: paris-rooftop-compost-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Paris upper soil layer has directly measured changes during five years
    of rooftop cultivation
  description: In March 2012 three planted beds on an AgroParisTech rooftop in Paris
    received a 15 cm layer of green-waste compost over 15 cm of crushed wood. From
    this design, designated L, the researchers cored the upper and lower soil layers
    separately after two and five years. Fresh compost was added at the start of each
    cropping season to restore bed height. Organic carbon in the upper soil layer
    declined from 234.7 ± 16.3 g/kg dry matter at year two to 184.3 ± 21.5 at year
    five. Dry combustion supplied the concentrations. The original compost had 230
    ± 22.6 g/kg. Table 4 places the parent compost and year-two soil in group c and
    the year-five soil in group d (P < 0.05 for groups with no letter in common).
    The upper soil layer at year five had a bulk density of 0.40 ± 0.01 g/cm³, compared
    with 0.20 ± 0.02 g/cm³ in its green-waste-compost parent material. The Table 4
    groups a and cd differ at P < 0.05. The year-two upper-layer bulk density cell
    is empty. Cation exchange capacity was 40.6 ± 1.3 cmol of charge/kg in the compost
    parent material, 53.4 ± 2.6 in the upper soil layer at year two and 54.2 ± 2.7
    at year five. Table 4 assigns the parent compost to group c and both roof-soil
    measurements to group b (P < 0.05 for groups with no letter in common).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Paris upper-layer measurements with distinct comparisons to
    the parent compost and between the two soil sampling years.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all three existing graphs, their history, the GOLD path and the garden-soil
    parent exclusion.
  - Compare the year-two and year-five upper-layer rows and bulk-density reference
    directly against Table 4.
  - Run the forced one-owner canary, closed schema and strict evidence checks.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
limitations:
- Three 0.64 m² beds of the layered design were studied on one rooftop. Samples at
  years two and five came from the same set of beds. The researchers assayed the green-waste
  compost parent material separately. The source gives a triplicate bed design and
  does not specify a separate number of independent compost batches.
- Table 4 gives the upper soil layer separately from the crushed-wood lower layer.
  Its comparisons apply within a bed design and against the parent materials. It does
  not identify the dispersion statistic beside the means. Table 5 stocks combine concentration,
  volume and density, and Figure 4 monitors thickness of the entire bed.
- Compost replenishment, changing crops, irrigation and biological activity co-occurred
  during the field experiment. It does not apportion the carbon, density or exchange-capacity
  changes among these processes. A concentration decline alone does not measure carbon
  loss per bed or mineralization.
- The field study is independent of the GOLD source path. The existing exclusion of
  a garden-soil parent remains justified for the broader green-roof soil record.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T231334Z-corvallis-green-roof-shade
  relationship: Earlier studies measured fungal responses to soil inoculation, water
    content during rooftop wetting and the thermal response to shading. The Paris
    experiment follows the upper soil layer over five growing years.
```
