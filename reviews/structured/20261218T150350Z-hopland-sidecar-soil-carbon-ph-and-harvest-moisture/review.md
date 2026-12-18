# Root detritus, soil pH and harvest moisture in Hopland oat microcosms

- Review: 20261218T150350Z-hopland-sidecar-soil-carbon-ph-and-harvest-moisture
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T15:02:35.361032Z
- Finished UTC: 2026-12-18T15:03:50.535592Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Root detritus increased measured carbon concentration and first-harvest pH in the remaining sidecar soil. At the last harvest, both amended and unamended soil had less water than at the three earlier harvests.

## Scope And Provenance

Physical and chemical measurements on soil remaining in oat microcosm sidecars after collection of biological samples.

Selection: This experiment used soil held in an artificial microcosm, as defined by the source record. Its existing Hopland graph concerns bacterial diversity in adhering rhizosphere material. This graph records different measurements in the same trial.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 173a96962b2a4ffde8d189239c17d5b0a1f349f5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b1d707114a | data/habitats/engineered/soil__5796ed83.yaml | generated | microcosm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |

## Scientific And Domain Assessments

### Root detritus, soil pH and harvest moisture in Hopland oat microcosms

evidence: supported. Targets: habitatmech:GOLD.b1d707114a.

The oat microcosms contained loam collected at Hopland. The authors used the remaining sidecar soil for pH and water measurements after collecting material for the biological analyses. They measured total carbon on a subset. The sidecars received aged oat-root detritus or were left unamended. The experiment had three biological replicates per treatment and harvest. Adding root detritus increased measured soil carbon from 2.0% to 2.8% in the analyzed subset. The comparison does not measure carbon mineralization. At the first harvest, the pH means were 5.318 with detritus and 5.182 without. The paper reports a significant difference of 0.14 pH units. The later differences in plotted means were 0.109, 0.045 and 0.055 at marked-root ages of 6, 12 and 22 days. Sidecars were harvested separately at marked-root ages of 3, 6, 12 and 22 days. These ages describe the marked roots at harvest. At root ages of 3 and 22 days, mean water content was 0.391 and 0.104 g water per g dry soil with detritus, and 0.361 and 0.108 without. Both treatments were driest at the final harvest. The comparison uses different microcosms at different times.

## Findings

### F1: The Hopland experiment measured carbon, pH and water in the remaining sidecar soil

minor / open / confirmed; issue key: hopland-sidecar-soil-carbon-ph-and-harvest-moisture.

The oat microcosms contained loam collected at Hopland. The authors used the remaining sidecar soil for pH and water measurements after collecting material for the biological analyses. They measured total carbon on a subset. The sidecars received aged oat-root detritus or were left unamended. The experiment had three biological replicates per treatment and harvest. Adding root detritus increased measured soil carbon from 2.0% to 2.8% in the analyzed subset. The comparison does not measure carbon mineralization. At the first harvest, the pH means were 5.318 with detritus and 5.182 without. The paper reports a significant difference of 0.14 pH units. The later differences in plotted means were 0.109, 0.045 and 0.055 at marked-root ages of 6, 12 and 22 days. Sidecars were harvested separately at marked-root ages of 3, 6, 12 and 22 days. These ages describe the marked roots at harvest. At root ages of 3 and 22 days, mean water content was 0.391 and 0.104 g water per g dry soil with detritus, and 0.361 and 0.108 without. Both treatments were driest at the final harvest. The comparison uses different microcosms at different times.

## Recommended Actions And Acceptance Checks

### ACT1

Add the physical and chemical measurements in the remaining microcosm sidecar soil.

- Verify the sidecar soil sampling compartment and carbon subset.
- Match the chart references to the Figure S4 caption and check treatment labels, means, units and harvest ages.
- Preserve the three earlier graphs and their separate compartments and study designs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/soil__5796ed83.yaml; Native identity and source attestation | supports | This experiment used soil held in an artificial microcosm, as defined by the source record. Its existing Hopland graph concerns bacterial diversity in adhering rhizosphere material. This graph records different measurements in the same trial. |
| E2 | https://doi.org/10.1038/s41396-019-0582-x; Methods, experimental design and collection of soil for edaphic characterization | supports | The oat microcosms contained loam collected at Hopland. The authors used the remaining sidecar soil for pH and water measurements after collecting material for the biological analyses. They measured total carbon on a subset. |
| E3 | https://doi.org/10.1038/s41396-019-0582-x; Methods, sidecar amendments and harvests | supports | The sidecars received aged oat-root detritus or were left unamended. The experiment had three biological replicates per treatment and harvest. |
| E4 | https://doi.org/10.1038/s41396-019-0582-x; Results, Microcosm soil properties | supports | Adding root detritus increased measured soil carbon from 2.0% to 2.8% in the analyzed subset. The comparison does not measure carbon mineralization. |
| E5 | https://doi.org/10.1038/s41396-019-0582-x; Fig. S4B, chart3 and main article Results | supports | At the first harvest, the pH means were 5.318 with detritus and 5.182 without. The paper reports a significant difference of 0.14 pH units. The later differences in plotted means were 0.109, 0.045 and 0.055 at marked-root ages of 6, 12 and 22 days. |
| E6 | https://doi.org/10.1038/s41396-019-0582-x; Methods, plant growth and destructive sampling | supports | Sidecars were harvested separately at marked-root ages of 3, 6, 12 and 22 days. These ages describe the marked roots at harvest. |
| E7 | https://doi.org/10.1038/s41396-019-0582-x; Fig. S4A, chart2 | supports | At root ages of 3 and 22 days, mean water content was 0.391 and 0.104 g water per g dry soil with detritus, and 0.361 and 0.108 without. Both treatments were driest at the final harvest. The comparison uses different microcosms at different times. |

