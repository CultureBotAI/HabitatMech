# Soil water and living roots after seven growing seasons of tidal nutrient enrichment at Plum Island

- Review: 20261217T003111Z-plum-island-low-marsh-soil-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:29:32.931571Z
- Finished UTC: 2026-12-17T00:31:11.226375Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil water content averaged 56.2 ± 0.4% in reference creeks and 58.5 ± 0.1% in nutrient-enriched creeks, a difference of 2.3 percentage points. Table 1 gives means ± SEM across two creeks per treatment. The one-tailed test of transformed water percentages gave P = 0.02. Live root and rhizome biomass averaged 579 ± 60 g/m² in reference creeks and 387 ± 64 g/m² in enriched creeks (mean ± SEM). The one-tailed test gave P = 0.08, which met the authors’ stated α = 0.10.

## Scope And Provenance

Deegan and colleagues measured soil water content and live root and rhizome biomass in the low-marsh banks of tidal creeks at Plum Island Estuary, Massachusetts.

Selection: The GOLD leaf Environmental &gt; Terrestrial &gt; Soil &gt; Intertidal zone &gt; Salt marsh denotes intertidal salt marsh soil. The study sampled rooted bank deposits within the tidal range at Plum Island, Massachusetts. The 34 GOLD organism assignments describe the category without establishing membership of these study samples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base adb287f5dda4c1e14638d2f197b7b32a3042acb2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.22385a9b81 | data/habitats/terrestrial/salt_marsh__3c0519d1.yaml | generated | intertidal salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.22385a9b81 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.22385a9b81 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.22385a9b81 | The native validation passed. |

## Scientific And Domain Assessments

### Water and live root stocks in the low-marsh bank

evidence: supported. Targets: habitatmech:GOLD.22385a9b81.

The cores reached about 50 cm in depth. The authors based their statistical comparisons on the upper 20 cm. They measured water from the mass lost on drying subsamples and separated live roots and rhizomes from dead organic material in the remaining core material. Fine dead organic material (1–3 mm) averaged 16.1 ± 1.9% in reference creeks and 26.7 ± 4.5% in enriched creeks. Its one-tailed P = 0.17 exceeded the study threshold. The four creeks were the experimental units. The ten cores per creek provided within-creek samples. Nitrate and phosphate were co-applied. The survey of soil properties in 2010 gives a treatment comparison for that year. The proposed pathway through pore pressure and shear strength remains an interpretation.

## Findings

### F1: The intertidal soil record lacks the year-seven growing-season nutrient enrichment comparison from Plum Island

minor / open / confirmed; issue key: plum-island-low-marsh-soil-water.

Deegan and colleagues measured soil water content and live root and rhizome biomass in the low-marsh banks of tidal creeks at Plum Island Estuary, Massachusetts. The broader Plum Island salt-marsh feature already records the same paper’s high-marsh turf fracture density and exposed mud. The separate creek record uses a later study of respiration and shear strength. The King glucose-tracer and PRISME rainfall-salinity graphs on this soil owner concern other experiments.

## Recommended Actions And Acceptance Checks

### ACT1

Add the 2010 low-marsh soil water and live root biomass contrasts from the whole-creek enrichment experiment, including the uncertain fine-detritus contrast.

