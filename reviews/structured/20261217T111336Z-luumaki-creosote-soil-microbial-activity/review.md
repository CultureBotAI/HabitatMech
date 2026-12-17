# Soil hydrocarbon concentrations and microbial activity at Luumäki

- Review: 20261217T111336Z-luumaki-creosote-soil-microbial-activity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:11:26.653439Z
- Finished UTC: 2026-12-17T11:13:36.007687Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across a former wood-preservation site, basal soil respiration increased with total PAH concentration. Soil enzyme hydrolysis varied across the same site and had no detected association with total PAHs.

## Scope And Provenance

Field gradient in aged creosote contamination, with laboratory respiration and hydrolysis assays on plot-level soil composites.

Selection: The ENVO record covers soil with elevated creosote concentrations. PREGO reports eight taxon assertions. The sampled sand at this Finnish site was contaminated by historical creosote treatment of railway sleepers.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d21833f960561dd14eb4379de3427bd31761674e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002117 | data/habitats/terrestrial/creosote_contaminated_soil.yaml | generated | creosote contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002117 | The native validation passed. |
| overlay | passed | True | ENVO:00002117 | The native validation passed. |
| strict | passed | True | ENVO:00002117 | The native validation passed. |

## Scientific And Domain Assessments

### Soil community activity along a historical creosote gradient

evidence: supported. Targets: ENVO:00002117.

In September 2011, Mukherjee and colleagues sampled sandy topsoil at a former railway-sleeper treatment site in Luumäki, Finland. After removing the surface organic layer, they combined 0–10 cm samples from five pits per plot. The researchers measured the sum of 16 priority polycyclic aromatic hydrocarbons (PAHs) in field composites. Concentrations varied across the grid and reached 714 mg/kg. Grid spacing was finer in the more heavily contaminated part of the site. Basal respiration of the collected soil ranged from 0.1 to 1.1 µL CO₂ per g soil per hour in laboratory assays. Across sampled plots, its Spearman rank correlation was 0.4991 with total PAH concentration and 0.4441 with total petroleum hydrocarbons (Supplementary Table S3). Hydrolysis released 19.6–140.5 µg fluorescein per g soil in three hours. Supplementary Table S3 reports no significant association with total PAHs or total petroleum hydrocarbons, although five individual PAHs had positive associations. The two activity assays correlated across plots (r = 0.75, P &lt; 0.0001).

## Findings

### F1: Basal respiration and enzyme hydrolysis showed distinct associations with total PAHs in Luumäki soil

minor / open / confirmed; issue key: luumaki-creosote-soil-microbial-activity.

In September 2011, Mukherjee and colleagues sampled sandy topsoil at a former railway-sleeper treatment site in Luumäki, Finland. After removing the surface organic layer, they combined 0–10 cm samples from five pits per plot. The researchers measured the sum of 16 priority polycyclic aromatic hydrocarbons (PAHs) in field composites. Concentrations varied across the grid and reached 714 mg/kg. Grid spacing was finer in the more heavily contaminated part of the site. Basal respiration of the collected soil ranged from 0.1 to 1.1 µL CO₂ per g soil per hour in laboratory assays. Across sampled plots, its Spearman rank correlation was 0.4991 with total PAH concentration and 0.4441 with total petroleum hydrocarbons (Supplementary Table S3). Hydrolysis released 19.6–140.5 µg fluorescein per g soil in three hours. Supplementary Table S3 reports no significant association with total PAHs or total petroleum hydrocarbons, although five individual PAHs had positive associations. The two activity assays correlated across plots (r = 0.75, P &lt; 0.0001).

## Recommended Actions And Acceptance Checks

### ACT1

Add the spatial comparison of contamination and microbial activity in field-collected sandy topsoil.

