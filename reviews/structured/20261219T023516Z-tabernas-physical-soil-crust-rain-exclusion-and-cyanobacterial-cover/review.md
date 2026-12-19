# Rain exclusion and cyanobacterial cover on physical soil crust in the Tabernas Desert

- Review: 20261219T023516Z-tabernas-physical-soil-crust-rain-exclusion-and-cyanobacterial-cover
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:34:16.097007Z
- Finished UTC: 2026-12-19T02:35:16.866631Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Cover on initially physical crust fell over three years in rain-excluded plots. Neither ambient nor watered plots had a significant within-arm change.

## Scope And Provenance

Field plots classified as physical crust at Tabernas, measured in 2018 and 2021.

Selection: GOLD specifies physical soil crust. The definition allows microbial colonization of a consolidated surface. The paper distinguishes physical crust from incipient cyanobacterial and later biocrusts.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1f13be1430b8f5dc9bc03e1db9fbae5d8d91ec86.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e7812ea290 | data/habitats/terrestrial/physical.yaml | generated | physical soil crust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e7812ea290 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e7812ea290 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e7812ea290 | The native validation passed. |

## Scientific And Domain Assessments

### Rain exclusion and cyanobacterial cover on physical soil crust in the Tabernas Desert

evidence: supported. Targets: habitatmech:GOLD.e7812ea290.

Rubio Gomez-Roso and colleagues studied plots classified as physical crust in the Tabernas Desert, Spain. Two areas supplied nine plots each. Within each area, three sets of plots received ambient rainfall, additional water that doubled rainfall, or a transparent roof that excluded rain. Each treatment had six plots for this crust type. In roofed physical-crust plots, estimated cyanobacterial cover fell from about 24% in 2018 to about 1% in 2021. Figure 1 marks the before-and-after comparison as significant (Bonferroni P &lt; 0.05). The authors estimated cover from the frequency of occupied cells on photographs, scoring 137 cells per plot ring. For physical-crust plots under ambient rainfall, estimated cyanobacterial cover was about 20% in 2018 and 16% in 2021. In the watered plots it was about 26% and 20%, respectively. Figure 1 gives means and 95% confidence intervals and marks neither within-treatment change as significant.

## Findings

### F1: The physical soil crust record lacks the measured response of cyanobacterial cover to rain exclusion

minor / open / confirmed; issue key: tabernas-physical-soil-crust-rain-exclusion-and-cyanobacterial-cover.

Rubio Gomez-Roso and colleagues studied plots classified as physical crust in the Tabernas Desert, Spain. Two areas supplied nine plots each. Within each area, three sets of plots received ambient rainfall, additional water that doubled rainfall, or a transparent roof that excluded rain. Each treatment had six plots for this crust type. In roofed physical-crust plots, estimated cyanobacterial cover fell from about 24% in 2018 to about 1% in 2021. Figure 1 marks the before-and-after comparison as significant (Bonferroni P &lt; 0.05). The authors estimated cover from the frequency of occupied cells on photographs, scoring 137 cells per plot ring. For physical-crust plots under ambient rainfall, estimated cyanobacterial cover was about 20% in 2018 and 16% in 2021. In the watered plots it was about 26% and 20%, respectively. Figure 1 gives means and 95% confidence intervals and marks neither within-treatment change as significant.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field comparison for physical-crust plots with the treatment and year contrasts shown in Figure 1.

- Read the paired means, significance marks and intervals from the physical-crust column of Figure 1.
- Preserve the four existing graphs and distinguish the treatment arms and crust types.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/physical.yaml; Native identity and source attestation | supports | GOLD specifies physical soil crust. The definition allows microbial colonization of a consolidated surface. The paper distinguishes physical crust from incipient cyanobacterial and later biocrusts. |
| E2 | https://doi.org/10.1017/dry.2025.5; Methods, Experimental design and Cover estimation, pp. 2–3. | supports | Rubio Gomez-Roso and colleagues studied plots classified as physical crust in the Tabernas Desert, Spain. Two areas supplied nine plots each. Within each area, three sets of plots received ambient rainfall, additional water that doubled rainfall, or a transparent roof that excluded rain. Each treatment had six plots for this crust type. |
| E3 | https://doi.org/10.1017/dry.2025.5; Results, Changes in cover, pp. 4–5. Figure 1, Physical column, cyanobacteria row, purple bars for rain exclusion. | supports | In roofed physical-crust plots, estimated cyanobacterial cover fell from about 24% in 2018 to about 1% in 2021. Figure 1 marks the before-and-after comparison as significant (Bonferroni P &lt; 0.05). The authors estimated cover from the frequency of occupied cells on photographs, scoring 137 cells per plot ring. |
| E4 | https://doi.org/10.1017/dry.2025.5; Figure 1, Physical column, cyanobacteria row, green ambient and orange watered bars. | supports | For physical-crust plots under ambient rainfall, estimated cyanobacterial cover was about 20% in 2018 and 16% in 2021. In the watered plots it was about 26% and 20%, respectively. Figure 1 gives means and 95% confidence intervals and marks neither within-treatment change as significant. |

