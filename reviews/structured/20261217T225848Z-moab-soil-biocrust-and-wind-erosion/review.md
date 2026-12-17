# Disturbance lowered the wind threshold for movement of grains on Moab soil biocrusts

- Review: 20261217T225848Z-moab-soil-biocrust-and-wind-erosion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:56:31.587737Z
- Finished UTC: 2026-12-17T22:58:48.855112Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In July 1995, disturbance lowered the threshold friction velocity for grain movement on dry biological crusts near Moab. Intact crusts with greater surface development also required higher friction velocities to move loose grains or detach crust fragments. The most developed crusts remained intact at the maximum tested friction velocity.

## Scope And Provenance

Test the resistance of dry biological soil crusts to wind-driven loss of grains and fragments in southeastern Utah.

Selection: The two native GOLD paths each carry one organism occurrence. The accession under the Biocrust path is described as a Svalbard biocrust sample. The publication for the Biological path places its specimen in soil on weathering dolomite crust, without establishing a photosynthetic surface assemblage. The Moab study independently identifies and tests biological crusts growing on sandy loam.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 483c0ed25b656d3670eea115fa350ef63f12480b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000910 | data/habitats/terrestrial/soil_biocrust.yaml | generated | soil biocrust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000910 | The native validation passed. |
| overlay | passed | True | ENVO:01000910 | The native validation passed. |
| strict | passed | True | ENVO:01000910 | The native validation passed. |

## Scientific And Domain Assessments

### Disturbance lowered the wind threshold for movement of grains on Moab soil biocrusts

evidence: supported. Targets: ENVO:01000910.

At a dry Rizzo sandy loam site about 16 km south of Moab, Utah, investigators tested two sites per crust class within a 300 m circle in July 1995. They distinguished flat, moderately bumpy and strongly developed crusts from bare sand by surface morphology and cover. The recovery ages assigned to the classes were estimates. The authors recorded wind profiles over each selected surface before disturbance and again over the same area after a single foot passage or one or two vehicle passages. The 196 wind profiles cover the entire study. The mean threshold friction velocities for surface grains were 16 cm/s on bare sand and 46, 87 and 376 cm/s for intact crust classes 1, 2 and 3, respectively. The authors fitted the wind profiles recorded when sustained grain movement was observed. Figure 2 shows standard errors. In class 3, a single foot passage lowered the grain-movement threshold by 73% from the intact value. One vehicle passage lowered it by 85% and two vehicle passages by 92%. Each disturbed group differed from its class control (P &lt; 0.05). Within class 3, the two-pass vehicle treatment differed from both single-pass treatments, which did not differ from each other. Intact class 1 and class 2 crusts lost fragments at 88 and 148 cm/s, respectively. No fragment broke away from the class 3 crust at the instrument limit of 573 cm/s, leaving the threshold above that value.

## Findings

### F1: Utah field measurements distinguish wind erosion of loose grains from breakage of soil biocrust

minor / open / confirmed; issue key: moab-soil-biocrust-and-wind-erosion.

At a dry Rizzo sandy loam site about 16 km south of Moab, Utah, investigators tested two sites per crust class within a 300 m circle in July 1995. They distinguished flat, moderately bumpy and strongly developed crusts from bare sand by surface morphology and cover. The recovery ages assigned to the classes were estimates. The authors recorded wind profiles over each selected surface before disturbance and again over the same area after a single foot passage or one or two vehicle passages. The 196 wind profiles cover the entire study. The mean threshold friction velocities for surface grains were 16 cm/s on bare sand and 46, 87 and 376 cm/s for intact crust classes 1, 2 and 3, respectively. The authors fitted the wind profiles recorded when sustained grain movement was observed. Figure 2 shows standard errors. In class 3, a single foot passage lowered the grain-movement threshold by 73% from the intact value. One vehicle passage lowered it by 85% and two vehicle passages by 92%. Each disturbed group differed from its class control (P &lt; 0.05). Within class 3, the two-pass vehicle treatment differed from both single-pass treatments, which did not differ from each other. Intact class 1 and class 2 crusts lost fragments at 88 and 148 cm/s, respectively. No fragment broke away from the class 3 crust at the instrument limit of 573 cm/s, leaving the threshold above that value.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field comparisons of grain movement and fragment breakage on intact and disturbed soil biocrusts.

