# Oxygen penetration beside natural and artificial burrows in Virginia intertidal marsh soil

- Review: 20261216T130738Z-phillips-creek-intertidal-soil-oxygen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:06:03.423611Z
- Finished UTC: 2026-12-16T13:07:38.685119Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In two poorly drained Virginia salt marshes at low tide, oxygen penetrated deepest at the sampled position closest to burrows. At 2 mm horizontally, mean penetration was 2.5 mm beside natural burrows, 3.3 mm beside artificial burrows and 2.0 mm at reference positions.

## Scope And Provenance

Michaels and Zieman measured oxygen profiles at low tide in cordgrass marsh soil at Lower Phillips Creek and the Machipongo River, Virginia. Each location experienced two tides per day. The combined comparison covered 13 natural fiddler crab burrows, six artificial burrows and six undisturbed reference locations at the two mainland sites.

Selection: The native GOLD record describes soil between high and low tide. The researchers measured the rooted surface of vegetated marshes during tidal exposure. The 50 GOLD organism assertions establish the habitat context independently of the burrow study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.38f7a3c934 | data/habitats/terrestrial/intertidal_zone__37facab6.yaml | generated | intertidal zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.38f7a3c934 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.38f7a3c934 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.38f7a3c934 | The native validation passed. |

## Scientific And Domain Assessments

### Vertical oxygen penetration at burrow margins in intertidal salt-marsh soil

evidence: supported. Targets: habitatmech:GOLD.38f7a3c934.

Michaels and Zieman measured oxygen profiles at low tide in cordgrass marsh soil at Lower Phillips Creek and the Machipongo River, Virginia. Each location experienced two tides per day. The combined comparison covered 13 natural fiddler crab burrows, six artificial burrows and six undisturbed reference locations at the two mainland sites. The authors measured vertical oxygen profiles 2, 4, 6, 8 and 10 mm horizontally from the burrow wall or an equivalent point in the controls. Maximum penetration depth was the vertical distance below the surface at which oxygen first reached zero. At 2 mm from natural burrow walls, oxygen reached a mean depth of 2.5 mm, compared with 2.0 mm at equivalent positions without burrows (SE 0.2 mm for each). Within the natural-burrow profiles oxygen penetrated deeper at 2 mm than at the four greater distances (P &lt; 0.0001). At a horizontal distance of 2 mm, mean oxygen penetration was 3.3 mm beside artificial burrows and 2.0 mm at the unburrowed reference positions (SE 0.2 mm for each, pairwise P = 0.0005). The published pairwise significance at 2 mm applies to artificial burrows compared with controls. The 0.5 mm difference between natural burrows and controls is descriptive.

## Findings

### F1: Field microprofiles identify the magnitude and spatial extent of burrow-associated oxygen penetration

minor / open / confirmed; issue key: phillips-creek-intertidal-soil-oxygen.

Michaels and Zieman measured oxygen profiles at low tide in cordgrass marsh soil at Lower Phillips Creek and the Machipongo River, Virginia. Each location experienced two tides per day. The combined comparison covered 13 natural fiddler crab burrows, six artificial burrows and six undisturbed reference locations at the two mainland sites. The authors measured vertical oxygen profiles 2, 4, 6, 8 and 10 mm horizontally from the burrow wall or an equivalent point in the controls. Maximum penetration depth was the vertical distance below the surface at which oxygen first reached zero. At 2 mm from natural burrow walls, oxygen reached a mean depth of 2.5 mm, compared with 2.0 mm at equivalent positions without burrows (SE 0.2 mm for each). Within the natural-burrow profiles oxygen penetrated deeper at 2 mm than at the four greater distances (P &lt; 0.0001). At a horizontal distance of 2 mm, mean oxygen penetration was 3.3 mm beside artificial burrows and 2.0 mm at the unburrowed reference positions (SE 0.2 mm for each, pairwise P = 0.0005). The published pairwise significance at 2 mm applies to artificial burrows compared with controls. The 0.5 mm difference between natural burrows and controls is descriptive.

## Recommended Actions And Acceptance Checks

### ACT1

Add the low-tide oxygen measurements with separate natural and artificial burrow comparisons.

