# Six years of grass–arable conversion changed aggregate stability in Highfield bulk soil

- Review: 20261216T070408Z-highfield-agricultural-aggregate-stability
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T07:02:06.325852Z
- Finished UTC: 2026-12-16T07:04:08.799290Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Replacing long-term arable management with grass reduced the amount of clay released from both aggregate sizes. Converting long-term grass to arable management increased clay release from the larger aggregates. The smaller aggregates showed no statistically significant response to that conversion.

## Scope And Provenance

The grass and arable plots of the Highfield land-use change experiment at Rothamsted, England, sampled at 6–15 cm in March 2015.

Selection: The study sampled bulk agricultural soil in blocks from three randomly chosen positions per plot and separated aggregates by size. Collection did not target soil attached to roots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.041f853bab | data/habitats/terrestrial/bulk_soil__e5568696.yaml | generated | agricultural bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.041f853bab | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.041f853bab | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.041f853bab | The native validation passed. |

## Scientific And Domain Assessments

### Bulk-soil aggregate stability after converting grassland to arable management or arable land to grass

evidence: supported. Targets: habitatmech:GOLD.041f853bab.

The randomized-block comparisons at Highfield distinguish the initial land use, the conversion direction, aggregate diameter and a laboratory measure of clay dispersion. The direction and magnitude differed between the two conversions.

## Findings

### F1: Highfield field treatments address agricultural bulk-soil structure alongside the existing nitrogen study

minor / open / confirmed; issue key: highfield-agricultural-aggregate-stability.

The randomized-block comparisons at Highfield distinguish the initial land use, the conversion direction, aggregate diameter and a laboratory measure of clay dispersion. The direction and magnitude differed between the two conversions.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured six-year responses of the two aggregate-size classes to the agricultural bulk-soil record.

- Check the management history and sampling depth against sections 2.1–2.2 and Figure 1.
- Use the relative differences above the comparison arrows in Figures 4 and 5. The underlined fractions use a different denominator.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__e5568696.yaml; Native identity and source attestation | supports | The study sampled bulk agricultural soil in blocks from three randomly chosen positions per plot and separated aggregates by size. Collection did not target soil attached to roots. |
| E2 | https://doi.org/10.1016/j.geoderma.2020.114181; Jensen et al. (2020), sections 2.1–2.3 and 3.3, Figures 4a–b and 5d–e. | supports | Soil blocks sampled six years after land-use conversion supplied paired aggregate-size assays. |

## Limits And Additional Notes

- The fields changed tillage and plant cover together. This experiment does not isolate their individual contributions.
- The outcome is clay dispersibility after standardized rewetting and agitation. The study did not measure field erosion or runoff with this assay.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T070408Z-highfield-agricultural-aggregate-stability
kind: record
repository: CultureBotAI/HabitatMech
title: Six years of grass–arable conversion changed aggregate stability in Highfield
  bulk soil
started_at: '2026-12-16T07:02:06.325852Z'
finished_at: '2026-12-16T07:04:08.799290Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the direction, magnitude and significance letters on
    the plotted contrasts with the Results text and cross-checked the plot allocation
    and soil processing.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Replacing long-term arable management with grass reduced the amount of clay
  released from both aggregate sizes. Converting long-term grass to arable management
  increased clay release from the larger aggregates. The smaller aggregates showed
  no statistically significant response to that conversion.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__e5568696.yaml
    sha256: 5e1fee4b836ba95340da90d41cdb170377e806e9e81aab97820f3694a841b182
    role: target
  - path: reviews/structured/20261212T125641Z-qualified-bulk-five-current-applied-followup/review.yaml
    sha256: 50f4f42cc55371de1b0517e61bf4f0aa6dfd6d3ad6c626a9654c1f2bbe8830ff
    role: context
targets:
- target_id: habitatmech:GOLD.041f853bab
  label: agricultural bulk soil
  path: data/habitats/terrestrial/bulk_soil__e5568696.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e5568696.yaml
    role: Authoritative study graph
scope:
  description: The grass and arable plots of the Highfield land-use change experiment
    at Rothamsted, England, sampled at 6–15 cm in March 2015.
  selection: The study sampled bulk agricultural soil in blocks from three randomly
    chosen positions per plot and separated aggregates by size. Collection did not
    target soil attached to roots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.041f853bab
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__e5568696.yaml
  locator: Native identity and source attestation
  summary: The study sampled bulk agricultural soil in blocks from three randomly
    chosen positions per plot and separated aggregates by size. Collection did not
    target soil attached to roots.
  snapshot_sha256: 5e1fee4b836ba95340da90d41cdb170377e806e9e81aab97820f3694a841b182
  accessed_at: '2026-12-16T07:04:08.799290Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2020.114181
  locator: Jensen et al. (2020), sections 2.1–2.3 and 3.3, Figures 4a–b and 5d–e.
  summary: Soil blocks sampled six years after land-use conversion supplied paired
    aggregate-size assays.
  snapshot_sha256: 20f344aac9dc2012bab57504747907e01ddbad6bbf6627e62ff3f9ca5db5b57f
  accessed_at: '2026-12-16T07:04:08.799290Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__e5568696.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/highfield-agricultural-aggregate-stability/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/highfield-agricultural-aggregate-stability/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/highfield-agricultural-aggregate-stability/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bulk-soil aggregate stability after converting grassland to arable management
    or arable land to grass
  outcome: supported
  summary: The randomized-block comparisons at Highfield distinguish the initial land
    use, the conversion direction, aggregate diameter and a laboratory measure of
    clay dispersion. The direction and magnitude differed between the two conversions.
  target_ids:
  - habitatmech:GOLD.041f853bab
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: highfield-agricultural-aggregate-stability
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Highfield field treatments address agricultural bulk-soil structure alongside
    the existing nitrogen study
  description: The randomized-block comparisons at Highfield distinguish the initial
    land use, the conversion direction, aggregate diameter and a laboratory measure
    of clay dispersion. The direction and magnitude differed between the two conversions.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.041f853bab
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e5568696.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured six-year responses of the two aggregate-size classes
    to the agricultural bulk-soil record.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the management history and sampling depth against sections 2.1–2.2 and Figure
    1.
  - Use the relative differences above the comparison arrows in Figures 4 and 5. The
    underlined fractions use a different denominator.
  target_ids:
  - habitatmech:GOLD.041f853bab
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e5568696.yaml
    role: Authoritative study graph
limitations:
- The fields changed tillage and plant cover together. This experiment does not isolate
  their individual contributions.
- The outcome is clay dispersibility after standardized rewetting and agitation. The
  study did not measure field erosion or runoff with this assay.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T125641Z-qualified-bulk-five-current-applied-followup
  relationship: The earlier review established the agricultural bulk-soil identity
    and preserved the existing nitrogen experiment. Highfield provides independent
    structural measurements.
```
