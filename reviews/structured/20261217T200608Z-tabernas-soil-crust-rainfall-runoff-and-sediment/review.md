# Rainfall intensity, runoff and detached sediment in Tabernas soil crusts

- Review: 20261217T200608Z-tabernas-soil-crust-rainfall-runoff-and-sediment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T20:03:43.207923Z
- Finished UTC: 2026-12-17T20:06:08.080524Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across wet runs, the fraction of applied water recovered as runoff increased with rainfall intensity through 120 mm/h. The mean fractions at 120 and 240 mm/h were similar. Runoff started sooner as rainfall intensity increased in the wet treatments. The average time at 120 mm/h approached the minimum observed in the final 240 mm/h run. Among wet runs, dry sediment mass per litre of runoff peaked at 60 mm/h and decreased at higher intensities. The physical crusts accounted for this pattern. Biological crusts yielded lower sediment concentrations than physical crusts under simulated rainfall. All sampled biological crusts remained macroscopically intact through the final 240 mm/h treatment.

## Scope And Provenance

Physical and biological crusts collected from the Tabernas Desert in southeast Spain and tested under simulated rainfall.

Selection: The native soil-crust definition includes both biologically consolidated surface soils and abiotic crusts. The study distinguishes both kinds at collection.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base affa609de866608ddc668c224cac72ec697190a2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b1b5044bde | data/habitats/terrestrial/soil_crust.yaml | generated | soil crust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b1b5044bde | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b1b5044bde | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b1b5044bde | The native validation passed. |

## Scientific And Domain Assessments

### Runoff generation and sediment concentrations in Tabernas soil crusts

evidence: supported. Targets: habitatmech:GOLD.b1b5044bde.

The Tabernas study sampled intact soil cores from three physical crust types and four biological crust types. Each of three sets contained four replicates of each crust type, for 84 cores in total. Each laboratory simulation applied 24 mm of rainfall to a core tilted 15 degrees. Initial intensities of 18, 60 or 120 mm/h were repeated on the same core after wetting. All cores then received a final wet treatment at 240 mm/h. Across wet runs, the fraction of applied water recovered as runoff increased with rainfall intensity through 120 mm/h. The mean fractions at 120 and 240 mm/h were similar. Runoff started sooner as rainfall intensity increased in the wet treatments. The average time at 120 mm/h approached the minimum observed in the final 240 mm/h run. Among wet runs, dry sediment mass per litre of runoff peaked at 60 mm/h and decreased at higher intensities. The physical crusts accounted for this pattern. Biological crusts yielded lower sediment concentrations than physical crusts under simulated rainfall. All sampled biological crusts remained macroscopically intact through the final 240 mm/h treatment.

## Findings

### F1: Simulated rainfall links rain intensity and crust class to different runoff and sediment responses

minor / open / confirmed; issue key: tabernas-soil-crust-rainfall-runoff-and-sediment.

The Tabernas study sampled intact soil cores from three physical crust types and four biological crust types. Each of three sets contained four replicates of each crust type, for 84 cores in total. Each laboratory simulation applied 24 mm of rainfall to a core tilted 15 degrees. Initial intensities of 18, 60 or 120 mm/h were repeated on the same core after wetting. All cores then received a final wet treatment at 240 mm/h. Across wet runs, the fraction of applied water recovered as runoff increased with rainfall intensity through 120 mm/h. The mean fractions at 120 and 240 mm/h were similar. Runoff started sooner as rainfall intensity increased in the wet treatments. The average time at 120 mm/h approached the minimum observed in the final 240 mm/h run. Among wet runs, dry sediment mass per litre of runoff peaked at 60 mm/h and decreased at higher intensities. The physical crusts accounted for this pattern. Biological crusts yielded lower sediment concentrations than physical crusts under simulated rainfall. All sampled biological crusts remained macroscopically intact through the final 240 mm/h treatment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the core-scale runoff and sediment responses with separate intensity and crust-type comparisons.

