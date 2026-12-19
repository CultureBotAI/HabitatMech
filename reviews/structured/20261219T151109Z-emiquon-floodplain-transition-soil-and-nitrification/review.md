# Summer nitrogen transformation potentials in Emiquon floodplain transition soil

- Review: 20261219T151109Z-emiquon-floodplain-transition-soil-and-nitrification
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T15:09:24.109618Z
- Finished UTC: 2026-12-19T15:11:09.090076Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Emiquon Preserve, soil from the wet–dry transition had the highest mean potential nitrification along the sampled gradient in June, July and August 2009. In the same transition plots, mean potential denitrification declined by 94.2% from June to August.

## Scope And Provenance

Wet–dry transition soil at Emiquon Preserve, sampled across four transects during summer 2009.

Selection: The source paper identifies position B as a wet–dry transition on a restored floodplain. Its soil compartment matches the native transition-soil owner.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3c2304dc0d324dbd761b2f5fd0e66813596856e2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7465227149 | data/habitats/terrestrial/wetland_upland_transition.yaml | generated | wetland-upland transition soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7465227149 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7465227149 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7465227149 | The native validation passed. |

## Scientific And Domain Assessments

### Summer nitrogen transformation potentials in Emiquon floodplain transition soil

evidence: supported. Targets: habitatmech:GOLD.7465227149.

At Emiquon Preserve, soil from the wet–dry transition had the highest mean potential nitrification along the sampled gradient in June, July and August 2009. In the same transition plots, mean potential denitrification declined by 94.2% from June to August.

## Findings

### F1: Repeated sampling identifies the transition position with the highest mean potential nitrification

minor / open / confirmed; issue key: emiquon-floodplain-transition-soil-and-nitrification.

At Emiquon Preserve, soil from the wet–dry transition had the highest mean potential nitrification along the sampled gradient in June, July and August 2009. In the same transition plots, mean potential denitrification declined by 94.2% from June to August.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured moisture and laboratory nitrogen transformation potentials in the Emiquon transition soil.

- Check monthly means against the B column for Emiquon, preserving site, units and dispersion.
- Compute like-for-like assay ratios and keep successive dates, composite cores, and technical replicates separate.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wetland_upland_transition.yaml; Native identity and source attestation | supports | The source paper identifies position B as a wet–dry transition on a restored floodplain. Its soil compartment matches the native transition-soil owner. |
| E2 | https://iwrc.illinois.edu/wp-content/uploads/2020/01/Kent_2011.pdf; Site description, field sampling and Table 3B | supports | At Emiquon Preserve the team sampled four transects from upland to wetland. In June, July and August 2009 they composited six soil cores from the top 12 cm at each sampling position. Plot B was the wet–dry transition. |
| E3 | https://iwrc.illinois.edu/wp-content/uploads/2020/01/Kent_2011.pdf; Table 2B, Emiquon moisture, column B | supports | In the transition plots, mean gravimetric soil moisture was 24.63% in June, 26.10% in July and 24.01% in August. The respective standard deviations were 2.12, 3.14 and 2.62 percentage points. |
| E4 | https://doi.org/10.1086/685688; Methods, potential nitrification assay, and Figure 2B | supports | The nitrification assay measured nitrite accumulation in amended fresh soil. The authors averaged two test subsamples and used one frozen control for each composite. These are potential rates measured in the laboratory. |
| E5 | https://iwrc.illinois.edu/wp-content/uploads/2020/01/Kent_2011.pdf; Table 3B, nitrification; ratios of column B means to column D means | supports | Plot B had the highest mean potential nitrification of the four soil positions each month. Its mean was 6.29 times the plot D mean in June, 4.65 times in July and 5.38 times in August. These ratios compare the reported means. |
| E6 | https://iwrc.illinois.edu/wp-content/uploads/2020/01/Kent_2011.pdf; Sampling dates and Table 3B | supports | The same four transects were visited in June, July and August 2009. Comparisons over time represent successive field collections at this preserve. |
| E7 | https://iwrc.illinois.edu/wp-content/uploads/2020/01/Kent_2011.pdf; Table 3B, denitrification, column B, and the acetylene-inhibition assay | supports | Mean potential denitrification in the transition samples declined by 94.2% from June to August. The July mean lay between them. The monthly means measure laboratory potential on a common scale within the same plot position. |

## Limits And Additional Notes

- The four plot positions form an observational gradient. The assays measure potential activity in collected soil.
- The technical report and the publication describe the same Illinois observations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T151109Z-emiquon-floodplain-transition-soil-and-nitrification
kind: record
repository: CultureBotAI/HabitatMech
title: Summer nitrogen transformation potentials in Emiquon floodplain transition
  soil
started_at: '2026-12-19T15:09:24.109618Z'
finished_at: '2026-12-19T15:11:09.090076Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary Illinois Water Resources Center project report,
    independently transcribed Tables 2B–4B and cross-checked plot B, study design
    and the site-wide analysis against the peer-reviewed article.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Emiquon Preserve, soil from the wet–dry transition had the highest mean
  potential nitrification along the sampled gradient in June, July and August 2009.
  In the same transition plots, mean potential denitrification declined by 94.2% from
  June to August.
source:
  git_revision: 3c2304dc0d324dbd761b2f5fd0e66813596856e2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_upland_transition.yaml
    sha256: 8ada43426dc4a3ae2fe71fd4a36fcec85af9685e2632a7271c1a12aa6b19e3a9
    role: target
  - path: reviews/structured/20261216T170310Z-serc-ecotone-soil-salt-floods/review.yaml
    sha256: b8091ea3b4a526a15bad62b5628717382d39be075acf078380a306fb8c9319ca
    role: context