- Verify field sampling, pooling of the five pits per plot, laboratory assay ranges, and the original rank correlations.
- Preserve the earlier studies and scope the 2011 assays to one site.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/creosote_contaminated_soil.yaml; Native identity and source attestation | supports | The ENVO record covers soil with elevated creosote concentrations. PREGO reports eight taxon assertions. The sampled sand at this Finnish site was contaminated by historical creosote treatment of railway sleepers. |
| E2 | https://doi.org/10.1038/ismej.2014.151; Study site and sampling, soil chemical analyses and Figure 1 | supports | In September 2011, Mukherjee and colleagues sampled sandy topsoil at a former railway-sleeper treatment site in Luumäki, Finland. After removing the surface organic layer, they combined 0–10 cm samples from five pits per plot. The researchers measured the sum of 16 priority polycyclic aromatic hydrocarbons (PAHs) in field composites. Concentrations varied across the grid and reached 714 mg/kg. Grid spacing was finer in the more heavily contaminated part of the site. |
| E3 | https://doi.org/10.1038/ismej.2014.151; Supplementary Table S3, basal respiration column and total PAH and TPH rows | supports | Basal respiration of the collected soil ranged from 0.1 to 1.1 µL CO₂ per g soil per hour in laboratory assays. Across sampled plots, its Spearman rank correlation was 0.4991 with total PAH concentration and 0.4441 with total petroleum hydrocarbons (Supplementary Table S3). |
| E4 | https://doi.org/10.1038/ismej.2014.151; Supplementary Table S3, hydrolysis column and individual PAH rows | supports | Hydrolysis released 19.6–140.5 µg fluorescein per g soil in three hours. Supplementary Table S3 reports no significant association with total PAHs or total petroleum hydrocarbons, although five individual PAHs had positive associations. The two activity assays correlated across plots (r = 0.75, P &lt; 0.0001). |
| E5 | https://doi.org/10.1038/ismej.2014.151; Microbial activity results and Figure 5 | supports | Basal respiration of the collected soil ranged from 0.1 to 1.1 µL CO₂ per g soil per hour in laboratory assays. Across sampled plots, its Spearman rank correlation was 0.4991 with total PAH concentration and 0.4441 with total petroleum hydrocarbons (Supplementary Table S3). Hydrolysis released 19.6–140.5 µg fluorescein per g soil in three hours. Supplementary Table S3 reports no significant association with total PAHs or total petroleum hydrocarbons, although five individual PAHs had positive associations. The two activity assays correlated across plots (r = 0.75, P &lt; 0.0001). |

## Limits And Additional Notes

- A single spatial survey supplied the exposure gradient. Organic carbon, nitrogen and lead also covaried with both assays. The carbon source of the respired gas and contributors to hydrolysis remained unresolved.
- The authors ran respiration assays in triplicate on soil from each plot. Table S3 gives no plot count for its activity correlations. The 55 pollutant samples in Table S1 and 28 sequenced samples concern different analyses. Figure 5 interpolates the plot measurements.
- The earlier Somerharju graph compares hydrocarbon concentrations in 2011 and 2017 at this same former facility. The 2011 activity assays add a separate endpoint. The survey supplies no independent site replicate or planting effect.
- Table S3 reports copper associated with respiration and nonsignificant for hydrolysis. Its significance symbols for the Shannon index do not consistently match the P value in the main Results.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T111336Z-luumaki-creosote-soil-microbial-activity
kind: record
repository: CultureBotAI/HabitatMech
title: Soil hydrocarbon concentrations and microbial activity at Luumäki
started_at: '2026-12-17T11:11:26.653439Z'
finished_at: '2026-12-17T11:13:36.007687Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked field sampling, assay measurements and the
    published correlation table. They distinguished laboratory rates from interpolated
    map values and verified the total-PAH null for hydrolysis.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across a former wood-preservation site, basal soil respiration increased
  with total PAH concentration. Soil enzyme hydrolysis varied across the same site
  and had no detected association with total PAHs.