- Keep all response measurements tied to simulated rainfall on intact field cores.
- Preserve the repeated wet treatment, the nonmonotonic sediment concentration and the reported measurement unit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_crust.yaml; Native identity and source attestation | supports | The native soil-crust definition includes both biologically consolidated surface soils and abiotic crusts. The study distinguishes both kinds at collection. |
| E2 | https://doi.org/10.3389/fmicb.2023.1171096; Soil sampling, rainfall simulation and Table 1, including the final wet-only treatment | supports | The Tabernas study sampled intact soil cores from three physical crust types and four biological crust types. Each of three sets contained four replicates of each crust type, for 84 cores in total. Each laboratory simulation applied 24 mm of rainfall to a core tilted 15 degrees. Initial intensities of 18, 60 or 120 mm/h were repeated on the same core after wetting. All cores then received a final wet treatment at 240 mm/h. |
| E3 | https://doi.org/10.3389/fmicb.2023.1171096; Results and Figure 5A–B, wet experimental runs | supports | Across wet runs, the fraction of applied water recovered as runoff increased with rainfall intensity through 120 mm/h. The mean fractions at 120 and 240 mm/h were similar. Runoff started sooner as rainfall intensity increased in the wet treatments. The average time at 120 mm/h approached the minimum observed in the final 240 mm/h run. |
| E4 | https://doi.org/10.3389/fmicb.2023.1171096; Methods, Results and Figure 6A–E, dry sediment per litre of runoff and macroscopic inspection | supports | Among wet runs, dry sediment mass per litre of runoff peaked at 60 mm/h and decreased at higher intensities. The physical crusts accounted for this pattern. Biological crusts yielded lower sediment concentrations than physical crusts under simulated rainfall. All sampled biological crusts remained macroscopically intact through the final 240 mm/h treatment. |

## Limits And Additional Notes

- The 240 mm/h runs used already wetted cores following their assigned lower-intensity treatment. Each crust type had 12 observations at 240 mm/h and four replicates per lower intensity.
- Sediment was measured as dry mass per litre of collected runoff. Catchment sediment yield, erosion per unit land area and long-term crust succession fall outside the experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T200608Z-tabernas-soil-crust-rainfall-runoff-and-sediment
kind: record
repository: CultureBotAI/HabitatMech
title: Rainfall intensity, runoff and detached sediment in Tabernas soil crusts
started_at: '2026-12-17T20:03:43.207923Z'
finished_at: '2026-12-17T20:06:08.080524Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the primary article, all 21 treatment rows in Table
    1, collection design and response units, and the reported results for Figures
    5 and 6.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across wet runs, the fraction of applied water recovered as runoff increased
  with rainfall intensity through 120 mm/h. The mean fractions at 120 and 240 mm/h
  were similar. Runoff started sooner as rainfall intensity increased in the wet treatments.
  The average time at 120 mm/h approached the minimum observed in the final 240 mm/h
  run. Among wet runs, dry sediment mass per litre of runoff peaked at 60 mm/h and
  decreased at higher intensities. The physical crusts accounted for this pattern.
  Biological crusts yielded lower sediment concentrations than physical crusts under
  simulated rainfall. All sampled biological crusts remained macroscopically intact
  through the final 240 mm/h treatment.
source:
  git_revision: affa609de866608ddc668c224cac72ec697190a2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil_crust.yaml
    sha256: 2b067642fee10564d1a9eda9f80ab9402619197df4a3f832efcb6fe0afe978f4
    role: target
  - path: reviews/structured/20261216T002700Z-canyonlands-crust-applied/review.yaml
    sha256: 9cc167ce949f67b624d5cb8b030112b3bda7b99c6ea504b374ba72f4e62a3d12
    role: context
targets:
- target_id: habitatmech:GOLD.b1b5044bde
  label: soil crust
  path: data/habitats/terrestrial/soil_crust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_crust.yaml
    role: Authoritative study graph
