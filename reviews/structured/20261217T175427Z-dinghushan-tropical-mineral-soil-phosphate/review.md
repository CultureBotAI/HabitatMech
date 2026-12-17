# Review field phosphate addition to tropical forest mineral soil at Dinghushan

- Review: 20261217T175427Z-dinghushan-tropical-mineral-soil-phosphate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T17:48:08.037378Z
- Finished UTC: 2026-12-17T17:54:27.689060Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Phosphate addition increased microbial biomass carbon in the old-growth stand and extractable phosphorus in all three stands. The younger stands had no significant microbial biomass response.

## Scope And Provenance

Assess directly measured mineral-soil microbial biomass and available phosphorus after factorial fertilization.

Selection: Zhu and colleagues sampled the upper 0–10 cm of mineral soil in an old-growth broadleaf forest, a younger mixed pine–broadleaf forest and a younger pine forest in the Dinghushan Biosphere Reserve in Guangdong, China. Three randomly placed cores contributed to each plot composite.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c0a8e5b25527a51e60adaa3cfa31291e50417b3f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6b897bb191 | data/habitats/terrestrial/mineral_soil.yaml | generated | tropical forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |

## Scientific And Domain Assessments

### Dinghushan mineral soil microbial biomass and extractable phosphorus after field fertilization

evidence: supported. Targets: habitatmech:GOLD.6b897bb191.

Zhu and colleagues sampled the upper 0–10 cm of mineral soil in an old-growth broadleaf forest, a younger mixed pine–broadleaf forest and a younger pine forest in the Dinghushan Biosphere Reserve in Guangdong, China. Three randomly placed cores contributed to each plot composite. Starting in February 2007, the investigators randomly allocated 5 × 5 m plots within each forest to water only, nitrogen, phosphate or both additions. Each arm had five plots per forest. The P treatments supplied 150 kg P ha⁻¹ yr⁻¹. Mineral soil was collected once after 2.5 years in August 2009. In the old-growth stand, phosphate alone raised microbial biomass carbon by 33.1% over the water control. Mean concentrations in Fig. 3a are approximately 730 and 970 mg C kg⁻¹ soil, control and phosphate respectively (bars show +1 SE, five plots per arm). Lowercase Tukey’s b groups b and a differ at P &lt; 0.05. The full factorial test in Table 2 detected a P main effect in this stand (P &lt; 0.05). In the younger mixed and pine stands, phosphate-only/control ratios of microbial biomass carbon were 1.32 and 0.93, respectively. Neither stand had a significant P effect on microbial biomass carbon. The study estimated biomass by fumigation extraction in a composite from each plot. Phosphate-only/control ratios of extractable soil phosphorus were 2.47 in the old-growth stand, 1.60 in the mixed stand and 1.53 in the pine stand. Table 2 gives within-stand P main effects of P &lt; 0.001, P &lt; 0.01 and P &lt; 0.01, respectively. Figure 1b separates phosphate and control within all three stands by Tukey’s b groups. The authors report 1.76 mg P kg⁻¹ in the old-growth control. Each forest type was represented by one stand. The plot replicates support within-stand treatment contrasts. Microbial biomass carbon is a pool-size estimate at the sampling date. No measurement apportioned the soil phosphorus changes to microbial mineralization, soil sorption, plant inputs or leaching.

## Findings

### F1: Dinghushan mineral soil supports a replicated plot-scale comparison of nutrient additions

minor / open / confirmed; issue key: dinghushan-tropical-mineral-soil-phosphate.

Phosphate addition increased microbial biomass carbon in the old-growth stand and extractable phosphorus in all three stands. The younger stands had no significant microbial biomass response.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field phosphorus treatment and its measured mineral soil microbial biomass and extractable P responses.