## Limits And Additional Notes

- The published significance mark compares years within the rain-exclusion arm. It does not give a pairwise test among the three arms in 2021.
- Cover is photographic grid occupancy used as a proxy for surface area. It does not measure biomass, cell number or species identity. The selected results use only the plots classified as physical crust at the start.
- The roof excluded rainfall but allowed light and could retain condensation and humid air. Treatments were arranged in sets within two areas. The authors do not state that assignment was randomized.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T023516Z-tabernas-physical-soil-crust-rain-exclusion-and-cyanobacterial-cover
kind: record
repository: CultureBotAI/HabitatMech
title: Rain exclusion and cyanobacterial cover on physical soil crust in the Tabernas
  Desert
started_at: '2026-12-19T02:34:16.097007Z'
finished_at: '2026-12-19T02:35:16.866631Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the publisher PDF, colors and significance marks of
    the physical-crust panel, the Methods and the soil definition.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Cover on initially physical crust fell over three years in rain-excluded
  plots. Neither ambient nor watered plots had a significant within-arm change.
source:
  git_revision: 1f13be1430b8f5dc9bc03e1db9fbae5d8d91ec86
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/physical.yaml
    sha256: 17632513d0aeb516029d379c5c1321eb540b6f8a0ac3d563a2d6700d8a48ca3c
    role: target
  - path: reviews/structured/20261218T135616Z-ansai-rainfall-intensity-crust-density-and-sheet-flow/review.yaml
    sha256: 59ebd9935c4d446a9ee73751bb41ac7328eb64ad08095c3f9435e58d604962b8
    role: context
targets:
- target_id: habitatmech:GOLD.e7812ea290
  label: physical soil crust
  path: data/habitats/terrestrial/physical.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative study graph