scope:
  description: Physical and biological crusts collected from the Tabernas Desert in
    southeast Spain and tested under simulated rainfall.
  selection: The native soil-crust definition includes both biologically consolidated
    surface soils and abiotic crusts. The study distinguishes both kinds at collection.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b1b5044bde
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_crust.yaml
  locator: Native identity and source attestation
  summary: The native soil-crust definition includes both biologically consolidated
    surface soils and abiotic crusts. The study distinguishes both kinds at collection.
  snapshot_sha256: 2b067642fee10564d1a9eda9f80ab9402619197df4a3f832efcb6fe0afe978f4
  accessed_at: '2026-12-17T20:06:08.080524Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2023.1171096
  locator: Soil sampling, rainfall simulation and Table 1, including the final wet-only
    treatment
  summary: The Tabernas study sampled intact soil cores from three physical crust
    types and four biological crust types. Each of three sets contained four replicates
    of each crust type, for 84 cores in total. Each laboratory simulation applied
    24 mm of rainfall to a core tilted 15 degrees. Initial intensities of 18, 60 or
    120 mm/h were repeated on the same core after wetting. All cores then received
    a final wet treatment at 240 mm/h.
  snapshot_sha256: 2d6395a97bd2e591b4ddaf1de66635061d2d7cb829d85097276411e124ffe4a3
  accessed_at: '2026-12-17T20:06:08.080524Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2023.1171096
  locator: Results and Figure 5A–B, wet experimental runs
  summary: Across wet runs, the fraction of applied water recovered as runoff increased
    with rainfall intensity through 120 mm/h. The mean fractions at 120 and 240 mm/h
    were similar. Runoff started sooner as rainfall intensity increased in the wet
    treatments. The average time at 120 mm/h approached the minimum observed in the
    final 240 mm/h run.
  snapshot_sha256: 2d6395a97bd2e591b4ddaf1de66635061d2d7cb829d85097276411e124ffe4a3
  accessed_at: '2026-12-17T20:06:08.080524Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2023.1171096
  locator: Methods, Results and Figure 6A–E, dry sediment per litre of runoff and
    macroscopic inspection
  summary: Among wet runs, dry sediment mass per litre of runoff peaked at 60 mm/h
    and decreased at higher intensities. The physical crusts accounted for this pattern.
    Biological crusts yielded lower sediment concentrations than physical crusts under
    simulated rainfall. All sampled biological crusts remained macroscopically intact
    through the final 240 mm/h treatment.
  snapshot_sha256: 2d6395a97bd2e591b4ddaf1de66635061d2d7cb829d85097276411e124ffe4a3
  accessed_at: '2026-12-17T20:06:08.080524Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil_crust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/tabernas-soil-crust-rainfall-runoff-and-sediment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/tabernas-soil-crust-rainfall-runoff-and-sediment/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/tabernas-soil-crust-rainfall-runoff-and-sediment/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Runoff generation and sediment concentrations in Tabernas soil crusts
  outcome: supported
  summary: The Tabernas study sampled intact soil cores from three physical crust
    types and four biological crust types. Each of three sets contained four replicates
    of each crust type, for 84 cores in total. Each laboratory simulation applied
    24 mm of rainfall to a core tilted 15 degrees. Initial intensities of 18, 60 or
    120 mm/h were repeated on the same core after wetting. All cores then received
    a final wet treatment at 240 mm/h. Across wet runs, the fraction of applied water
    recovered as runoff increased with rainfall intensity through 120 mm/h. The mean
    fractions at 120 and 240 mm/h were similar. Runoff started sooner as rainfall
    intensity increased in the wet treatments. The average time at 120 mm/h approached
    the minimum observed in the final 240 mm/h run. Among wet runs, dry sediment mass
    per litre of runoff peaked at 60 mm/h and decreased at higher intensities. The
    physical crusts accounted for this pattern. Biological crusts yielded lower sediment
    concentrations than physical crusts under simulated rainfall. All sampled biological
    crusts remained macroscopically intact through the final 240 mm/h treatment.
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: tabernas-soil-crust-rainfall-runoff-and-sediment
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Simulated rainfall links rain intensity and crust class to different runoff
    and sediment responses
  description: The Tabernas study sampled intact soil cores from three physical crust
    types and four biological crust types. Each of three sets contained four replicates
    of each crust type, for 84 cores in total. Each laboratory simulation applied
    24 mm of rainfall to a core tilted 15 degrees. Initial intensities of 18, 60 or
    120 mm/h were repeated on the same core after wetting. All cores then received
    a final wet treatment at 240 mm/h. Across wet runs, the fraction of applied water
    recovered as runoff increased with rainfall intensity through 120 mm/h. The mean
    fractions at 120 and 240 mm/h were similar. Runoff started sooner as rainfall
    intensity increased in the wet treatments. The average time at 120 mm/h approached
    the minimum observed in the final 240 mm/h run. Among wet runs, dry sediment mass
    per litre of runoff peaked at 60 mm/h and decreased at higher intensities. The
    physical crusts accounted for this pattern. Biological crusts yielded lower sediment
    concentrations than physical crusts under simulated rainfall. All sampled biological
    crusts remained macroscopically intact through the final 240 mm/h treatment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_crust.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the core-scale runoff and sediment responses with separate intensity
    and crust-type comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep all response measurements tied to simulated rainfall on intact field cores.
  - Preserve the repeated wet treatment, the nonmonotonic sediment concentration and
    the reported measurement unit.
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_crust.yaml
    role: Authoritative study graph
limitations:
- The 240 mm/h runs used already wetted cores following their assigned lower-intensity
  treatment. Each crust type had 12 observations at 240 mm/h and four replicates per
  lower intensity.
- Sediment was measured as dry mass per litre of collected runoff. Catchment sediment
  yield, erosion per unit land area and long-term crust succession fall outside the
  experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T002700Z-canyonlands-crust-applied
  relationship: The earlier field study followed recovery of disturbed biological
    crust in Canyonlands. The Tabernas experiment compared hydrologic and sediment
    responses of intact biological and physical crusts.
```
