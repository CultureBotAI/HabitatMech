# Review the Sourhope plant-free bulk-soil carbon measurements

- Review: 20261217T165627Z-sourhope-bare-bulk-soil-carbon-turnover
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T16:54:16.785688Z
- Finished UTC: 2026-12-17T16:56:27.932248Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil collected after three years of plant exclusion had fewer microbial lipids per unit dry soil than the neighboring vegetated area. During incubation, glucose and glycine increased cumulative release of native carbon above the water control in the bare soil.

## Scope And Provenance

Assess plant-excluded bulk soil, its lipid biomass estimate and isotope-partitioned respiration.

Selection: The exact ENVO term describes soil outside plant root systems. The investigators kept the bare source plot plant-free for three years. After collecting the topsoil, they sieved it and removed roots. Only the bare material is the example of this habitat. Its vegetated neighbor supplies a comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 833ca0803149ed8e7b347ac796ea7d82227718cf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005802 | data/habitats/terrestrial/bulk_soil.yaml | generated | bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005802 | The native validation passed. |
| overlay | passed | True | ENVO:00005802 | The native validation passed. |
| strict | passed | True | ENVO:00005802 | The native validation passed. |

## Scientific And Domain Assessments

### Soil microbial lipids and carbon mineralization after plant exclusion at Sourhope

evidence: supported. Targets: ENVO:00005802.

At Rigg Foot, Sourhope, Scotland, a permeable black membrane covered a 4 m² defoliated grassland plot for three years. The plot lay within one selected 10 m² grassland block. Three 60 × 60 cm soil monoliths per cover type were sampled to 10 cm in autumn. The investigators removed roots before assaying the soil. The three bare samples came from one field treatment area. Table 1 reports 57.47 ± 1.91 µg total phospholipid fatty acids per g dry bare soil, compared with 102.40 ± 9.11 in the neighboring vegetated soil (means ± SE, three monoliths per area). The authors used summed lipids to estimate microbial biomass. Their comparison gave F = 23.27 and P = 0.008. Soil moisture and pH comparisons gave P = 0.86 and 0.22, respectively. The investigators incubated portions of the field soils with labeled carbon substrates or a water control. They distinguished substrate-derived carbon dioxide from respiration of unlabeled native soil carbon using headspace carbon isotopes. Measurements covered 193 hours, with three microcosms per treatment and destructive sampling time. Sampling the gas repeatedly did not increase field replication. After 193 hours, the bare-soil aliquots given labeled glucose or glycine had respired 61% or 51% more native carbon, respectively, than the bare-soil water control. In vegetated soil the corresponding means were 11% and 7% below its own water control. The authors give P = 0.29 for the comparison among substrate types within bare soil. No treatment-specific P for either excess over water was reported. The cumulative amount of added glucose carbon recovered as carbon dioxide was higher in vegetated-origin than bare-origin soil (F = 11.32, P &lt; 0.05). The glycine comparison had the same direction (F = 336.72, P &lt; 0.05). Within the bare soil the authors found no significant difference between glucose and glycine in respiration of the added carbon. The three monoliths subsample one field plot per cover history. The field comparison includes the effects of the membrane and prior loss of vegetation. The plotted excess of native carbon dioxide over its water control includes possible contributions from living biomass and previously nonliving organic matter. No isotopic rate was measured in the field. The substrate-specific F tests compare soil origins, while P = 0.29 pertains to substrate type within bare soil.

## Findings

### F1: Bulk soil needs the independent Sourhope plant-exclusion evidence

minor / open / confirmed; issue key: sourhope-bare-bulk-soil-carbon-turnover.

Soil collected after three years of plant exclusion had fewer microbial lipids per unit dry soil than the neighboring vegetated area. During incubation, glucose and glycine increased cumulative release of native carbon above the water control in the bare soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed microbial lipid contrast and incubated carbon partitioning for the plant-free soil.