scope:
  description: Field plots classified as physical crust at Tabernas, measured in 2018
    and 2021.
  selection: GOLD specifies physical soil crust. The definition allows microbial colonization
    of a consolidated surface. The paper distinguishes physical crust from incipient
    cyanobacterial and later biocrusts.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e7812ea290
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/physical.yaml
  locator: Native identity and source attestation
  summary: GOLD specifies physical soil crust. The definition allows microbial colonization
    of a consolidated surface. The paper distinguishes physical crust from incipient
    cyanobacterial and later biocrusts.
  snapshot_sha256: 17632513d0aeb516029d379c5c1321eb540b6f8a0ac3d563a2d6700d8a48ca3c
  accessed_at: '2026-12-19T02:35:16.866631Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1017/dry.2025.5
  locator: Methods, Experimental design and Cover estimation, pp. 2–3.
  summary: Rubio Gomez-Roso and colleagues studied plots classified as physical crust
    in the Tabernas Desert, Spain. Two areas supplied nine plots each. Within each
    area, three sets of plots received ambient rainfall, additional water that doubled
    rainfall, or a transparent roof that excluded rain. Each treatment had six plots
    for this crust type.
  snapshot_sha256: 405ecad6e1cfae7a2696d8559e149908fd0ddde475f3e0db19a5f8166f951f9c
  accessed_at: '2026-12-19T02:35:16.866631Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1017/dry.2025.5
  locator: Results, Changes in cover, pp. 4–5. Figure 1, Physical column, cyanobacteria
    row, purple bars for rain exclusion.
  summary: In roofed physical-crust plots, estimated cyanobacterial cover fell from
    about 24% in 2018 to about 1% in 2021. Figure 1 marks the before-and-after comparison
    as significant (Bonferroni P < 0.05). The authors estimated cover from the frequency
    of occupied cells on photographs, scoring 137 cells per plot ring.
  snapshot_sha256: 405ecad6e1cfae7a2696d8559e149908fd0ddde475f3e0db19a5f8166f951f9c
  accessed_at: '2026-12-19T02:35:16.866631Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1017/dry.2025.5
  locator: Figure 1, Physical column, cyanobacteria row, green ambient and orange
    watered bars.
  summary: For physical-crust plots under ambient rainfall, estimated cyanobacterial
    cover was about 20% in 2018 and 16% in 2021. In the watered plots it was about
    26% and 20%, respectively. Figure 1 gives means and 95% confidence intervals and
    marks neither within-treatment change as significant.
  snapshot_sha256: 405ecad6e1cfae7a2696d8559e149908fd0ddde475f3e0db19a5f8166f951f9c
  accessed_at: '2026-12-19T02:35:16.866631Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/physical.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/tabernas-physical-soil-crust-rain-exclusion-and-cyanobacterial-cover/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/tabernas-physical-soil-crust-rain-exclusion-and-cyanobacterial-cover/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/tabernas-physical-soil-crust-rain-exclusion-and-cyanobacterial-cover/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7812ea290
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rain exclusion and cyanobacterial cover on physical soil crust in the Tabernas
    Desert
  outcome: supported
  summary: Rubio Gomez-Roso and colleagues studied plots classified as physical crust
    in the Tabernas Desert, Spain. Two areas supplied nine plots each. Within each
    area, three sets of plots received ambient rainfall, additional water that doubled
    rainfall, or a transparent roof that excluded rain. Each treatment had six plots
    for this crust type. In roofed physical-crust plots, estimated cyanobacterial
    cover fell from about 24% in 2018 to about 1% in 2021. Figure 1 marks the before-and-after
    comparison as significant (Bonferroni P < 0.05). The authors estimated cover from
    the frequency of occupied cells on photographs, scoring 137 cells per plot ring.
    For physical-crust plots under ambient rainfall, estimated cyanobacterial cover
    was about 20% in 2018 and 16% in 2021. In the watered plots it was about 26% and
    20%, respectively. Figure 1 gives means and 95% confidence intervals and marks
    neither within-treatment change as significant.
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: tabernas-physical-soil-crust-rain-exclusion-and-cyanobacterial-cover
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The physical soil crust record lacks the measured response of cyanobacterial
    cover to rain exclusion
  description: Rubio Gomez-Roso and colleagues studied plots classified as physical
    crust in the Tabernas Desert, Spain. Two areas supplied nine plots each. Within
    each area, three sets of plots received ambient rainfall, additional water that
    doubled rainfall, or a transparent roof that excluded rain. Each treatment had
    six plots for this crust type. In roofed physical-crust plots, estimated cyanobacterial
    cover fell from about 24% in 2018 to about 1% in 2021. Figure 1 marks the before-and-after
    comparison as significant (Bonferroni P < 0.05). The authors estimated cover from
    the frequency of occupied cells on photographs, scoring 137 cells per plot ring.
    For physical-crust plots under ambient rainfall, estimated cyanobacterial cover
    was about 20% in 2018 and 16% in 2021. In the watered plots it was about 26% and
    20%, respectively. Figure 1 gives means and 95% confidence intervals and marks
    neither within-treatment change as significant.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.e7812ea290
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field comparison for physical-crust plots with the treatment
    and year contrasts shown in Figure 1.
  finding_ids:
  - F1
  acceptance_checks:
  - Read the paired means, significance marks and intervals from the physical-crust
    column of Figure 1.
  - Preserve the four existing graphs and distinguish the treatment arms and crust
    types.
  target_ids:
  - habitatmech:GOLD.e7812ea290
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative study graph
limitations:
- The published significance mark compares years within the rain-exclusion arm. It
  does not give a pairwise test among the three arms in 2021.
- Cover is photographic grid occupancy used as a proxy for surface area. It does not
  measure biomass, cell number or species identity. The selected results use only
  the plots classified as physical crust at the start.
- The roof excluded rainfall but allowed light and could retain condensation and humid
  air. Treatments were arranged in sets within two areas. The authors do not state
  that assignment was randomized.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T135616Z-ansai-rainfall-intensity-crust-density-and-sheet-flow
  relationship: The preceding study measured density and shallow flow at Ansai. The
    Tabernas study measures cyanobacterial cover.
```