- Preserve the two earlier studies, including the corrected Gigante measurements, and preserve the native identity.
- Retain the one-stand-per-forest-type design and distinguish within-stand effects from comparisons among forest types.
- Retain the younger-stand null biomass findings and the available-P results from all three stands.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.6b897bb191; Native definition, frozen source and existing mineral-soil studies. | supports | Zhu and colleagues sampled the upper 0–10 cm of mineral soil in an old-growth broadleaf forest, a younger mixed pine–broadleaf forest and a younger pine forest in the Dinghushan Biosphere Reserve in Guangdong, China. Three randomly placed cores contributed to each plot composite. |
| E2 | DOI:10.1038/srep07923; Methods, field nutrient treatments and 0–10 cm mineral soil sampling. | supports | Starting in February 2007, the investigators randomly allocated 5 × 5 m plots within each forest to water only, nitrogen, phosphate or both additions. Each arm had five plots per forest. The P treatments supplied 150 kg P ha⁻¹ yr⁻¹. Mineral soil was collected once after 2.5 years in August 2009. |
| E3 | DOI:10.1038/srep07923; Figs. 1b and 3a, Table 2 and associated Results. | supports | In the old-growth stand, phosphate alone raised microbial biomass carbon by 33.1% over the water control. Mean concentrations in Fig. 3a are approximately 730 and 970 mg C kg⁻¹ soil, control and phosphate respectively (bars show +1 SE, five plots per arm). Lowercase Tukey’s b groups b and a differ at P &lt; 0.05. The full factorial test in Table 2 detected a P main effect in this stand (P &lt; 0.05). In the younger mixed and pine stands, phosphate-only/control ratios of microbial biomass carbon were 1.32 and 0.93, respectively. Neither stand had a significant P effect on microbial biomass carbon. The study estimated biomass by fumigation extraction in a composite from each plot. Phosphate-only/control ratios of extractable soil phosphorus were 2.47 in the old-growth stand, 1.60 in the mixed stand and 1.53 in the pine stand. Table 2 gives within-stand P main effects of P &lt; 0.001, P &lt; 0.01 and P &lt; 0.01, respectively. Figure 1b separates phosphate and control within all three stands by Tukey’s b groups. The authors report 1.76 mg P kg⁻¹ in the old-growth control. Each forest type was represented by one stand. The plot replicates support within-stand treatment contrasts. Microbial biomass carbon is a pool-size estimate at the sampling date. No measurement apportioned the soil phosphorus changes to microbial mineralization, soil sorption, plant inputs or leaching. |
| E4 | 20261217T131234Z-gigante-mineral-soil-corrected-carbon-figure; Corrected Gigante carbon measurements in a separate field study. | supports | The earlier French Guiana study measured substrate-induced respiration. The corrected Gigante Peninsula graph measured mineral soil carbon and respiration after a litter manipulation in Panama. This study measured a separate 2007–2009 field nutrient factorial in China. An earlier N-only chamber study at Dinghushan used different plots, treatment years and endpoints. |

## Limits And Additional Notes

- Each forest type was represented by one stand. The plot replicates support within-stand treatment contrasts. Microbial biomass carbon is a pool-size estimate at the sampling date. No measurement apportioned the soil phosphorus changes to microbial mineralization, soil sorption, plant inputs or leaching.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T175427Z-dinghushan-tropical-mineral-soil-phosphate
kind: record
repository: CultureBotAI/HabitatMech
title: Review field phosphate addition to tropical forest mineral soil at Dinghushan
started_at: '2026-12-17T17:48:08.037378Z'
finished_at: '2026-12-17T17:54:27.689060Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the field allocation and mineral-soil sampling methods,
    checked the basis of the biomass carbon estimate, and compared the original tables
    and figure with an independent reading. The uncertainty and hypothesis tests are
    attached to their own comparisons.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Phosphate addition increased microbial biomass carbon in the old-growth stand
  and extractable phosphorus in all three stands. The younger stands had no significant
  microbial biomass response.
source:
  git_revision: c0a8e5b25527a51e60adaa3cfa31291e50417b3f
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mineral_soil.yaml
    sha256: defaa6411ac496247c8ec2ec8924bc44a0ff2dac43de4e2da9c57ba039186fa4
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
  - path: data/habitats/terrestrial/mineral_soil.yaml
    sha256: ad1ce04d25d8927d7180f7a3a92fd963f566f9dfb273297f6f188dfe9767abd1
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T131234Z-gigante-mineral-soil-corrected-carbon-figure/review.yaml
    sha256: 838d5945a6e49078beade9a59a793841833b3fa0b838bbf15a250f685578f4cf
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.6b897bb191
  label: tropical forest mineral soil
  path: data/habitats/terrestrial/mineral_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