- Verify the distinction between observed grain movement, crust-fragment breakage and fitted threshold friction velocity.
- Check the disturbance contrasts, site replication and the class 3 lower bound against the original measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_biocrust.yaml; Native identity and source attestation | supports | The two native GOLD paths each carry one organism occurrence. The accession under the Biocrust path is described as a Svalbard biocrust sample. The publication for the Biological path places its specimen in soil on weathering dolomite crust, without establishing a photosynthetic surface assemblage. The Moab study independently identifies and tests biological crusts growing on sandy loam. |
| E2 | https://pubs.usgs.gov/publication/70194228; Methods, p. 356, and Table I | supports | At a dry Rizzo sandy loam site about 16 km south of Moab, Utah, investigators tested two sites per crust class within a 300 m circle in July 1995. They distinguished flat, moderately bumpy and strongly developed crusts from bare sand by surface morphology and cover. The recovery ages assigned to the classes were estimates. |
| E3 | https://pubs.usgs.gov/publication/70194228; Methods, pp. 356–358 | supports | The authors recorded wind profiles over each selected surface before disturbance and again over the same area after a single foot passage or one or two vehicle passages. The 196 wind profiles cover the entire study. |
| E4 | https://pubs.usgs.gov/publication/70194228; Abstract, field wind-profile methods, Fig. 2 and Results, pp. 355–359 | supports | The mean threshold friction velocities for surface grains were 16 cm/s on bare sand and 46, 87 and 376 cm/s for intact crust classes 1, 2 and 3, respectively. The authors fitted the wind profiles recorded when sustained grain movement was observed. Figure 2 shows standard errors. |
| E5 | https://pubs.usgs.gov/publication/70194228; Fig. 2 and Results, pp. 358–359 | supports | In class 3, a single foot passage lowered the grain-movement threshold by 73% from the intact value. One vehicle passage lowered it by 85% and two vehicle passages by 92%. Each disturbed group differed from its class control (P &lt; 0.05). Within class 3, the two-pass vehicle treatment differed from both single-pass treatments, which did not differ from each other. |
| E6 | https://pubs.usgs.gov/publication/70194228; Fig. 3 and surface integrity Results, pp. 358–359 | supports | Intact class 1 and class 2 crusts lost fragments at 88 and 148 cm/s, respectively. No fragment broke away from the class 3 crust at the instrument limit of 573 cm/s, leaving the threshold above that value. |

## Limits And Additional Notes

- The authors tested two sites per crust class in one area under dry conditions. Surface development was observed and recovery time inferred. The imposed disturbance comparisons used the same surface before and after passage.
- Threshold friction velocities were fitted from wind profiles at observed movement. The study did not measure sediment mass exported by natural winds. A maximum tested velocity with no breakage provides a lower bound for the class 3 fragment threshold.
- The Utah soil is an independent geographic example. Its crust classes, estimated recovery times and response magnitudes were not measured in either frozen GOLD occurrence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T225848Z-moab-soil-biocrust-and-wind-erosion
kind: record
repository: CultureBotAI/HabitatMech
title: Disturbance lowered the wind threshold for movement of grains on Moab soil
  biocrusts
started_at: '2026-12-17T22:56:31.587737Z'
finished_at: '2026-12-17T22:58:48.855112Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked field materials, individual
    grain and crust-fragment thresholds, the site design and the class-specific disturbance
    percentages against the original paper.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In July 1995, disturbance lowered the threshold friction velocity for grain
  movement on dry biological crusts near Moab. Intact crusts with greater surface
  development also required higher friction velocities to move loose grains or detach
  crust fragments. The most developed crusts remained intact at the maximum tested
  friction velocity.
source:
  git_revision: 483c0ed25b656d3670eea115fa350ef63f12480b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil_biocrust.yaml
    sha256: 674f2d0c76357a234ee02ead7a7698043b6ef8981dd7a9bb3c06e39427d10933
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T024646Z-canyonlands-soil-biocrust-runoff-and-erosion/review.yaml
    sha256: 950234090a86d9238342cebcfb42412003f3a12318ec04a5fbb6c184eda005e5
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:01000910
  label: soil biocrust
  path: data/habitats/terrestrial/soil_biocrust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