- Preserve both earlier soil studies and their source and history bytes.
- Record the upper 20 cm, four experimental creeks and ten subsampled cores per creek.
- Give the one-tailed P values, stated threshold, fine detritus result and measurement units.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; Frozen GOLD salt-marsh soil path 8231 | supports | The GOLD leaf Environmental &gt; Terrestrial &gt; Soil &gt; Intertidal zone &gt; Salt marsh denotes intertidal salt marsh soil. The study sampled rooted bank deposits within the tidal range at Plum Island, Massachusetts. The 34 GOLD organism assignments describe the category without establishing membership of these study samples. |
| E2 | reviews/structured/20261216T032044Z-massachusetts-intertidal-soil-storm-salinity/review.yaml; PRISME storm-salinity review on the intertidal soil record | supports | The broader Plum Island salt-marsh feature already records the same paper’s high-marsh turf fracture density and exposed mud. The separate creek record uses a later study of respiration and shear strength. The King glucose-tracer and PRISME rainfall-salinity graphs on this soil owner concern other experiments. |
| E3 | PMID:23075989; Methods, nutrient-enrichment experiment and below-ground responses | supports | Two creek systems received nitrate and phosphate together on flooding tides during the growing seasons beginning in 2004. Two reference creeks received ambient tidal water. In the seventh treatment year (2010), the authors collected ten cores per creek from the banks vegetated by tall smooth cordgrass (Spartina alterniflora). The cores reached about 50 cm in depth. The authors based their statistical comparisons on the upper 20 cm. They measured water from the mass lost on drying subsamples and separated live roots and rhizomes from dead organic material in the remaining core material. |
| E4 | PMID:23075989; Table 1 and Figure 2b,d, printed page 390 | supports | Soil water content averaged 56.2 ± 0.4% in reference creeks and 58.5 ± 0.1% in nutrient-enriched creeks, a difference of 2.3 percentage points. Table 1 gives means ± SEM across two creeks per treatment. The one-tailed test of transformed water percentages gave P = 0.02. Live root and rhizome biomass averaged 579 ± 60 g/m² in reference creeks and 387 ± 64 g/m² in enriched creeks (mean ± SEM). The one-tailed test gave P = 0.08, which met the authors’ stated α = 0.10. Fine dead organic material (1–3 mm) averaged 16.1 ± 1.9% in reference creeks and 26.7 ± 4.5% in enriched creeks. Its one-tailed P = 0.17 exceeded the study threshold. |
| E5 | PMID:23075989; Methods, statistical summary, geomorphic surveys and microbial process assays | supports | The four creeks were the experimental units. The ten cores per creek provided within-creek samples. Nitrate and phosphate were co-applied. The survey of soil properties in 2010 gives a treatment comparison for that year. The proposed pathway through pore pressure and shear strength remains an interpretation. The potential denitrification assay used recovered sediment slurries from one creek in each treatment in year five. The litter respiration measurements used material retrieved from high-marsh litterbags. Neither provides an in situ microbial rate for the low-marsh soil cores in 2010. |

## Limits And Additional Notes

- The four creeks were the experimental units. The ten cores per creek provided within-creek samples. Nitrate and phosphate were co-applied. The survey of soil properties in 2010 gives a treatment comparison for that year. The proposed pathway through pore pressure and shear strength remains an interpretation.
- The potential denitrification assay used recovered sediment slurries from one creek in each treatment in year five. The litter respiration measurements used material retrieved from high-marsh litterbags. Neither provides an in situ microbial rate for the low-marsh soil cores in 2010.
- The broader Plum Island salt-marsh feature already records the same paper’s high-marsh turf fracture density and exposed mud. The separate creek record uses a later study of respiration and shear strength. The King glucose-tracer and PRISME rainfall-salinity graphs on this soil owner concern other experiments.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T003111Z-plum-island-low-marsh-soil-water
kind: record
repository: CultureBotAI/HabitatMech
title: Soil water and living roots after seven growing seasons of tidal nutrient enrichment
  at Plum Island
started_at: '2026-12-17T00:29:32.931571Z'
finished_at: '2026-12-17T00:31:11.226375Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original Table 1, Figure 2 and Methods. A second
    reader independently corroborated the creek and core counts, treatment year, sampled
    depth, dispersion, one-tailed test results and separate geomorphic surveys.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil water content averaged 56.2 ± 0.4% in reference creeks and 58.5 ± 0.1%
  in nutrient-enriched creeks, a difference of 2.3 percentage points. Table 1 gives
  means ± SEM across two creeks per treatment. The one-tailed test of transformed
  water percentages gave P = 0.02. Live root and rhizome biomass averaged 579 ± 60
  g/m² in reference creeks and 387 ± 64 g/m² in enriched creeks (mean ± SEM). The
  one-tailed test gave P = 0.08, which met the authors’ stated α = 0.10.