scope:
  description: Assess directly measured mineral-soil microbial biomass and available
    phosphorus after factorial fertilization.
  selection: Zhu and colleagues sampled the upper 0–10 cm of mineral soil in an old-growth
    broadleaf forest, a younger mixed pine–broadleaf forest and a younger pine forest
    in the Dinghushan Biosphere Reserve in Guangdong, China. Three randomly placed
    cores contributed to each plot composite.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6b897bb191
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.6b897bb191
  locator: Native definition, frozen source and existing mineral-soil studies.
  summary: Zhu and colleagues sampled the upper 0–10 cm of mineral soil in an old-growth
    broadleaf forest, a younger mixed pine–broadleaf forest and a younger pine forest
    in the Dinghushan Biosphere Reserve in Guangdong, China. Three randomly placed
    cores contributed to each plot composite.
  snapshot_sha256: ad1ce04d25d8927d7180f7a3a92fd963f566f9dfb273297f6f188dfe9767abd1
  accessed_at: '2026-12-17T17:54:27.689060Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1038/srep07923
  locator: Methods, field nutrient treatments and 0–10 cm mineral soil sampling.
  summary: Starting in February 2007, the investigators randomly allocated 5 × 5 m
    plots within each forest to water only, nitrogen, phosphate or both additions.
    Each arm had five plots per forest. The P treatments supplied 150 kg P ha⁻¹ yr⁻¹.
    Mineral soil was collected once after 2.5 years in August 2009.
  snapshot_sha256: 89c97282d86bff497ef8ecf2dbbed52e10fa152ed747d4748bd8ba270f7b7dee
  accessed_at: '2026-12-17T17:54:27.689060Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1038/srep07923
  locator: Figs. 1b and 3a, Table 2 and associated Results.
  summary: In the old-growth stand, phosphate alone raised microbial biomass carbon
    by 33.1% over the water control. Mean concentrations in Fig. 3a are approximately
    730 and 970 mg C kg⁻¹ soil, control and phosphate respectively (bars show +1 SE,
    five plots per arm). Lowercase Tukey’s b groups b and a differ at P < 0.05. The
    full factorial test in Table 2 detected a P main effect in this stand (P < 0.05).
    In the younger mixed and pine stands, phosphate-only/control ratios of microbial
    biomass carbon were 1.32 and 0.93, respectively. Neither stand had a significant
    P effect on microbial biomass carbon. The study estimated biomass by fumigation
    extraction in a composite from each plot. Phosphate-only/control ratios of extractable
    soil phosphorus were 2.47 in the old-growth stand, 1.60 in the mixed stand and
    1.53 in the pine stand. Table 2 gives within-stand P main effects of P < 0.001,
    P < 0.01 and P < 0.01, respectively. Figure 1b separates phosphate and control
    within all three stands by Tukey’s b groups. The authors report 1.76 mg P kg⁻¹
    in the old-growth control. Each forest type was represented by one stand. The
    plot replicates support within-stand treatment contrasts. Microbial biomass carbon
    is a pool-size estimate at the sampling date. No measurement apportioned the soil
    phosphorus changes to microbial mineralization, soil sorption, plant inputs or
    leaching.
  snapshot_sha256: 9923c7db256a08632e161e83df711f76f58c512d8ab01c2dfcea2b35a0c3e2bb
  accessed_at: '2026-12-17T17:54:27.689060Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261217T131234Z-gigante-mineral-soil-corrected-carbon-figure
  locator: Corrected Gigante carbon measurements in a separate field study.
  summary: The earlier French Guiana study measured substrate-induced respiration.
    The corrected Gigante Peninsula graph measured mineral soil carbon and respiration
    after a litter manipulation in Panama. This study measured a separate 2007–2009
    field nutrient factorial in China. An earlier N-only chamber study at Dinghushan
    used different plots, treatment years and endpoints.
  snapshot_sha256: 838d5945a6e49078beade9a59a793841833b3fa0b838bbf15a250f685578f4cf
  accessed_at: '2026-12-17T17:54:27.689060Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dinghushan-tropical-mineral-soil-phosphate/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dinghushan-tropical-mineral-soil-phosphate/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dinghushan-tropical-mineral-soil-phosphate/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Dinghushan mineral soil microbial biomass and extractable phosphorus after
    field fertilization
  outcome: supported
  summary: Zhu and colleagues sampled the upper 0–10 cm of mineral soil in an old-growth
    broadleaf forest, a younger mixed pine–broadleaf forest and a younger pine forest
    in the Dinghushan Biosphere Reserve in Guangdong, China. Three randomly placed
    cores contributed to each plot composite. Starting in February 2007, the investigators
    randomly allocated 5 × 5 m plots within each forest to water only, nitrogen, phosphate
    or both additions. Each arm had five plots per forest. The P treatments supplied
    150 kg P ha⁻¹ yr⁻¹. Mineral soil was collected once after 2.5 years in August
    2009. In the old-growth stand, phosphate alone raised microbial biomass carbon
    by 33.1% over the water control. Mean concentrations in Fig. 3a are approximately
    730 and 970 mg C kg⁻¹ soil, control and phosphate respectively (bars show +1 SE,
    five plots per arm). Lowercase Tukey’s b groups b and a differ at P < 0.05. The
    full factorial test in Table 2 detected a P main effect in this stand (P < 0.05).
    In the younger mixed and pine stands, phosphate-only/control ratios of microbial
    biomass carbon were 1.32 and 0.93, respectively. Neither stand had a significant
    P effect on microbial biomass carbon. The study estimated biomass by fumigation
    extraction in a composite from each plot. Phosphate-only/control ratios of extractable
    soil phosphorus were 2.47 in the old-growth stand, 1.60 in the mixed stand and
    1.53 in the pine stand. Table 2 gives within-stand P main effects of P < 0.001,
    P < 0.01 and P < 0.01, respectively. Figure 1b separates phosphate and control
    within all three stands by Tukey’s b groups. The authors report 1.76 mg P kg⁻¹
    in the old-growth control. Each forest type was represented by one stand. The
    plot replicates support within-stand treatment contrasts. Microbial biomass carbon
    is a pool-size estimate at the sampling date. No measurement apportioned the soil
    phosphorus changes to microbial mineralization, soil sorption, plant inputs or
    leaching.
  target_ids:
  - habitatmech:GOLD.6b897bb191
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: dinghushan-tropical-mineral-soil-phosphate
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Dinghushan mineral soil supports a replicated plot-scale comparison of nutrient
    additions
  description: Phosphate addition increased microbial biomass carbon in the old-growth
    stand and extractable phosphorus in all three stands. The younger stands had no
    significant microbial biomass response.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.6b897bb191
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field phosphorus treatment and its measured mineral soil microbial
    biomass and extractable P responses.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the two earlier studies, including the corrected Gigante measurements,
    and preserve the native identity.
  - Retain the one-stand-per-forest-type design and distinguish within-stand effects
    from comparisons among forest types.
  - Retain the younger-stand null biomass findings and the available-P results from
    all three stands.
  target_ids:
  - habitatmech:GOLD.6b897bb191
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
limitations:
- Each forest type was represented by one stand. The plot replicates support within-stand
  treatment contrasts. Microbial biomass carbon is a pool-size estimate at the sampling
  date. No measurement apportioned the soil phosphorus changes to microbial mineralization,
  soil sorption, plant inputs or leaching.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T131234Z-gigante-mineral-soil-corrected-carbon-figure
  relationship: The earlier French Guiana study measured substrate-induced respiration.
    The corrected Gigante Peninsula graph measured mineral soil carbon and respiration
    after a litter manipulation in Panama. This study measured a separate 2007–2009
    field nutrient factorial in China. An earlier N-only chamber study at Dinghushan
    used different plots, treatment years and endpoints.
```
