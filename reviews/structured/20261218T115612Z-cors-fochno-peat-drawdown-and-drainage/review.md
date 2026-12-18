# Water-table drawdown lowered the surface of intact Cors Fochno peat cores

- Review: 20261218T115612Z-cors-fochno-peat-drawdown-and-drainage
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T11:54:22.517595Z
- Finished UTC: 2026-12-18T11:56:12.214843Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In eight intact cores from one Welsh raised bog, lowering the water table lowered the peat surface and drained water from above the new water level. Drainage per unit water-table fall varied with peat type and depth. The two prior wetting intensities had no detectable effect on that ratio.

## Scope And Provenance

Baird and colleagues collected eight intact peat cores in an uncut 100 × 100 m area of the Cors Fochno raised bog in west Wales. Four cores came from each of two moss-dominated peat types. The upper 20 cm contained plant remains resembling the surface vegetation and spanned von Post humification classes H1–H4. The authors assigned one type to Sphagnum medium using subsequent surveys at the site. The original specimens were unavailable for taxonomic re-examination.

Selection: The native peat soil record includes GOLD peat, MADIN and PREGO taxon-based attestations, and an environments-table parameter band. The gaseous-substrate peat experiments and the Riau plantation subsidence study describe different soils and time scales. The Welsh cores independently represent sampled peat soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c9f8827a6896a8a17b9ba8b638533dc01cd98884.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005774 | data/habitats/terrestrial/peat_soil.yaml | generated | peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005774 | The native validation passed. |
| overlay | passed | True | ENVO:00005774 | The native validation passed. |
| strict | passed | True | ENVO:00005774 | The native validation passed. |

## Scientific And Domain Assessments

### Controlled drawdown and physical responses in intact peat soil

evidence: supported. Targets: ENVO:00005774.

Each of the eight field cores underwent four laboratory runs. After rewetting, the water table was lowered through five intervals, from about 0.7 to 19.5 cm below the top of the core holder. Discharged water was weighed at each step. The interval between settings was 12 hours for S. medium peat and 24 hours for S. pulchrum peat. The resulting 160 measurements repeat the same eight cores. As the water table fell, all eight cores showed vertical shrinkage in every run. In Table 2 the difference between the highest and lowest mean surface elevations within a run was 0.1–0.4 cm in S. medium peat and 0.3–0.7 cm in S. pulchrum peat. Each elevation averaged seven rod positions measured relative to the cylinder base. In the first run, the P1 core surface ended 0.6 cm lower than it began (Figure 8). In S. pulchrum core P4, lowering the water table from about 8 to 12 cm reduced near-surface volumetric water content by 0.21, 0.27, 0.25 and 0.31 m³/m³ in four successive runs (Figure 6). The moisture probe extended about 5.5 cm below the peat surface, above the lowered water table. The water contents were estimated from the probe’s dielectric readings. For each lowering step, specific yield was calculated as water volume released divided by core cross-sectional area times the fall in water-table level. It ranged from 0.16 to 0.62 across the 160 determinations. In core P4, the four yields at the approximately 8-to-12 cm step were 0.32, 0.36, 0.38 and 0.34. Peat type and water-table depth interacted in the reported model (F = 73.0, P ≈ 10⁻¹⁴). The depth response differed between the two field-collected peat types. Each core was first wetted to its surface at a nominal 0.8 or 4 cm/h. The four runs followed high–low–high–low intensity in S. medium peat and high–high–low–low in S. pulchrum peat. Table 1 found no detectable difference in subsequent specific yield between the two prior intensities (low minus high estimate −0.00665, SE 0.0112, F = 0.355, P = 0.552). The published linear model used 160 repeated determinations and specified peat type, depth, their interaction and prior wetting intensity as predictors.

## Findings

### F1: The peat soil record lacks a direct water-table lowering experiment on peat shrinkage and drainage

minor / open / confirmed; issue key: cors-fochno-peat-drawdown-and-drainage.

In eight intact cores from one Welsh raised bog, lowering the water table lowered the peat surface and drained water from above the new water level. Drainage per unit water-table fall varied with peat type and depth. The two prior wetting intensities had no detectable effect on that ratio.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured peat surface and water responses and the scoped wetting-intensity comparison.