source:
  git_revision: d21833f960561dd14eb4379de3427bd31761674e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/creosote_contaminated_soil.yaml
    sha256: d50e00bdcc04a22e7113d11aff9c588594159fe470126fbd370539c3e824548a
    role: target
  - path: reviews/structured/20261216T130659Z-creosote-soil-field-remediation/review.yaml
    sha256: 1b9ecd7497b8182c621026a5fcfb95cb4f2c18b936643d04b31af308e76a313f
    role: context
targets:
- target_id: ENVO:00002117
  label: creosote contaminated soil
  path: data/habitats/terrestrial/creosote_contaminated_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
scope:
  description: Field gradient in aged creosote contamination, with laboratory respiration
    and hydrolysis assays on plot-level soil composites.
  selection: The ENVO record covers soil with elevated creosote concentrations. PREGO
    reports eight taxon assertions. The sampled sand at this Finnish site was contaminated
    by historical creosote treatment of railway sleepers.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002117
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/creosote_contaminated_soil.yaml
  locator: Native identity and source attestation
  summary: The ENVO record covers soil with elevated creosote concentrations. PREGO
    reports eight taxon assertions. The sampled sand at this Finnish site was contaminated
    by historical creosote treatment of railway sleepers.
  snapshot_sha256: d50e00bdcc04a22e7113d11aff9c588594159fe470126fbd370539c3e824548a
  accessed_at: '2026-12-17T11:13:36.007687Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2014.151
  locator: Study site and sampling, soil chemical analyses and Figure 1
  summary: In September 2011, Mukherjee and colleagues sampled sandy topsoil at a
    former railway-sleeper treatment site in Luumäki, Finland. After removing the
    surface organic layer, they combined 0–10 cm samples from five pits per plot.
    The researchers measured the sum of 16 priority polycyclic aromatic hydrocarbons
    (PAHs) in field composites. Concentrations varied across the grid and reached
    714 mg/kg. Grid spacing was finer in the more heavily contaminated part of the
    site.
  snapshot_sha256: 9b39bbfe748484bc4de9b384bab82e443b3ce1bb9e31f30eff32eb9d90cd1008
  accessed_at: '2026-12-17T11:13:36.007687Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2014.151
  locator: Supplementary Table S3, basal respiration column and total PAH and TPH
    rows
  summary: Basal respiration of the collected soil ranged from 0.1 to 1.1 µL CO₂ per
    g soil per hour in laboratory assays. Across sampled plots, its Spearman rank
    correlation was 0.4991 with total PAH concentration and 0.4441 with total petroleum
    hydrocarbons (Supplementary Table S3).
  snapshot_sha256: 453b321158bdbbb030ec8dd8f6d665b3feddc6330de7d1369c3045a6c9c6e732
  accessed_at: '2026-12-17T11:13:36.007687Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2014.151
  locator: Supplementary Table S3, hydrolysis column and individual PAH rows
  summary: Hydrolysis released 19.6–140.5 µg fluorescein per g soil in three hours.
    Supplementary Table S3 reports no significant association with total PAHs or total
    petroleum hydrocarbons, although five individual PAHs had positive associations.
    The two activity assays correlated across plots (r = 0.75, P < 0.0001).
  snapshot_sha256: 453b321158bdbbb030ec8dd8f6d665b3feddc6330de7d1369c3045a6c9c6e732
  accessed_at: '2026-12-17T11:13:36.007687Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2014.151
  locator: Microbial activity results and Figure 5
  summary: Basal respiration of the collected soil ranged from 0.1 to 1.1 µL CO₂ per
    g soil per hour in laboratory assays. Across sampled plots, its Spearman rank
    correlation was 0.4991 with total PAH concentration and 0.4441 with total petroleum
    hydrocarbons (Supplementary Table S3). Hydrolysis released 19.6–140.5 µg fluorescein
    per g soil in three hours. Supplementary Table S3 reports no significant association
    with total PAHs or total petroleum hydrocarbons, although five individual PAHs
    had positive associations. The two activity assays correlated across plots (r
    = 0.75, P < 0.0001).
  snapshot_sha256: 9b39bbfe748484bc4de9b384bab82e443b3ce1bb9e31f30eff32eb9d90cd1008
  accessed_at: '2026-12-17T11:13:36.007687Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/creosote_contaminated_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/luumaki-creosote-soil-microbial-activity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/luumaki-creosote-soil-microbial-activity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/luumaki-creosote-soil-microbial-activity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil community activity along a historical creosote gradient
  outcome: supported
  summary: In September 2011, Mukherjee and colleagues sampled sandy topsoil at a
    former railway-sleeper treatment site in Luumäki, Finland. After removing the
    surface organic layer, they combined 0–10 cm samples from five pits per plot.
    The researchers measured the sum of 16 priority polycyclic aromatic hydrocarbons
    (PAHs) in field composites. Concentrations varied across the grid and reached
    714 mg/kg. Grid spacing was finer in the more heavily contaminated part of the
    site. Basal respiration of the collected soil ranged from 0.1 to 1.1 µL CO₂ per
    g soil per hour in laboratory assays. Across sampled plots, its Spearman rank
    correlation was 0.4991 with total PAH concentration and 0.4441 with total petroleum
    hydrocarbons (Supplementary Table S3). Hydrolysis released 19.6–140.5 µg fluorescein
    per g soil in three hours. Supplementary Table S3 reports no significant association
    with total PAHs or total petroleum hydrocarbons, although five individual PAHs
    had positive associations. The two activity assays correlated across plots (r
    = 0.75, P < 0.0001).
  target_ids:
  - ENVO:00002117
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: luumaki-creosote-soil-microbial-activity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Basal respiration and enzyme hydrolysis showed distinct associations with
    total PAHs in Luumäki soil
  description: In September 2011, Mukherjee and colleagues sampled sandy topsoil at
    a former railway-sleeper treatment site in Luumäki, Finland. After removing the
    surface organic layer, they combined 0–10 cm samples from five pits per plot.
    The researchers measured the sum of 16 priority polycyclic aromatic hydrocarbons
    (PAHs) in field composites. Concentrations varied across the grid and reached
    714 mg/kg. Grid spacing was finer in the more heavily contaminated part of the
    site. Basal respiration of the collected soil ranged from 0.1 to 1.1 µL CO₂ per
    g soil per hour in laboratory assays. Across sampled plots, its Spearman rank
    correlation was 0.4991 with total PAH concentration and 0.4441 with total petroleum
    hydrocarbons (Supplementary Table S3). Hydrolysis released 19.6–140.5 µg fluorescein
    per g soil in three hours. Supplementary Table S3 reports no significant association
    with total PAHs or total petroleum hydrocarbons, although five individual PAHs
    had positive associations. The two activity assays correlated across plots (r
    = 0.75, P < 0.0001).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00002117
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the spatial comparison of contamination and microbial activity
    in field-collected sandy topsoil.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify field sampling, pooling of the five pits per plot, laboratory assay ranges,
    and the original rank correlations.
  - Preserve the earlier studies and scope the 2011 assays to one site.
  target_ids:
  - ENVO:00002117
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- A single spatial survey supplied the exposure gradient. Organic carbon, nitrogen
  and lead also covaried with both assays. The carbon source of the respired gas and
  contributors to hydrolysis remained unresolved.
- The authors ran respiration assays in triplicate on soil from each plot. Table S3
  gives no plot count for its activity correlations. The 55 pollutant samples in Table
  S1 and 28 sequenced samples concern different analyses. Figure 5 interpolates the
  plot measurements.
- The earlier Somerharju graph compares hydrocarbon concentrations in 2011 and 2017
  at this same former facility. The 2011 activity assays add a separate endpoint.
  The survey supplies no independent site replicate or planting effect.
- Table S3 reports copper associated with respiration and nonsignificant for hydrolysis.
  Its significance symbols for the Shannon index do not consistently match the P value
  in the main Results.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T130659Z-creosote-soil-field-remediation
  relationship: follows_up
```