## Limits And Additional Notes

- These results and the existing Hopland diversity graph come from the same biological experiment.
- The remaining sidecar soil was distinct from the root-adhering soil and the separate root-excluding bags sampled for biological measurements.
- The time series describes independent harvests at different marked-root ages. It cannot establish whether drying caused a diversity response.
- The later pH values are descriptive treatment differences. The paper identifies the first-harvest difference as significant.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T150350Z-hopland-sidecar-soil-carbon-ph-and-harvest-moisture
kind: record
repository: CultureBotAI/HabitatMech
title: Root detritus, soil pH and harvest moisture in Hopland oat microcosms
started_at: '2026-12-18T15:02:35.361032Z'
finished_at: '2026-12-18T15:03:50.535592Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the article methods and results and extracted both plotted
    series directly from the original Figure S4 chart data.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Root detritus increased measured carbon concentration and first-harvest pH
  in the remaining sidecar soil. At the last harvest, both amended and unamended soil
  had less water than at the three earlier harvests.
source:
  git_revision: 173a96962b2a4ffde8d189239c17d5b0a1f349f5
  state: git_commit
  inputs:
  - path: data/habitats/engineered/soil__5796ed83.yaml
    sha256: 4656bea1622c0696bcd2cfea4d56f29d645384ef613d997ab6348b721fed7588
    role: target
  - path: reviews/structured/20261217T041819Z-mayaguez-earthworm-microcosm-soil-aggregates/review.yaml
    sha256: e80a3794e5dd9482211e13238890a444a1da0b7a1a931af7f59ebf84da85ca22
    role: context
targets:
- target_id: habitatmech:GOLD.b1d707114a
  label: microcosm soil
  path: data/habitats/engineered/soil__5796ed83.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