- Identify the eight field cores and preserve the four historical source attestations.
- Check surface elevation, the specific-yield denominator, the repeated P4 measurements and the wetting comparison against the original.
- Reproduce the target record from its overlay and verify the three preceding graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/peat_soil.yaml; Native peat-soil identity and previous studies | supports | The native peat soil record includes GOLD peat, MADIN and PREGO taxon-based attestations, and an environments-table parameter band. The gaseous-substrate peat experiments and the Riau plantation subsidence study describe different soils and time scales. The Welsh cores independently represent sampled peat soil. |
| E2 | DOI:10.1002/hyp.15226; Methods §§2.2–2.5 and Results §3.1 | supports | Baird and colleagues collected eight intact peat cores in an uncut 100 × 100 m area of the Cors Fochno raised bog in west Wales. Four cores came from each of two moss-dominated peat types. The upper 20 cm contained plant remains resembling the surface vegetation and spanned von Post humification classes H1–H4. The authors assigned one type to Sphagnum medium using subsequent surveys at the site. The original specimens were unavailable for taxonomic re-examination. Each of the eight field cores underwent four laboratory runs. After rewetting, the water table was lowered through five intervals, from about 0.7 to 19.5 cm below the top of the core holder. Discharged water was weighed at each step. The interval between settings was 12 hours for S. medium peat and 24 hours for S. pulchrum peat. The resulting 160 measurements repeat the same eight cores. |
| E3 | DOI:10.1002/hyp.15226; Results §3.3, Table 2, Figure 8 | supports | As the water table fell, all eight cores showed vertical shrinkage in every run. In Table 2 the difference between the highest and lowest mean surface elevations within a run was 0.1–0.4 cm in S. medium peat and 0.3–0.7 cm in S. pulchrum peat. Each elevation averaged seven rod positions measured relative to the cylinder base. In the first run, the P1 core surface ended 0.6 cm lower than it began (Figure 8). |
| E4 | DOI:10.1002/hyp.15226; Results §§3.1–3.2; Figures 5 and 6; Table 1 | supports | In S. pulchrum core P4, lowering the water table from about 8 to 12 cm reduced near-surface volumetric water content by 0.21, 0.27, 0.25 and 0.31 m³/m³ in four successive runs (Figure 6). The moisture probe extended about 5.5 cm below the peat surface, above the lowered water table. The water contents were estimated from the probe’s dielectric readings. For each lowering step, specific yield was calculated as water volume released divided by core cross-sectional area times the fall in water-table level. It ranged from 0.16 to 0.62 across the 160 determinations. In core P4, the four yields at the approximately 8-to-12 cm step were 0.32, 0.36, 0.38 and 0.34. Peat type and water-table depth interacted in the reported model (F = 73.0, P ≈ 10⁻¹⁴). The depth response differed between the two field-collected peat types. Each core was first wetted to its surface at a nominal 0.8 or 4 cm/h. The four runs followed high–low–high–low intensity in S. medium peat and high–high–low–low in S. pulchrum peat. Table 1 found no detectable difference in subsequent specific yield between the two prior intensities (low minus high estimate −0.00665, SE 0.0112, F = 0.355, P = 0.552). The published linear model used 160 repeated determinations and specified peat type, depth, their interaction and prior wetting intensity as predictors. |
| E5 | reviews/structured/20261215T153602Z-riau-peat-soil-water-table-and-subsidence/review.yaml; Riau peat surface subsidence and water table | supports | The native peat soil record includes GOLD peat, MADIN and PREGO taxon-based attestations, and an environments-table parameter band. The gaseous-substrate peat experiments and the Riau plantation subsidence study describe different soils and time scales. The Welsh cores independently represent sampled peat soil. |

## Limits And Additional Notes

- The imposed water table, surface elevation and drainage measurements belong to the laboratory cores. The experiment did not estimate a long-term field subsidence rate or a mass of peat carbon lost. Botanical composition was sampled and compared. Wetting order was fixed within peat type.
- The linear model did not include a term for core identity. The 160 determinations do not represent 160 field replicates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T115612Z-cors-fochno-peat-drawdown-and-drainage
kind: record
repository: CultureBotAI/HabitatMech
title: Water-table drawdown lowered the surface of intact Cors Fochno peat cores
started_at: '2026-12-18T11:54:22.517595Z'
finished_at: '2026-12-18T11:56:12.214843Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original published Methods, Tables 1–2 and Figures
    5, 6 and 8, and independently checked the sampling units, numerical results and
    drying-versus-wetting distinctions.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In eight intact cores from one Welsh raised bog, lowering the water table
  lowered the peat surface and drained water from above the new water level. Drainage
  per unit water-table fall varied with peat type and depth. The two prior wetting
  intensities had no detectable effect on that ratio.
source:
  git_revision: c9f8827a6896a8a17b9ba8b638533dc01cd98884
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/peat_soil.yaml
    sha256: 48c113890dd69e65c36a1f60629ebf70626299310f563a34c1ecf1d141644a43
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261215T153602Z-riau-peat-soil-water-table-and-subsidence/review.yaml
    sha256: 8028cc4c9d66868651df1e2ace7dd388e329c6b2ff7fb1d575b3f314022cd94f
    role: context