- Preserve the two earlier soil studies and their histories.
- Document the field identity of the bare material and the separate vegetated comparison.
- Attribute each ratio to its water control and each significance test to its actual comparison.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00005802; Native definition and two source attestations. | supports | The exact ENVO term describes soil outside plant root systems. The investigators kept the bare source plot plant-free for three years. After collecting the topsoil, they sieved it and removed roots. Only the bare material is the example of this habitat. Its vegetated neighbor supplies a comparison. |
| E2 | https://doi.org/10.3389/fmicb.2013.00253; Sampling and field treatment, p. 2, and laboratory design. | supports | At Rigg Foot, Sourhope, Scotland, a permeable black membrane covered a 4 m² defoliated grassland plot for three years. The plot lay within one selected 10 m² grassland block. Three 60 × 60 cm soil monoliths per cover type were sampled to 10 cm in autumn. The investigators removed roots before assaying the soil. The three bare samples came from one field treatment area. The investigators incubated portions of the field soils with labeled carbon substrates or a water control. They distinguished substrate-derived carbon dioxide from respiration of unlabeled native soil carbon using headspace carbon isotopes. Measurements covered 193 hours, with three microcosms per treatment and destructive sampling time. Sampling the gas repeatedly did not increase field replication. |
| E3 | https://doi.org/10.3389/fmicb.2013.00253; Table 1, Figure 1 and Results, pp. 4–5. | supports | Table 1 reports 57.47 ± 1.91 µg total phospholipid fatty acids per g dry bare soil, compared with 102.40 ± 9.11 in the neighboring vegetated soil (means ± SE, three monoliths per area). The authors used summed lipids to estimate microbial biomass. Their comparison gave F = 23.27 and P = 0.008. Soil moisture and pH comparisons gave P = 0.86 and 0.22, respectively. After 193 hours, the bare-soil aliquots given labeled glucose or glycine had respired 61% or 51% more native carbon, respectively, than the bare-soil water control. In vegetated soil the corresponding means were 11% and 7% below its own water control. The authors give P = 0.29 for the comparison among substrate types within bare soil. No treatment-specific P for either excess over water was reported. The cumulative amount of added glucose carbon recovered as carbon dioxide was higher in vegetated-origin than bare-origin soil (F = 11.32, P &lt; 0.05). The glycine comparison had the same direction (F = 336.72, P &lt; 0.05). Within the bare soil the authors found no significant difference between glucose and glycine in respiration of the added carbon. The three monoliths subsample one field plot per cover history. The field comparison includes the effects of the membrane and prior loss of vegetation. The plotted excess of native carbon dioxide over its water control includes possible contributions from living biomass and previously nonliving organic matter. No isotopic rate was measured in the field. The substrate-specific F tests compare soil origins, while P = 0.29 pertains to substrate type within bare soil. |
| E4 | 20261216T133051Z-hartley-bare-bulk-soil-warming; York bare-soil warming record and precursor studies. | supports | The earlier graphs concern boreal mesh-bag nitrogen loss and soil warming and water content in York. This source measured lipid biomass and isotope-partitioned native carbon respiration in plant-free Scottish soil. A separate Sourhope textile study measured cotton cloth strength after pasture liming. |

## Limits And Additional Notes

- The three monoliths subsample one field plot per cover history. The field comparison includes the effects of the membrane and prior loss of vegetation. The plotted excess of native carbon dioxide over its water control includes possible contributions from living biomass and previously nonliving organic matter. No isotopic rate was measured in the field. The substrate-specific F tests compare soil origins, while P = 0.29 pertains to substrate type within bare soil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T165627Z-sourhope-bare-bulk-soil-carbon-turnover
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Sourhope plant-free bulk-soil carbon measurements
started_at: '2026-12-17T16:54:16.785688Z'
finished_at: '2026-12-17T16:56:27.932248Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the primary journal PDF, the area selection and vegetation
    exclusion, Table 1, Figure 1 and the corresponding factorial contrasts. A second
    reader verified the plot history, biomass concentrations and uncertainty, incubation
    comparisons and limits of field replication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil collected after three years of plant exclusion had fewer microbial lipids
  per unit dry soil than the neighboring vegetated area. During incubation, glucose
  and glycine increased cumulative release of native carbon above the water control
  in the bare soil.
source:
  git_revision: 833ca0803149ed8e7b347ac796ea7d82227718cf
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil.yaml
    sha256: dff19265f1df1d32eb1a9732ae2cc2d9ca63b630c625cfbf91e44ca34f4e4958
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
  - path: data/habitats/terrestrial/bulk_soil.yaml
    sha256: 2c19f3f569ae9102bffd8507c532475d14c83477582042f3df6affc62ebbf2a7
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261216T133051Z-hartley-bare-bulk-soil-warming/review.yaml
    sha256: 82b0d96463c82f4b97b1198abd8b8484a06b73cabbc4eb4861a6d91e3fcaa194
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005802
  label: bulk soil
  path: data/habitats/terrestrial/bulk_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Authoritative study graph