- Verify that the two mainland marsh sites were tidally exposed, that 25 locations contributed to the site comparison, and that Hog Island had a separate analysis.
- Distinguish horizontal distance from vertical penetration and check the specific pairwise tests against Figures 9–10 and dissertation Table 2.5.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/intertidal_zone__37facab6.yaml; Native identity and source attestation | supports | The native GOLD record describes soil between high and low tide. The researchers measured the rooted surface of vegetated marshes during tidal exposure. The 50 GOLD organism assertions establish the habitat context independently of the burrow study. |
| E2 | https://doi.org/10.1016/j.jembe.2013.06.020; Published article, section 3.4 and Figures 9–10. Local snapshot is an extract of the journal article. | supports | At 2 mm from natural burrow walls, oxygen reached a mean depth of 2.5 mm, compared with 2.0 mm at equivalent positions without burrows (SE 0.2 mm for each). Within the natural-burrow profiles oxygen penetrated deeper at 2 mm than at the four greater distances (P &lt; 0.0001). At a horizontal distance of 2 mm, mean oxygen penetration was 3.3 mm beside artificial burrows and 2.0 mm at the unburrowed reference positions (SE 0.2 mm for each, pairwise P = 0.0005). |
| E3 | https://doi.org/10.1016/j.jembe.2013.06.020; Published article, sections 2.1–2.2, field sites and experimental design. Local snapshot is an extract of the journal article. | supports | Michaels and Zieman measured oxygen profiles at low tide in cordgrass marsh soil at Lower Phillips Creek and the Machipongo River, Virginia. Each location experienced two tides per day. The combined comparison covered 13 natural fiddler crab burrows, six artificial burrows and six undisturbed reference locations at the two mainland sites. The authors measured vertical oxygen profiles 2, 4, 6, 8 and 10 mm horizontally from the burrow wall or an equivalent point in the controls. Maximum penetration depth was the vertical distance below the surface at which oxygen first reached zero. |
| E4 | https://www.vcrlter.virginia.edu/thesis/Michaels_PhD_2012.pdf; Michaels (2012), Chapter 2, field sites and Table 2.5. The dissertation reports the same measurements. | supports | Michaels and Zieman measured oxygen profiles at low tide in cordgrass marsh soil at Lower Phillips Creek and the Machipongo River, Virginia. Each location experienced two tides per day. The combined comparison covered 13 natural fiddler crab burrows, six artificial burrows and six undisturbed reference locations at the two mainland sites. At 2 mm from natural burrow walls, oxygen reached a mean depth of 2.5 mm, compared with 2.0 mm at equivalent positions without burrows (SE 0.2 mm for each). Within the natural-burrow profiles oxygen penetrated deeper at 2 mm than at the four greater distances (P &lt; 0.0001). At a horizontal distance of 2 mm, mean oxygen penetration was 3.3 mm beside artificial burrows and 2.0 mm at the unburrowed reference positions (SE 0.2 mm for each, pairwise P = 0.0005). |

## Limits And Additional Notes

- The published pairwise significance at 2 mm applies to artificial burrows compared with controls. The 0.5 mm difference between natural burrows and controls is descriptive.
- Distances are measured from the burrow wall along the soil surface. Penetration depths are vertical. The sampled mainland marsh soils were poorly drained. The sandier Hog Island profiles were analyzed separately.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T130738Z-phillips-creek-intertidal-soil-oxygen
kind: record
repository: CultureBotAI/HabitatMech
title: Oxygen penetration beside natural and artificial burrows in Virginia intertidal
  marsh soil
started_at: '2026-12-16T13:06:03.423611Z'
finished_at: '2026-12-16T13:07:38.685119Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the published methods and results, Figures 9–10 and
    the numerical values independently against Chapter 2 of Michaels’s dissertation.
    The dissertation and journal article report the same experiment.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In two poorly drained Virginia salt marshes at low tide, oxygen penetrated
  deepest at the sampled position closest to burrows. At 2 mm horizontally, mean penetration
  was 2.5 mm beside natural burrows, 3.3 mm beside artificial burrows and 2.0 mm at
  reference positions.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/intertidal_zone__37facab6.yaml
    sha256: ecce0aedbe864582ea5366c7f582d6bf2c4f051afae100c677abfb02ac0f0db5
    role: target
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.38f7a3c934
  label: intertidal zone soil
  path: data/habitats/terrestrial/intertidal_zone__37facab6.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Authoritative study graph