targets:
- target_id: ENVO:00005774
  label: peat soil
  path: data/habitats/terrestrial/peat_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_soil.yaml
    role: Authoritative study graph
scope:
  description: Baird and colleagues collected eight intact peat cores in an uncut
    100 × 100 m area of the Cors Fochno raised bog in west Wales. Four cores came
    from each of two moss-dominated peat types. The upper 20 cm contained plant remains
    resembling the surface vegetation and spanned von Post humification classes H1–H4.
    The authors assigned one type to Sphagnum medium using subsequent surveys at the
    site. The original specimens were unavailable for taxonomic re-examination.
  selection: The native peat soil record includes GOLD peat, MADIN and PREGO taxon-based
    attestations, and an environments-table parameter band. The gaseous-substrate
    peat experiments and the Riau plantation subsidence study describe different soils
    and time scales. The Welsh cores independently represent sampled peat soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005774
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/peat_soil.yaml
  locator: Native peat-soil identity and previous studies
  summary: The native peat soil record includes GOLD peat, MADIN and PREGO taxon-based
    attestations, and an environments-table parameter band. The gaseous-substrate
    peat experiments and the Riau plantation subsidence study describe different soils
    and time scales. The Welsh cores independently represent sampled peat soil.
  snapshot_sha256: 48c113890dd69e65c36a1f60629ebf70626299310f563a34c1ecf1d141644a43
  accessed_at: '2026-12-18T11:56:12.214843Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1002/hyp.15226
  locator: Methods §§2.2–2.5 and Results §3.1
  summary: Baird and colleagues collected eight intact peat cores in an uncut 100
    × 100 m area of the Cors Fochno raised bog in west Wales. Four cores came from
    each of two moss-dominated peat types. The upper 20 cm contained plant remains
    resembling the surface vegetation and spanned von Post humification classes H1–H4.
    The authors assigned one type to Sphagnum medium using subsequent surveys at the
    site. The original specimens were unavailable for taxonomic re-examination. Each
    of the eight field cores underwent four laboratory runs. After rewetting, the
    water table was lowered through five intervals, from about 0.7 to 19.5 cm below
    the top of the core holder. Discharged water was weighed at each step. The interval
    between settings was 12 hours for S. medium peat and 24 hours for S. pulchrum
    peat. The resulting 160 measurements repeat the same eight cores.
  snapshot_sha256: 2e4bd29d02e89639211d38032bbc7a7c6b1c96d91ec570ca8625b64ff5bd8794
  accessed_at: '2026-12-18T11:56:12.214843Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1002/hyp.15226
  locator: Results §3.3, Table 2, Figure 8
  summary: As the water table fell, all eight cores showed vertical shrinkage in every
    run. In Table 2 the difference between the highest and lowest mean surface elevations
    within a run was 0.1–0.4 cm in S. medium peat and 0.3–0.7 cm in S. pulchrum peat.
    Each elevation averaged seven rod positions measured relative to the cylinder
    base. In the first run, the P1 core surface ended 0.6 cm lower than it began (Figure
    8).
  snapshot_sha256: 2e4bd29d02e89639211d38032bbc7a7c6b1c96d91ec570ca8625b64ff5bd8794
  accessed_at: '2026-12-18T11:56:12.214843Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1002/hyp.15226
  locator: Results §§3.1–3.2; Figures 5 and 6; Table 1
  summary: In S. pulchrum core P4, lowering the water table from about 8 to 12 cm
    reduced near-surface volumetric water content by 0.21, 0.27, 0.25 and 0.31 m³/m³
    in four successive runs (Figure 6). The moisture probe extended about 5.5 cm below
    the peat surface, above the lowered water table. The water contents were estimated
    from the probe’s dielectric readings. For each lowering step, specific yield was
    calculated as water volume released divided by core cross-sectional area times
    the fall in water-table level. It ranged from 0.16 to 0.62 across the 160 determinations.
    In core P4, the four yields at the approximately 8-to-12 cm step were 0.32, 0.36,
    0.38 and 0.34. Peat type and water-table depth interacted in the reported model
    (F = 73.0, P ≈ 10⁻¹⁴). The depth response differed between the two field-collected
    peat types. Each core was first wetted to its surface at a nominal 0.8 or 4 cm/h.
    The four runs followed high–low–high–low intensity in S. medium peat and high–high–low–low
    in S. pulchrum peat. Table 1 found no detectable difference in subsequent specific
    yield between the two prior intensities (low minus high estimate −0.00665, SE
    0.0112, F = 0.355, P = 0.552). The published linear model used 160 repeated determinations
    and specified peat type, depth, their interaction and prior wetting intensity
    as predictors.
  snapshot_sha256: 2e4bd29d02e89639211d38032bbc7a7c6b1c96d91ec570ca8625b64ff5bd8794
  accessed_at: '2026-12-18T11:56:12.214843Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261215T153602Z-riau-peat-soil-water-table-and-subsidence/review.yaml
  locator: Riau peat surface subsidence and water table
  summary: The native peat soil record includes GOLD peat, MADIN and PREGO taxon-based
    attestations, and an environments-table parameter band. The gaseous-substrate
    peat experiments and the Riau plantation subsidence study describe different soils
    and time scales. The Welsh cores independently represent sampled peat soil.
  snapshot_sha256: 8028cc4c9d66868651df1e2ace7dd388e329c6b2ff7fb1d575b3f314022cd94f
  accessed_at: '2026-12-18T11:56:12.214843Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/peat_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005774
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cors-fochno-peat-drawdown-and-drainage/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005774
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cors-fochno-peat-drawdown-and-drainage/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cors-fochno-peat-drawdown-and-drainage/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005774
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Controlled drawdown and physical responses in intact peat soil
  outcome: supported
  summary: Each of the eight field cores underwent four laboratory runs. After rewetting,
    the water table was lowered through five intervals, from about 0.7 to 19.5 cm
    below the top of the core holder. Discharged water was weighed at each step. The
    interval between settings was 12 hours for S. medium peat and 24 hours for S.
    pulchrum peat. The resulting 160 measurements repeat the same eight cores. As
    the water table fell, all eight cores showed vertical shrinkage in every run.
    In Table 2 the difference between the highest and lowest mean surface elevations
    within a run was 0.1–0.4 cm in S. medium peat and 0.3–0.7 cm in S. pulchrum peat.
    Each elevation averaged seven rod positions measured relative to the cylinder
    base. In the first run, the P1 core surface ended 0.6 cm lower than it began (Figure
    8). In S. pulchrum core P4, lowering the water table from about 8 to 12 cm reduced
    near-surface volumetric water content by 0.21, 0.27, 0.25 and 0.31 m³/m³ in four
    successive runs (Figure 6). The moisture probe extended about 5.5 cm below the
    peat surface, above the lowered water table. The water contents were estimated
    from the probe’s dielectric readings. For each lowering step, specific yield was
    calculated as water volume released divided by core cross-sectional area times
    the fall in water-table level. It ranged from 0.16 to 0.62 across the 160 determinations.
    In core P4, the four yields at the approximately 8-to-12 cm step were 0.32, 0.36,
    0.38 and 0.34. Peat type and water-table depth interacted in the reported model
    (F = 73.0, P ≈ 10⁻¹⁴). The depth response differed between the two field-collected
    peat types. Each core was first wetted to its surface at a nominal 0.8 or 4 cm/h.
    The four runs followed high–low–high–low intensity in S. medium peat and high–high–low–low
    in S. pulchrum peat. Table 1 found no detectable difference in subsequent specific
    yield between the two prior intensities (low minus high estimate −0.00665, SE
    0.0112, F = 0.355, P = 0.552). The published linear model used 160 repeated determinations
    and specified peat type, depth, their interaction and prior wetting intensity
    as predictors.
  target_ids:
  - ENVO:00005774
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: cors-fochno-peat-drawdown-and-drainage
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The peat soil record lacks a direct water-table lowering experiment on peat
    shrinkage and drainage
  description: In eight intact cores from one Welsh raised bog, lowering the water
    table lowered the peat surface and drained water from above the new water level.
    Drainage per unit water-table fall varied with peat type and depth. The two prior
    wetting intensities had no detectable effect on that ratio.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005774
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured peat surface and water responses and the scoped wetting-intensity
    comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the eight field cores and preserve the four historical source attestations.
  - Check surface elevation, the specific-yield denominator, the repeated P4 measurements
    and the wetting comparison against the original.
  - Reproduce the target record from its overlay and verify the three preceding graphs.
  target_ids:
  - ENVO:00005774
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_soil.yaml
    role: Authoritative study graph
limitations:
- The imposed water table, surface elevation and drainage measurements belong to the
  laboratory cores. The experiment did not estimate a long-term field subsidence rate
  or a mass of peat carbon lost. Botanical composition was sampled and compared. Wetting
  order was fixed within peat type.
- The linear model did not include a term for core identity. The 160 determinations
  do not represent 160 field replicates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T153602Z-riau-peat-soil-water-table-and-subsidence
  relationship: The existing Riau plantation study relates water table to field subsidence.
    The Welsh study imposed water-level changes on peat cores and followed drainage
    directly.
```
