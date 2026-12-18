# Replacing field soil with maize-straw biochar changed nitrogen and phosphorus concentrations in green-roof runoff in Nanjing

- Review: 20261218T213748Z-nanjing-green-roof-soil-biochar-and-runoff-nitrogen-and-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:36:06.245279Z
- Finished UTC: 2026-12-18T21:37:48.174901Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In replicated rooftop modules, replacing part of the soil with maize-straw biochar lowered mean total nitrogen concentration in runoff and raised mean total phosphorus concentration and pH. Twenty-one modules were measured across six runoff events. Each formulation changed both the soil fraction and the biochar fraction.

## Scope And Provenance

Runoff from newly installed planted modules on one teaching-building roof at Nanjing Forestry University during 2022.

Selection: The measured 10 cm growing layer contained local field soil, perlite and vermiculite and supported Sedum on a building roof. It fits the green roof soil record and its native GOLD 7135 source path.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 50c177777ffb96920f3cc5bcc1927ce0b4ced40d.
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

### Replacing field soil with maize-straw biochar changed nitrogen and phosphorus concentrations in green-roof runoff in Nanjing

evidence: supported. Targets: habitatmech:GOLD.5d6193a7b8.

Twenty-one Sedum modules on one Nanjing rooftop received seven mixtures, three modules per mixture. Soil made up 70% of the control by volume. Replacing 10, 15 or 20 percentage points of soil with maize-straw or rice-husk biochar left perlite and vermiculite each at 15%. The growing layer was 10 cm deep. Mean total nitrogen in runoff was 103.68 mg/L from the control. Across the three maize-straw formulations, means ranged from 3.97 to 10.12 mg/L. Six rain events generated monitored runoff from the same modules. Control runoff contained a mean of 0.27 mg/L total phosphorus. The maize-straw treatment means ranged from 0.58 to 1.07 mg/L. The measurements concern collected runoff water. Mean runoff pH was 7.15 in the control and ranged from 7.49 to 7.71 across maize-straw formulations. The time series showed a treatment-by-time interaction.

## Findings

### F1: A replicated roof experiment measured opposing nitrogen and phosphorus concentration responses

minor / open / confirmed; issue key: nanjing-green-roof-soil-biochar-and-runoff-nitrogen-and-phosphorus.

Twenty-one Sedum modules on one Nanjing rooftop received seven mixtures, three modules per mixture. Soil made up 70% of the control by volume. Replacing 10, 15 or 20 percentage points of soil with maize-straw or rice-husk biochar left perlite and vermiculite each at 15%. The growing layer was 10 cm deep. Mean total nitrogen in runoff was 103.68 mg/L from the control. Across the three maize-straw formulations, means ranged from 3.97 to 10.12 mg/L. Six rain events generated monitored runoff from the same modules. Control runoff contained a mean of 0.27 mg/L total phosphorus. The maize-straw treatment means ranged from 0.58 to 1.07 mg/L. The measurements concern collected runoff water. Mean runoff pH was 7.15 in the control and ranged from 7.49 to 7.71 across maize-straw formulations. The time series showed a treatment-by-time interaction.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field comparison of roof soil mixtures, runoff nitrogen, phosphorus and pH.

- Verify mixture fractions and numbers of modules against Methods and Table 1.
- Keep runoff concentrations in mg/L and report the published ranges across treatments.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/green_roof.yaml; Native identity and source attestation | supports | The measured 10 cm growing layer contained local field soil, perlite and vermiculite and supported Sedum on a building roof. It fits the green roof soil record and its native GOLD 7135 source path. |
| E2 | https://doi.org/10.3390/su15054081; Methods 2.1, Table 1 and Figure 2 | supports | Twenty-one Sedum modules on one Nanjing rooftop received seven mixtures, three modules per mixture. Soil made up 70% of the control by volume. Replacing 10, 15 or 20 percentage points of soil with maize-straw or rice-husk biochar left perlite and vermiculite each at 15%. The growing layer was 10 cm deep. |
| E3 | https://doi.org/10.3390/su15054081; Abstract, Results 3.2, Figure 3b and Table 3 | supports | Mean total nitrogen in runoff was 103.68 mg/L from the control. Across the three maize-straw formulations, means ranged from 3.97 to 10.12 mg/L. Six rain events generated monitored runoff from the same modules. |
| E4 | https://doi.org/10.3390/su15054081; Abstract, Results 3.3, Figure 3d and Table 3 | supports | Control runoff contained a mean of 0.27 mg/L total phosphorus. The maize-straw treatment means ranged from 0.58 to 1.07 mg/L. The measurements concern collected runoff water. |
| E5 | https://doi.org/10.3390/su15054081; Abstract, Results 3.1, Figure 3a and Table 3 | supports | Mean runoff pH was 7.15 in the control and ranged from 7.49 to 7.71 across maize-straw formulations. The time series showed a treatment-by-time interaction. |