scope:
  description: Michaels and Zieman measured oxygen profiles at low tide in cordgrass
    marsh soil at Lower Phillips Creek and the Machipongo River, Virginia. Each location
    experienced two tides per day. The combined comparison covered 13 natural fiddler
    crab burrows, six artificial burrows and six undisturbed reference locations at
    the two mainland sites.
  selection: The native GOLD record describes soil between high and low tide. The
    researchers measured the rooted surface of vegetated marshes during tidal exposure.
    The 50 GOLD organism assertions establish the habitat context independently of
    the burrow study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.38f7a3c934
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/intertidal_zone__37facab6.yaml
  locator: Native identity and source attestation
  summary: The native GOLD record describes soil between high and low tide. The researchers
    measured the rooted surface of vegetated marshes during tidal exposure. The 50
    GOLD organism assertions establish the habitat context independently of the burrow
    study.
  snapshot_sha256: ecce0aedbe864582ea5366c7f582d6bf2c4f051afae100c677abfb02ac0f0db5
  accessed_at: '2026-12-16T13:07:38.685119Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.jembe.2013.06.020
  locator: Published article, section 3.4 and Figures 9–10. Local snapshot is an extract
    of the journal article.
  summary: At 2 mm from natural burrow walls, oxygen reached a mean depth of 2.5 mm,
    compared with 2.0 mm at equivalent positions without burrows (SE 0.2 mm for each).
    Within the natural-burrow profiles oxygen penetrated deeper at 2 mm than at the
    four greater distances (P < 0.0001). At a horizontal distance of 2 mm, mean oxygen
    penetration was 3.3 mm beside artificial burrows and 2.0 mm at the unburrowed
    reference positions (SE 0.2 mm for each, pairwise P = 0.0005).
  snapshot_sha256: 497b5c1fb01cc21ed7d878e6296220ca8bdb496ca1a393300b8b46a29e30ca81
  accessed_at: '2026-12-16T13:07:38.685119Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.jembe.2013.06.020
  locator: Published article, sections 2.1–2.2, field sites and experimental design.
    Local snapshot is an extract of the journal article.
  summary: Michaels and Zieman measured oxygen profiles at low tide in cordgrass marsh
    soil at Lower Phillips Creek and the Machipongo River, Virginia. Each location
    experienced two tides per day. The combined comparison covered 13 natural fiddler
    crab burrows, six artificial burrows and six undisturbed reference locations at
    the two mainland sites. The authors measured vertical oxygen profiles 2, 4, 6,
    8 and 10 mm horizontally from the burrow wall or an equivalent point in the controls.
    Maximum penetration depth was the vertical distance below the surface at which
    oxygen first reached zero.
  snapshot_sha256: def8a2fb5222ab48e6d0c9aabf1b84a6979fdf12843e131c780740eec67c16ae
  accessed_at: '2026-12-16T13:07:38.685119Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.vcrlter.virginia.edu/thesis/Michaels_PhD_2012.pdf
  locator: Michaels (2012), Chapter 2, field sites and Table 2.5. The dissertation
    reports the same measurements.
  summary: Michaels and Zieman measured oxygen profiles at low tide in cordgrass marsh
    soil at Lower Phillips Creek and the Machipongo River, Virginia. Each location
    experienced two tides per day. The combined comparison covered 13 natural fiddler
    crab burrows, six artificial burrows and six undisturbed reference locations at
    the two mainland sites. At 2 mm from natural burrow walls, oxygen reached a mean
    depth of 2.5 mm, compared with 2.0 mm at equivalent positions without burrows
    (SE 0.2 mm for each). Within the natural-burrow profiles oxygen penetrated deeper
    at 2 mm than at the four greater distances (P < 0.0001). At a horizontal distance
    of 2 mm, mean oxygen penetration was 3.3 mm beside artificial burrows and 2.0
    mm at the unburrowed reference positions (SE 0.2 mm for each, pairwise P = 0.0005).
  snapshot_sha256: f06688f11d8e899b2f318dc1923b9b8347f44cc7da93e70d290de4342f9e7a6d
  accessed_at: '2026-12-16T13:07:38.685119Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/intertidal_zone__37facab6.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/phillips-creek-intertidal-soil-oxygen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/phillips-creek-intertidal-soil-oxygen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/phillips-creek-intertidal-soil-oxygen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Vertical oxygen penetration at burrow margins in intertidal salt-marsh soil
  outcome: supported
  summary: Michaels and Zieman measured oxygen profiles at low tide in cordgrass marsh
    soil at Lower Phillips Creek and the Machipongo River, Virginia. Each location
    experienced two tides per day. The combined comparison covered 13 natural fiddler
    crab burrows, six artificial burrows and six undisturbed reference locations at
    the two mainland sites. The authors measured vertical oxygen profiles 2, 4, 6,
    8 and 10 mm horizontally from the burrow wall or an equivalent point in the controls.
    Maximum penetration depth was the vertical distance below the surface at which
    oxygen first reached zero. At 2 mm from natural burrow walls, oxygen reached a
    mean depth of 2.5 mm, compared with 2.0 mm at equivalent positions without burrows
    (SE 0.2 mm for each). Within the natural-burrow profiles oxygen penetrated deeper
    at 2 mm than at the four greater distances (P < 0.0001). At a horizontal distance
    of 2 mm, mean oxygen penetration was 3.3 mm beside artificial burrows and 2.0
    mm at the unburrowed reference positions (SE 0.2 mm for each, pairwise P = 0.0005).
    The published pairwise significance at 2 mm applies to artificial burrows compared
    with controls. The 0.5 mm difference between natural burrows and controls is descriptive.
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: phillips-creek-intertidal-soil-oxygen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field microprofiles identify the magnitude and spatial extent of burrow-associated
    oxygen penetration
  description: Michaels and Zieman measured oxygen profiles at low tide in cordgrass
    marsh soil at Lower Phillips Creek and the Machipongo River, Virginia. Each location
    experienced two tides per day. The combined comparison covered 13 natural fiddler
    crab burrows, six artificial burrows and six undisturbed reference locations at
    the two mainland sites. The authors measured vertical oxygen profiles 2, 4, 6,
    8 and 10 mm horizontally from the burrow wall or an equivalent point in the controls.
    Maximum penetration depth was the vertical distance below the surface at which
    oxygen first reached zero. At 2 mm from natural burrow walls, oxygen reached a
    mean depth of 2.5 mm, compared with 2.0 mm at equivalent positions without burrows
    (SE 0.2 mm for each). Within the natural-burrow profiles oxygen penetrated deeper
    at 2 mm than at the four greater distances (P < 0.0001). At a horizontal distance
    of 2 mm, mean oxygen penetration was 3.3 mm beside artificial burrows and 2.0
    mm at the unburrowed reference positions (SE 0.2 mm for each, pairwise P = 0.0005).
    The published pairwise significance at 2 mm applies to artificial burrows compared
    with controls. The 0.5 mm difference between natural burrows and controls is descriptive.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the low-tide oxygen measurements with separate natural and artificial
    burrow comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify that the two mainland marsh sites were tidally exposed, that 25 locations
    contributed to the site comparison, and that Hog Island had a separate analysis.
  - Distinguish horizontal distance from vertical penetration and check the specific
    pairwise tests against Figures 9–10 and dissertation Table 2.5.
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Authoritative study graph
limitations:
- The published pairwise significance at 2 mm applies to artificial burrows compared
  with controls. The 0.5 mm difference between natural burrows and controls is descriptive.
- Distances are measured from the burrow wall along the soil surface. Penetration
  depths are vertical. The sampled mainland marsh soils were poorly drained. The sandier
  Hog Island profiles were analyzed separately.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The existing review covers glucose-derived gases in an intertidal
    soil incubation. The Virginia field measurements characterize a distinct oxygen
    gradient in tidal marsh soil.
```