source:
  git_revision: adb287f5dda4c1e14638d2f197b7b32a3042acb2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/salt_marsh__3c0519d1.yaml
    sha256: aa857dbb2d04f4a9b891e8cb8f3340f57ad935385297d337acff6b1f51f9c514
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T032044Z-massachusetts-intertidal-soil-storm-salinity/review.yaml
    sha256: ef301f358b4d0788e8e95b084b3d9fcf4412aafab8301669d2d7e9df3d88dabe
    role: context
targets:
- target_id: habitatmech:GOLD.22385a9b81
  label: intertidal salt marsh soil
  path: data/habitats/terrestrial/salt_marsh__3c0519d1.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__3c0519d1.yaml
    role: Authoritative study graph
scope:
  description: Deegan and colleagues measured soil water content and live root and
    rhizome biomass in the low-marsh banks of tidal creeks at Plum Island Estuary,
    Massachusetts.
  selection: The GOLD leaf Environmental > Terrestrial > Soil > Intertidal zone >
    Salt marsh denotes intertidal salt marsh soil. The study sampled rooted bank deposits
    within the tidal range at Plum Island, Massachusetts. The 34 GOLD organism assignments
    describe the category without establishing membership of these study samples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.22385a9b81
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Frozen GOLD salt-marsh soil path 8231
  summary: The GOLD leaf Environmental > Terrestrial > Soil > Intertidal zone > Salt
    marsh denotes intertidal salt marsh soil. The study sampled rooted bank deposits
    within the tidal range at Plum Island, Massachusetts. The 34 GOLD organism assignments
    describe the category without establishing membership of these study samples.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T00:31:11.226375Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261216T032044Z-massachusetts-intertidal-soil-storm-salinity/review.yaml
  locator: PRISME storm-salinity review on the intertidal soil record
  summary: The broader Plum Island salt-marsh feature already records the same paper’s
    high-marsh turf fracture density and exposed mud. The separate creek record uses
    a later study of respiration and shear strength. The King glucose-tracer and PRISME
    rainfall-salinity graphs on this soil owner concern other experiments.
  snapshot_sha256: ef301f358b4d0788e8e95b084b3d9fcf4412aafab8301669d2d7e9df3d88dabe
  accessed_at: '2026-12-17T00:31:11.226375Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:23075989
  locator: Methods, nutrient-enrichment experiment and below-ground responses
  summary: Two creek systems received nitrate and phosphate together on flooding tides
    during the growing seasons beginning in 2004. Two reference creeks received ambient
    tidal water. In the seventh treatment year (2010), the authors collected ten cores
    per creek from the banks vegetated by tall smooth cordgrass (Spartina alterniflora).
    The cores reached about 50 cm in depth. The authors based their statistical comparisons
    on the upper 20 cm. They measured water from the mass lost on drying subsamples
    and separated live roots and rhizomes from dead organic material in the remaining
    core material.
  snapshot_sha256: 9207391529aa39a5d74e55be8fe649dd61a5e91760238443b6e1382211298904
  accessed_at: '2026-12-17T00:31:11.226375Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:23075989
  locator: Table 1 and Figure 2b,d, printed page 390
  summary: Soil water content averaged 56.2 ± 0.4% in reference creeks and 58.5 ±
    0.1% in nutrient-enriched creeks, a difference of 2.3 percentage points. Table
    1 gives means ± SEM across two creeks per treatment. The one-tailed test of transformed
    water percentages gave P = 0.02. Live root and rhizome biomass averaged 579 ±
    60 g/m² in reference creeks and 387 ± 64 g/m² in enriched creeks (mean ± SEM).
    The one-tailed test gave P = 0.08, which met the authors’ stated α = 0.10. Fine
    dead organic material (1–3 mm) averaged 16.1 ± 1.9% in reference creeks and 26.7
    ± 4.5% in enriched creeks. Its one-tailed P = 0.17 exceeded the study threshold.
  snapshot_sha256: 68fc6d9046899013ba6ce6b6b01ba5265c763fda9f640205f9a9965ec09cefbd
  accessed_at: '2026-12-17T00:31:11.226375Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: PMID:23075989
  locator: Methods, statistical summary, geomorphic surveys and microbial process
    assays
  summary: The four creeks were the experimental units. The ten cores per creek provided
    within-creek samples. Nitrate and phosphate were co-applied. The survey of soil
    properties in 2010 gives a treatment comparison for that year. The proposed pathway
    through pore pressure and shear strength remains an interpretation. The potential
    denitrification assay used recovered sediment slurries from one creek in each
    treatment in year five. The litter respiration measurements used material retrieved
    from high-marsh litterbags. Neither provides an in situ microbial rate for the
    low-marsh soil cores in 2010.
  snapshot_sha256: 9207391529aa39a5d74e55be8fe649dd61a5e91760238443b6e1382211298904
  accessed_at: '2026-12-17T00:31:11.226375Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/salt_marsh__3c0519d1.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.22385a9b81
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/plum-island-low-marsh-soil-water/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.22385a9b81
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/plum-island-low-marsh-soil-water/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/plum-island-low-marsh-soil-water/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.22385a9b81
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water and live root stocks in the low-marsh bank
  outcome: supported
  summary: The cores reached about 50 cm in depth. The authors based their statistical
    comparisons on the upper 20 cm. They measured water from the mass lost on drying
    subsamples and separated live roots and rhizomes from dead organic material in
    the remaining core material. Fine dead organic material (1–3 mm) averaged 16.1
    ± 1.9% in reference creeks and 26.7 ± 4.5% in enriched creeks. Its one-tailed
    P = 0.17 exceeded the study threshold. The four creeks were the experimental units.
    The ten cores per creek provided within-creek samples. Nitrate and phosphate were
    co-applied. The survey of soil properties in 2010 gives a treatment comparison
    for that year. The proposed pathway through pore pressure and shear strength remains
    an interpretation.
  target_ids:
  - habitatmech:GOLD.22385a9b81
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: plum-island-low-marsh-soil-water
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The intertidal soil record lacks the year-seven growing-season nutrient enrichment
    comparison from Plum Island
  description: Deegan and colleagues measured soil water content and live root and
    rhizome biomass in the low-marsh banks of tidal creeks at Plum Island Estuary,
    Massachusetts. The broader Plum Island salt-marsh feature already records the
    same paper’s high-marsh turf fracture density and exposed mud. The separate creek
    record uses a later study of respiration and shear strength. The King glucose-tracer
    and PRISME rainfall-salinity graphs on this soil owner concern other experiments.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.22385a9b81
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__3c0519d1.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the 2010 low-marsh soil water and live root biomass contrasts from
    the whole-creek enrichment experiment, including the uncertain fine-detritus contrast.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both earlier soil studies and their source and history bytes.
  - Record the upper 20 cm, four experimental creeks and ten subsampled cores per
    creek.
  - Give the one-tailed P values, stated threshold, fine detritus result and measurement
    units.
  target_ids:
  - habitatmech:GOLD.22385a9b81
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__3c0519d1.yaml
    role: Authoritative study graph
limitations:
- The four creeks were the experimental units. The ten cores per creek provided within-creek
  samples. Nitrate and phosphate were co-applied. The survey of soil properties in
  2010 gives a treatment comparison for that year. The proposed pathway through pore
  pressure and shear strength remains an interpretation.
- The potential denitrification assay used recovered sediment slurries from one creek
  in each treatment in year five. The litter respiration measurements used material
  retrieved from high-marsh litterbags. Neither provides an in situ microbial rate
  for the low-marsh soil cores in 2010.
- The broader Plum Island salt-marsh feature already records the same paper’s high-marsh
  turf fracture density and exposed mud. The separate creek record uses a later study
  of respiration and shear strength. The King glucose-tracer and PRISME rainfall-salinity
  graphs on this soil owner concern other experiments.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T032044Z-massachusetts-intertidal-soil-storm-salinity
  relationship: follows_up
```