targets:
- target_id: habitatmech:GOLD.7465227149
  label: wetland-upland transition soil
  path: data/habitats/terrestrial/wetland_upland_transition.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Authoritative study graph
scope:
  description: Wet–dry transition soil at Emiquon Preserve, sampled across four transects
    during summer 2009.
  selection: The source paper identifies position B as a wet–dry transition on a restored
    floodplain. Its soil compartment matches the native transition-soil owner.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7465227149
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wetland_upland_transition.yaml
  locator: Native identity and source attestation
  summary: The source paper identifies position B as a wet–dry transition on a restored
    floodplain. Its soil compartment matches the native transition-soil owner.
  snapshot_sha256: 8ada43426dc4a3ae2fe71fd4a36fcec85af9685e2632a7271c1a12aa6b19e3a9
  accessed_at: '2026-12-19T15:11:09.090076Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://iwrc.illinois.edu/wp-content/uploads/2020/01/Kent_2011.pdf
  locator: Site description, field sampling and Table 3B
  summary: At Emiquon Preserve the team sampled four transects from upland to wetland.
    In June, July and August 2009 they composited six soil cores from the top 12 cm
    at each sampling position. Plot B was the wet–dry transition.
  snapshot_sha256: 8528d2dd2eb46c91a1675fa0e6bc4d3aaceaf2811bd1870e585feb22978af537
  accessed_at: '2026-12-19T15:11:09.090076Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://iwrc.illinois.edu/wp-content/uploads/2020/01/Kent_2011.pdf
  locator: Table 2B, Emiquon moisture, column B
  summary: In the transition plots, mean gravimetric soil moisture was 24.63% in June,
    26.10% in July and 24.01% in August. The respective standard deviations were 2.12,
    3.14 and 2.62 percentage points.
  snapshot_sha256: 8528d2dd2eb46c91a1675fa0e6bc4d3aaceaf2811bd1870e585feb22978af537
  accessed_at: '2026-12-19T15:11:09.090076Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1086/685688
  locator: Methods, potential nitrification assay, and Figure 2B
  summary: The nitrification assay measured nitrite accumulation in amended fresh
    soil. The authors averaged two test subsamples and used one frozen control for
    each composite. These are potential rates measured in the laboratory.
  snapshot_sha256: 2f223649f017fc3f2742e81020374248de455e0b4dc73f7373d4d82950e2fdc6
  accessed_at: '2026-12-19T15:11:09.090076Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://iwrc.illinois.edu/wp-content/uploads/2020/01/Kent_2011.pdf
  locator: Table 3B, nitrification; ratios of column B means to column D means
  summary: Plot B had the highest mean potential nitrification of the four soil positions
    each month. Its mean was 6.29 times the plot D mean in June, 4.65 times in July
    and 5.38 times in August. These ratios compare the reported means.
  snapshot_sha256: 8528d2dd2eb46c91a1675fa0e6bc4d3aaceaf2811bd1870e585feb22978af537
  accessed_at: '2026-12-19T15:11:09.090076Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://iwrc.illinois.edu/wp-content/uploads/2020/01/Kent_2011.pdf
  locator: Sampling dates and Table 3B
  summary: The same four transects were visited in June, July and August 2009. Comparisons
    over time represent successive field collections at this preserve.
  snapshot_sha256: 8528d2dd2eb46c91a1675fa0e6bc4d3aaceaf2811bd1870e585feb22978af537
  accessed_at: '2026-12-19T15:11:09.090076Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://iwrc.illinois.edu/wp-content/uploads/2020/01/Kent_2011.pdf
  locator: Table 3B, denitrification, column B, and the acetylene-inhibition assay
  summary: Mean potential denitrification in the transition samples declined by 94.2%
    from June to August. The July mean lay between them. The monthly means measure
    laboratory potential on a common scale within the same plot position.
  snapshot_sha256: 8528d2dd2eb46c91a1675fa0e6bc4d3aaceaf2811bd1870e585feb22978af537
  accessed_at: '2026-12-19T15:11:09.090076Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_upland_transition.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/emiquon-floodplain-transition-soil-and-nitrification/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/emiquon-floodplain-transition-soil-and-nitrification/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/emiquon-floodplain-transition-soil-and-nitrification/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Summer nitrogen transformation potentials in Emiquon floodplain transition
    soil
  outcome: supported
  summary: At Emiquon Preserve, soil from the wet–dry transition had the highest mean
    potential nitrification along the sampled gradient in June, July and August 2009.
    In the same transition plots, mean potential denitrification declined by 94.2%
    from June to August.
  target_ids:
  - habitatmech:GOLD.7465227149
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
  issue_key: emiquon-floodplain-transition-soil-and-nitrification
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Repeated sampling identifies the transition position with the highest mean
    potential nitrification
  description: At Emiquon Preserve, soil from the wet–dry transition had the highest
    mean potential nitrification along the sampled gradient in June, July and August
    2009. In the same transition plots, mean potential denitrification declined by
    94.2% from June to August.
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
  - habitatmech:GOLD.7465227149
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured moisture and laboratory nitrogen transformation potentials
    in the Emiquon transition soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Check monthly means against the B column for Emiquon, preserving site, units and
    dispersion.
  - Compute like-for-like assay ratios and keep successive dates, composite cores,
    and technical replicates separate.
  target_ids:
  - habitatmech:GOLD.7465227149
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Authoritative study graph
limitations:
- The four plot positions form an observational gradient. The assays measure potential
  activity in collected soil.
- The technical report and the publication describe the same Illinois observations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T170310Z-serc-ecotone-soil-salt-floods
  relationship: This is a freshwater floodplain site. The preceding Maryland study
    measured exchangeable sodium after brackish flooding.
```