scope:
  description: Physical and chemical measurements on soil remaining in oat microcosm
    sidecars after collection of biological samples.
  selection: This experiment used soil held in an artificial microcosm, as defined
    by the source record. Its existing Hopland graph concerns bacterial diversity
    in adhering rhizosphere material. This graph records different measurements in
    the same trial.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b1d707114a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/soil__5796ed83.yaml
  locator: Native identity and source attestation
  summary: This experiment used soil held in an artificial microcosm, as defined by
    the source record. Its existing Hopland graph concerns bacterial diversity in
    adhering rhizosphere material. This graph records different measurements in the
    same trial.
  snapshot_sha256: 4656bea1622c0696bcd2cfea4d56f29d645384ef613d997ab6348b721fed7588
  accessed_at: '2026-12-18T15:03:50.535592Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0582-x
  locator: Methods, experimental design and collection of soil for edaphic characterization
  summary: The oat microcosms contained loam collected at Hopland. The authors used
    the remaining sidecar soil for pH and water measurements after collecting material
    for the biological analyses. They measured total carbon on a subset.
  snapshot_sha256: 8316bde2ce9eafd97f971c846d430f155b6e59394477803769fe49fe2a1b820f
  accessed_at: '2026-12-18T15:03:50.535592Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0582-x
  locator: Methods, sidecar amendments and harvests
  summary: The sidecars received aged oat-root detritus or were left unamended. The
    experiment had three biological replicates per treatment and harvest.
  snapshot_sha256: 8316bde2ce9eafd97f971c846d430f155b6e59394477803769fe49fe2a1b820f
  accessed_at: '2026-12-18T15:03:50.535592Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0582-x
  locator: Results, Microcosm soil properties
  summary: Adding root detritus increased measured soil carbon from 2.0% to 2.8% in
    the analyzed subset. The comparison does not measure carbon mineralization.
  snapshot_sha256: 8316bde2ce9eafd97f971c846d430f155b6e59394477803769fe49fe2a1b820f
  accessed_at: '2026-12-18T15:03:50.535592Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0582-x
  locator: Fig. S4B, chart3 and main article Results
  summary: At the first harvest, the pH means were 5.318 with detritus and 5.182 without.
    The paper reports a significant difference of 0.14 pH units. The later differences
    in plotted means were 0.109, 0.045 and 0.055 at marked-root ages of 6, 12 and
    22 days.
  snapshot_sha256: 36463c09d55f7a3898c7e9f910e73a904d0811222d14b77487def35a5d4b1158
  accessed_at: '2026-12-18T15:03:50.535592Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0582-x
  locator: Methods, plant growth and destructive sampling
  summary: Sidecars were harvested separately at marked-root ages of 3, 6, 12 and
    22 days. These ages describe the marked roots at harvest.
  snapshot_sha256: 8316bde2ce9eafd97f971c846d430f155b6e59394477803769fe49fe2a1b820f
  accessed_at: '2026-12-18T15:03:50.535592Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0582-x
  locator: Fig. S4A, chart2
  summary: At root ages of 3 and 22 days, mean water content was 0.391 and 0.104 g
    water per g dry soil with detritus, and 0.361 and 0.108 without. Both treatments
    were driest at the final harvest. The comparison uses different microcosms at
    different times.
  snapshot_sha256: 36463c09d55f7a3898c7e9f910e73a904d0811222d14b77487def35a5d4b1158
  accessed_at: '2026-12-18T15:03:50.535592Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil__5796ed83.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hopland-sidecar-soil-carbon-ph-and-harvest-moisture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hopland-sidecar-soil-carbon-ph-and-harvest-moisture/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hopland-sidecar-soil-carbon-ph-and-harvest-moisture/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Root detritus, soil pH and harvest moisture in Hopland oat microcosms
  outcome: supported
  summary: The oat microcosms contained loam collected at Hopland. The authors used
    the remaining sidecar soil for pH and water measurements after collecting material
    for the biological analyses. They measured total carbon on a subset. The sidecars
    received aged oat-root detritus or were left unamended. The experiment had three
    biological replicates per treatment and harvest. Adding root detritus increased
    measured soil carbon from 2.0% to 2.8% in the analyzed subset. The comparison
    does not measure carbon mineralization. At the first harvest, the pH means were
    5.318 with detritus and 5.182 without. The paper reports a significant difference
    of 0.14 pH units. The later differences in plotted means were 0.109, 0.045 and
    0.055 at marked-root ages of 6, 12 and 22 days. Sidecars were harvested separately
    at marked-root ages of 3, 6, 12 and 22 days. These ages describe the marked roots
    at harvest. At root ages of 3 and 22 days, mean water content was 0.391 and 0.104
    g water per g dry soil with detritus, and 0.361 and 0.108 without. Both treatments
    were driest at the final harvest. The comparison uses different microcosms at
    different times.
  target_ids:
  - habitatmech:GOLD.b1d707114a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: hopland-sidecar-soil-carbon-ph-and-harvest-moisture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Hopland experiment measured carbon, pH and water in the remaining sidecar
    soil
  description: The oat microcosms contained loam collected at Hopland. The authors
    used the remaining sidecar soil for pH and water measurements after collecting
    material for the biological analyses. They measured total carbon on a subset.
    The sidecars received aged oat-root detritus or were left unamended. The experiment
    had three biological replicates per treatment and harvest. Adding root detritus
    increased measured soil carbon from 2.0% to 2.8% in the analyzed subset. The comparison
    does not measure carbon mineralization. At the first harvest, the pH means were
    5.318 with detritus and 5.182 without. The paper reports a significant difference
    of 0.14 pH units. The later differences in plotted means were 0.109, 0.045 and
    0.055 at marked-root ages of 6, 12 and 22 days. Sidecars were harvested separately
    at marked-root ages of 3, 6, 12 and 22 days. These ages describe the marked roots
    at harvest. At root ages of 3 and 22 days, mean water content was 0.391 and 0.104
    g water per g dry soil with detritus, and 0.361 and 0.108 without. Both treatments
    were driest at the final harvest. The comparison uses different microcosms at
    different times.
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
  target_ids:
  - habitatmech:GOLD.b1d707114a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the physical and chemical measurements in the remaining microcosm
    sidecar soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the sidecar soil sampling compartment and carbon subset.
  - Match the chart references to the Figure S4 caption and check treatment labels,
    means, units and harvest ages.
  - Preserve the three earlier graphs and their separate compartments and study designs.
  target_ids:
  - habitatmech:GOLD.b1d707114a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
limitations:
- These results and the existing Hopland diversity graph come from the same biological
  experiment.
- The remaining sidecar soil was distinct from the root-adhering soil and the separate
  root-excluding bags sampled for biological measurements.
- The time series describes independent harvests at different marked-root ages. It
  cannot establish whether drying caused a diversity response.
- The later pH values are descriptive treatment differences. The paper identifies
  the first-harvest difference as significant.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T041819Z-mayaguez-earthworm-microcosm-soil-aggregates
  relationship: follows_up
```