## Limits And Additional Notes

- Results cover one site during establishment. Rain events on a module are repeated measurements.
- The reported endpoints are concentrations in runoff and pH. Changes in soil volume, biochar chemistry and physical retention cannot be isolated from one another.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T213748Z-nanjing-green-roof-soil-biochar-and-runoff-nitrogen-and-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Replacing field soil with maize-straw biochar changed nitrogen and phosphorus
  concentrations in green-roof runoff in Nanjing
started_at: '2026-12-18T21:36:06.245279Z'
finished_at: '2026-12-18T21:37:48.174901Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the mixture table, rooftop assembly, number of independent
    modules and repeated events, and units of the published responses.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In replicated rooftop modules, replacing part of the soil with maize-straw
  biochar lowered mean total nitrogen concentration in runoff and raised mean total
  phosphorus concentration and pH. Twenty-one modules were measured across six runoff
  events. Each formulation changed both the soil fraction and the biochar fraction.
source:
  git_revision: 50c177777ffb96920f3cc5bcc1927ce0b4ced40d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/green_roof.yaml
    sha256: 1e4b5d24fcfe7ad6bf343bbecdd685d626bb57c848fbe05984e93da8a5195154
    role: target
  - path: reviews/structured/20261217T065115Z-paris-rooftop-compost-soil/review.yaml
    sha256: f9a1739c0c2852bf691070aaf4f0775464b2f6c6ff4a9776e0ab62e689debb80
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
  description: Runoff from newly installed planted modules on one teaching-building
    roof at Nanjing Forestry University during 2022.
  selection: The measured 10 cm growing layer contained local field soil, perlite
    and vermiculite and supported Sedum on a building roof. It fits the green roof
    soil record and its native GOLD 7135 source path.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5d6193a7b8
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/green_roof.yaml
  locator: Native identity and source attestation
  summary: The measured 10 cm growing layer contained local field soil, perlite and
    vermiculite and supported Sedum on a building roof. It fits the green roof soil
    record and its native GOLD 7135 source path.
  snapshot_sha256: 1e4b5d24fcfe7ad6bf343bbecdd685d626bb57c848fbe05984e93da8a5195154
  accessed_at: '2026-12-18T21:37:48.174901Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/su15054081
  locator: Methods 2.1, Table 1 and Figure 2
  summary: Twenty-one Sedum modules on one Nanjing rooftop received seven mixtures,
    three modules per mixture. Soil made up 70% of the control by volume. Replacing
    10, 15 or 20 percentage points of soil with maize-straw or rice-husk biochar left
    perlite and vermiculite each at 15%. The growing layer was 10 cm deep.
  snapshot_sha256: b872c8c4b3bf2b4220d149ba8afb0e5edea8f63d52a57a05cc96dc461cfe7d73
  accessed_at: '2026-12-18T21:37:48.174901Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/su15054081
  locator: Abstract, Results 3.2, Figure 3b and Table 3
  summary: Mean total nitrogen in runoff was 103.68 mg/L from the control. Across
    the three maize-straw formulations, means ranged from 3.97 to 10.12 mg/L. Six
    rain events generated monitored runoff from the same modules.
  snapshot_sha256: b872c8c4b3bf2b4220d149ba8afb0e5edea8f63d52a57a05cc96dc461cfe7d73
  accessed_at: '2026-12-18T21:37:48.174901Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/su15054081
  locator: Abstract, Results 3.3, Figure 3d and Table 3
  summary: Control runoff contained a mean of 0.27 mg/L total phosphorus. The maize-straw
    treatment means ranged from 0.58 to 1.07 mg/L. The measurements concern collected
    runoff water.
  snapshot_sha256: b872c8c4b3bf2b4220d149ba8afb0e5edea8f63d52a57a05cc96dc461cfe7d73
  accessed_at: '2026-12-18T21:37:48.174901Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/su15054081
  locator: Abstract, Results 3.1, Figure 3a and Table 3
  summary: Mean runoff pH was 7.15 in the control and ranged from 7.49 to 7.71 across
    maize-straw formulations. The time series showed a treatment-by-time interaction.
  snapshot_sha256: b872c8c4b3bf2b4220d149ba8afb0e5edea8f63d52a57a05cc96dc461cfe7d73
  accessed_at: '2026-12-18T21:37:48.174901Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/nanjing-green-roof-soil-biochar-and-runoff-nitrogen-and-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/nanjing-green-roof-soil-biochar-and-runoff-nitrogen-and-phosphorus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/nanjing-green-roof-soil-biochar-and-runoff-nitrogen-and-phosphorus/projected.tsv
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
  topic: Replacing field soil with maize-straw biochar changed nitrogen and phosphorus
    concentrations in green-roof runoff in Nanjing
  outcome: supported
  summary: Twenty-one Sedum modules on one Nanjing rooftop received seven mixtures,
    three modules per mixture. Soil made up 70% of the control by volume. Replacing
    10, 15 or 20 percentage points of soil with maize-straw or rice-husk biochar left
    perlite and vermiculite each at 15%. The growing layer was 10 cm deep. Mean total
    nitrogen in runoff was 103.68 mg/L from the control. Across the three maize-straw
    formulations, means ranged from 3.97 to 10.12 mg/L. Six rain events generated
    monitored runoff from the same modules. Control runoff contained a mean of 0.27
    mg/L total phosphorus. The maize-straw treatment means ranged from 0.58 to 1.07
    mg/L. The measurements concern collected runoff water. Mean runoff pH was 7.15
    in the control and ranged from 7.49 to 7.71 across maize-straw formulations. The
    time series showed a treatment-by-time interaction.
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
  issue_key: nanjing-green-roof-soil-biochar-and-runoff-nitrogen-and-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A replicated roof experiment measured opposing nitrogen and phosphorus concentration
    responses
  description: Twenty-one Sedum modules on one Nanjing rooftop received seven mixtures,
    three modules per mixture. Soil made up 70% of the control by volume. Replacing
    10, 15 or 20 percentage points of soil with maize-straw or rice-husk biochar left
    perlite and vermiculite each at 15%. The growing layer was 10 cm deep. Mean total
    nitrogen in runoff was 103.68 mg/L from the control. Across the three maize-straw
    formulations, means ranged from 3.97 to 10.12 mg/L. Six rain events generated
    monitored runoff from the same modules. Control runoff contained a mean of 0.27
    mg/L total phosphorus. The maize-straw treatment means ranged from 0.58 to 1.07
    mg/L. The measurements concern collected runoff water. Mean runoff pH was 7.15
    in the control and ranged from 7.49 to 7.71 across maize-straw formulations. The
    time series showed a treatment-by-time interaction.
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
  description: Add the field comparison of roof soil mixtures, runoff nitrogen, phosphorus
    and pH.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify mixture fractions and numbers of modules against Methods and Table 1.
  - Keep runoff concentrations in mg/L and report the published ranges across treatments.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
limitations:
- Results cover one site during establishment. Rain events on a module are repeated
  measurements.
- The reported endpoints are concentrations in runoff and pH. Changes in soil volume,
  biochar chemistry and physical retention cannot be isolated from one another.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T065115Z-paris-rooftop-compost-soil
  relationship: follows_up
```