scope:
  description: Assess plant-excluded bulk soil, its lipid biomass estimate and isotope-partitioned
    respiration.
  selection: The exact ENVO term describes soil outside plant root systems. The investigators
    kept the bare source plot plant-free for three years. After collecting the topsoil,
    they sieved it and removed roots. Only the bare material is the example of this
    habitat. Its vegetated neighbor supplies a comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005802
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00005802
  locator: Native definition and two source attestations.
  summary: The exact ENVO term describes soil outside plant root systems. The investigators
    kept the bare source plot plant-free for three years. After collecting the topsoil,
    they sieved it and removed roots. Only the bare material is the example of this
    habitat. Its vegetated neighbor supplies a comparison.
  snapshot_sha256: 2c19f3f569ae9102bffd8507c532475d14c83477582042f3df6affc62ebbf2a7
  accessed_at: '2026-12-17T16:56:27.932248Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2013.00253
  locator: Sampling and field treatment, p. 2, and laboratory design.
  summary: At Rigg Foot, Sourhope, Scotland, a permeable black membrane covered a
    4 m² defoliated grassland plot for three years. The plot lay within one selected
    10 m² grassland block. Three 60 × 60 cm soil monoliths per cover type were sampled
    to 10 cm in autumn. The investigators removed roots before assaying the soil.
    The three bare samples came from one field treatment area. The investigators incubated
    portions of the field soils with labeled carbon substrates or a water control.
    They distinguished substrate-derived carbon dioxide from respiration of unlabeled
    native soil carbon using headspace carbon isotopes. Measurements covered 193 hours,
    with three microcosms per treatment and destructive sampling time. Sampling the
    gas repeatedly did not increase field replication.
  snapshot_sha256: d586ef9ba206d5830c2a9ee13f7cfcf2653ca56d6d8064b9535437e54a641182
  accessed_at: '2026-12-17T16:56:27.932248Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2013.00253
  locator: Table 1, Figure 1 and Results, pp. 4–5.
  summary: Table 1 reports 57.47 ± 1.91 µg total phospholipid fatty acids per g dry
    bare soil, compared with 102.40 ± 9.11 in the neighboring vegetated soil (means
    ± SE, three monoliths per area). The authors used summed lipids to estimate microbial
    biomass. Their comparison gave F = 23.27 and P = 0.008. Soil moisture and pH comparisons
    gave P = 0.86 and 0.22, respectively. After 193 hours, the bare-soil aliquots
    given labeled glucose or glycine had respired 61% or 51% more native carbon, respectively,
    than the bare-soil water control. In vegetated soil the corresponding means were
    11% and 7% below its own water control. The authors give P = 0.29 for the comparison
    among substrate types within bare soil. No treatment-specific P for either excess
    over water was reported. The cumulative amount of added glucose carbon recovered
    as carbon dioxide was higher in vegetated-origin than bare-origin soil (F = 11.32,
    P < 0.05). The glycine comparison had the same direction (F = 336.72, P < 0.05).
    Within the bare soil the authors found no significant difference between glucose
    and glycine in respiration of the added carbon. The three monoliths subsample
    one field plot per cover history. The field comparison includes the effects of
    the membrane and prior loss of vegetation. The plotted excess of native carbon
    dioxide over its water control includes possible contributions from living biomass
    and previously nonliving organic matter. No isotopic rate was measured in the
    field. The substrate-specific F tests compare soil origins, while P = 0.29 pertains
    to substrate type within bare soil.
  snapshot_sha256: 113d7a30016171d9ce8ab3feceb654855d960f8b3168cc7925eaf13ebac053ed
  accessed_at: '2026-12-17T16:56:27.932248Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T133051Z-hartley-bare-bulk-soil-warming
  locator: York bare-soil warming record and precursor studies.
  summary: The earlier graphs concern boreal mesh-bag nitrogen loss and soil warming
    and water content in York. This source measured lipid biomass and isotope-partitioned
    native carbon respiration in plant-free Scottish soil. A separate Sourhope textile
    study measured cotton cloth strength after pasture liming.
  snapshot_sha256: 82b0d96463c82f4b97b1198abd8b8484a06b73cabbc4eb4861a6d91e3fcaa194
  accessed_at: '2026-12-17T16:56:27.932248Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005802
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/sourhope-bare-bulk-soil-carbon-turnover/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005802
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/sourhope-bare-bulk-soil-carbon-turnover/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/sourhope-bare-bulk-soil-carbon-turnover/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005802
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil microbial lipids and carbon mineralization after plant exclusion at
    Sourhope
  outcome: supported
  summary: At Rigg Foot, Sourhope, Scotland, a permeable black membrane covered a
    4 m² defoliated grassland plot for three years. The plot lay within one selected
    10 m² grassland block. Three 60 × 60 cm soil monoliths per cover type were sampled
    to 10 cm in autumn. The investigators removed roots before assaying the soil.
    The three bare samples came from one field treatment area. Table 1 reports 57.47
    ± 1.91 µg total phospholipid fatty acids per g dry bare soil, compared with 102.40
    ± 9.11 in the neighboring vegetated soil (means ± SE, three monoliths per area).
    The authors used summed lipids to estimate microbial biomass. Their comparison
    gave F = 23.27 and P = 0.008. Soil moisture and pH comparisons gave P = 0.86 and
    0.22, respectively. The investigators incubated portions of the field soils with
    labeled carbon substrates or a water control. They distinguished substrate-derived
    carbon dioxide from respiration of unlabeled native soil carbon using headspace
    carbon isotopes. Measurements covered 193 hours, with three microcosms per treatment
    and destructive sampling time. Sampling the gas repeatedly did not increase field
    replication. After 193 hours, the bare-soil aliquots given labeled glucose or
    glycine had respired 61% or 51% more native carbon, respectively, than the bare-soil
    water control. In vegetated soil the corresponding means were 11% and 7% below
    its own water control. The authors give P = 0.29 for the comparison among substrate
    types within bare soil. No treatment-specific P for either excess over water was
    reported. The cumulative amount of added glucose carbon recovered as carbon dioxide
    was higher in vegetated-origin than bare-origin soil (F = 11.32, P < 0.05). The
    glycine comparison had the same direction (F = 336.72, P < 0.05). Within the bare
    soil the authors found no significant difference between glucose and glycine in
    respiration of the added carbon. The three monoliths subsample one field plot
    per cover history. The field comparison includes the effects of the membrane and
    prior loss of vegetation. The plotted excess of native carbon dioxide over its
    water control includes possible contributions from living biomass and previously
    nonliving organic matter. No isotopic rate was measured in the field. The substrate-specific
    F tests compare soil origins, while P = 0.29 pertains to substrate type within
    bare soil.
  target_ids:
  - ENVO:00005802
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: sourhope-bare-bulk-soil-carbon-turnover
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Bulk soil needs the independent Sourhope plant-exclusion evidence
  description: Soil collected after three years of plant exclusion had fewer microbial
    lipids per unit dry soil than the neighboring vegetated area. During incubation,
    glucose and glycine increased cumulative release of native carbon above the water
    control in the bare soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005802
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed microbial lipid contrast and incubated carbon partitioning
    for the plant-free soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the two earlier soil studies and their histories.
  - Document the field identity of the bare material and the separate vegetated comparison.
  - Attribute each ratio to its water control and each significance test to its actual
    comparison.
  target_ids:
  - ENVO:00005802
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Authoritative study graph
limitations:
- The three monoliths subsample one field plot per cover history. The field comparison
  includes the effects of the membrane and prior loss of vegetation. The plotted excess
  of native carbon dioxide over its water control includes possible contributions
  from living biomass and previously nonliving organic matter. No isotopic rate was
  measured in the field. The substrate-specific F tests compare soil origins, while
  P = 0.29 pertains to substrate type within bare soil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T133051Z-hartley-bare-bulk-soil-warming
  relationship: The earlier graphs concern boreal mesh-bag nitrogen loss and soil
    warming and water content in York. This source measured lipid biomass and isotope-partitioned
    native carbon respiration in plant-free Scottish soil. A separate Sourhope textile
    study measured cotton cloth strength after pasture liming.
```