scope:
  description: Test the resistance of dry biological soil crusts to wind-driven loss
    of grains and fragments in southeastern Utah.
  selection: The two native GOLD paths each carry one organism occurrence. The accession
    under the Biocrust path is described as a Svalbard biocrust sample. The publication
    for the Biological path places its specimen in soil on weathering dolomite crust,
    without establishing a photosynthetic surface assemblage. The Moab study independently
    identifies and tests biological crusts growing on sandy loam.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000910
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_biocrust.yaml
  locator: Native identity and source attestation
  summary: The two native GOLD paths each carry one organism occurrence. The accession
    under the Biocrust path is described as a Svalbard biocrust sample. The publication
    for the Biological path places its specimen in soil on weathering dolomite crust,
    without establishing a photosynthetic surface assemblage. The Moab study independently
    identifies and tests biological crusts growing on sandy loam.
  snapshot_sha256: 674f2d0c76357a234ee02ead7a7698043b6ef8981dd7a9bb3c06e39427d10933
  accessed_at: '2026-12-17T22:58:48.855112Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://pubs.usgs.gov/publication/70194228
  locator: Methods, p. 356, and Table I
  summary: At a dry Rizzo sandy loam site about 16 km south of Moab, Utah, investigators
    tested two sites per crust class within a 300 m circle in July 1995. They distinguished
    flat, moderately bumpy and strongly developed crusts from bare sand by surface
    morphology and cover. The recovery ages assigned to the classes were estimates.
  snapshot_sha256: 6297241ba32273b0bcc3caa27f3ab5c9200c7e4c88cc002dbd64bbf478282ef1
  accessed_at: '2026-12-17T22:58:48.855112Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://pubs.usgs.gov/publication/70194228
  locator: Methods, pp. 356–358
  summary: The authors recorded wind profiles over each selected surface before disturbance
    and again over the same area after a single foot passage or one or two vehicle
    passages. The 196 wind profiles cover the entire study.
  snapshot_sha256: 6297241ba32273b0bcc3caa27f3ab5c9200c7e4c88cc002dbd64bbf478282ef1
  accessed_at: '2026-12-17T22:58:48.855112Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://pubs.usgs.gov/publication/70194228
  locator: Abstract, field wind-profile methods, Fig. 2 and Results, pp. 355–359
  summary: The mean threshold friction velocities for surface grains were 16 cm/s
    on bare sand and 46, 87 and 376 cm/s for intact crust classes 1, 2 and 3, respectively.
    The authors fitted the wind profiles recorded when sustained grain movement was
    observed. Figure 2 shows standard errors.
  snapshot_sha256: 6297241ba32273b0bcc3caa27f3ab5c9200c7e4c88cc002dbd64bbf478282ef1
  accessed_at: '2026-12-17T22:58:48.855112Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://pubs.usgs.gov/publication/70194228
  locator: Fig. 2 and Results, pp. 358–359
  summary: In class 3, a single foot passage lowered the grain-movement threshold
    by 73% from the intact value. One vehicle passage lowered it by 85% and two vehicle
    passages by 92%. Each disturbed group differed from its class control (P < 0.05).
    Within class 3, the two-pass vehicle treatment differed from both single-pass
    treatments, which did not differ from each other.
  snapshot_sha256: 6297241ba32273b0bcc3caa27f3ab5c9200c7e4c88cc002dbd64bbf478282ef1
  accessed_at: '2026-12-17T22:58:48.855112Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://pubs.usgs.gov/publication/70194228
  locator: Fig. 3 and surface integrity Results, pp. 358–359
  summary: Intact class 1 and class 2 crusts lost fragments at 88 and 148 cm/s, respectively.
    No fragment broke away from the class 3 crust at the instrument limit of 573 cm/s,
    leaving the threshold above that value.
  snapshot_sha256: 6297241ba32273b0bcc3caa27f3ab5c9200c7e4c88cc002dbd64bbf478282ef1
  accessed_at: '2026-12-17T22:58:48.855112Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil_biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/moab-soil-biocrust-and-wind-erosion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/moab-soil-biocrust-and-wind-erosion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/moab-soil-biocrust-and-wind-erosion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Disturbance lowered the wind threshold for movement of grains on Moab soil
    biocrusts
  outcome: supported
  summary: At a dry Rizzo sandy loam site about 16 km south of Moab, Utah, investigators
    tested two sites per crust class within a 300 m circle in July 1995. They distinguished
    flat, moderately bumpy and strongly developed crusts from bare sand by surface
    morphology and cover. The recovery ages assigned to the classes were estimates.
    The authors recorded wind profiles over each selected surface before disturbance
    and again over the same area after a single foot passage or one or two vehicle
    passages. The 196 wind profiles cover the entire study. The mean threshold friction
    velocities for surface grains were 16 cm/s on bare sand and 46, 87 and 376 cm/s
    for intact crust classes 1, 2 and 3, respectively. The authors fitted the wind
    profiles recorded when sustained grain movement was observed. Figure 2 shows standard
    errors. In class 3, a single foot passage lowered the grain-movement threshold
    by 73% from the intact value. One vehicle passage lowered it by 85% and two vehicle
    passages by 92%. Each disturbed group differed from its class control (P < 0.05).
    Within class 3, the two-pass vehicle treatment differed from both single-pass
    treatments, which did not differ from each other. Intact class 1 and class 2 crusts
    lost fragments at 88 and 148 cm/s, respectively. No fragment broke away from the
    class 3 crust at the instrument limit of 573 cm/s, leaving the threshold above
    that value.
  target_ids:
  - ENVO:01000910
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: moab-soil-biocrust-and-wind-erosion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Utah field measurements distinguish wind erosion of loose grains from breakage
    of soil biocrust
  description: At a dry Rizzo sandy loam site about 16 km south of Moab, Utah, investigators
    tested two sites per crust class within a 300 m circle in July 1995. They distinguished
    flat, moderately bumpy and strongly developed crusts from bare sand by surface
    morphology and cover. The recovery ages assigned to the classes were estimates.
    The authors recorded wind profiles over each selected surface before disturbance
    and again over the same area after a single foot passage or one or two vehicle
    passages. The 196 wind profiles cover the entire study. The mean threshold friction
    velocities for surface grains were 16 cm/s on bare sand and 46, 87 and 376 cm/s
    for intact crust classes 1, 2 and 3, respectively. The authors fitted the wind
    profiles recorded when sustained grain movement was observed. Figure 2 shows standard
    errors. In class 3, a single foot passage lowered the grain-movement threshold
    by 73% from the intact value. One vehicle passage lowered it by 85% and two vehicle
    passages by 92%. Each disturbed group differed from its class control (P < 0.05).
    Within class 3, the two-pass vehicle treatment differed from both single-pass
    treatments, which did not differ from each other. Intact class 1 and class 2 crusts
    lost fragments at 88 and 148 cm/s, respectively. No fragment broke away from the
    class 3 crust at the instrument limit of 573 cm/s, leaving the threshold above
    that value.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field comparisons of grain movement and fragment breakage on
    intact and disturbed soil biocrusts.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the distinction between observed grain movement, crust-fragment breakage
    and fitted threshold friction velocity.
  - Check the disturbance contrasts, site replication and the class 3 lower bound
    against the original measurements.
  target_ids:
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
limitations:
- The authors tested two sites per crust class in one area under dry conditions. Surface
  development was observed and recovery time inferred. The imposed disturbance comparisons
  used the same surface before and after passage.
- Threshold friction velocities were fitted from wind profiles at observed movement.
  The study did not measure sediment mass exported by natural winds. A maximum tested
  velocity with no breakage provides a lower bound for the class 3 fragment threshold.
- The Utah soil is an independent geographic example. Its crust classes, estimated
  recovery times and response magnitudes were not measured in either frozen GOLD occurrence.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T024646Z-canyonlands-soil-biocrust-runoff-and-erosion
  relationship: follows_up
```
