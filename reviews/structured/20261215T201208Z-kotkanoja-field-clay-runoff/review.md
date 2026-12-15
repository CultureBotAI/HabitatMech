# Surface runoff and subsurface drainage under autumn tillage on Finnish clay soil

- Review: 20261215T201208Z-kotkanoja-field-clay-runoff
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T20:09:55.422353Z
- Finished UTC: 2026-12-15T20:12:08.797671Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The September 1993–August 1996 Kotkanoja field comparison recorded 382 versus 192 mm of surface runoff and 377 versus 506 mm of subsurface drainflow on plots left untilled over winter versus autumn-ploughed plots. Two plots supported each treatment. A prior difference in surface runoff limits attribution of the full observed contrast to management.

## Scope And Provenance

The first field-treatment period in four hydrologically separated heavy-clay plots at Kotkanoja.

Selection: The soil was identified by measured particle-size fractions and the experiment separately collected both field flow pathways.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002262 | data/habitats/terrestrial/clay_soil.yaml | generated | clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Existing clay record | passed | True | ENVO:00002262 | The committed source record passed. |
| Proposed overlay | passed | True | ENVO:00002262 | The original laboratory graph and an additional three-edge field graph passed overlay validation. |
| Projected schema | passed | True | ENVO:00002262 | The prospective record passed strict validation. |
| Complete native before/after | passed | True | ENVO:00002262 | All 3,218 concepts and paths were compared. Clay soil alone gained the proposed graph and all pre-existing content was retained. |

## Scientific And Domain Assessments

### Measured texture and material membership

identity: supported. Targets: ENVO:00002262.

The sampled field soil has 61% clay in its surface 20 cm and 83% in the next 20 cm. The soil material fits the ENVO definition. The experiment supplies independent field evidence.

### Scale, timing and two measured outcomes

graph: supported. Targets: ENVO:00002262.

The cumulative treatment contrasts distinguish two water pathways. Separate outlets permitted route-specific measurements. The trial used two fixed plots per treatment, with higher surface runoff on B+D during common management.

### Independent physical study alongside the existing incubation

graph: supported. Targets: ENVO:00002262.

The original Houston Black litter study and its previously accepted finding are preserved. The Finnish field trial adds a distinct physical experiment on this owner.

## Findings

### F1: Clay soil lacks the measured Kotkanoja field comparison of runoff pathways

minor / open / confirmed; issue key: clay-soil-kotkanoja-runoff-partition.

The existing clay incubation documents a carbon response. A separate heavy-clay field trial measured both water pathways under contrasting autumn management for three years and reported the pretreatment calibration.

## Recommended Actions And Acceptance Checks

### ACT1

Append one field graph with three supported edges and a new native history event.

- Verify the Table 6 period, both cumulative pathways and calibration values on the final forced canary.
- Preserve the previous graph, native events, source counts and their original bytes. Validate both graphs, the generated record and the new session history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/clay_soil.yaml; Definition, GOLD source 3813 and existing graph | supports | The ENVO record denotes soil composed primarily of clay. Its current graph describes a Houston Black clay litter incubation. Its 27 GOLD organism assertions are a separate archive count. |
| E2 | https://doi.org/10.2137/145960607784125429; Turtola et al. (2007), Materials and methods and Tables 1–2, pp. 334–335 | supports | Soil particle-size analysis measured 61% clay at 0–20 cm. Four 0.5 ha plots in the gently sloping Kotkanoja field formed two treatment groups. A+C were autumn-ploughed, and B+D were left in grass the first winter and stubble the next two winters. In spring the plots were prepared and planted to barley. |
| E3 | https://doi.org/10.2137/145960607784125429; Methods, p. 337; Results, pp. 339–340; Table 6 and Fig. 1 | supports | Surface runoff at the plot ends and drainflow through pipes near 1 m depth were measured separately using tipping buckets. In the first three treatment years the untilled and ploughed groups produced 382 and 192 mm surface runoff, and 377 and 506 mm drainflow. The two-year calibration already gave 166 and 124 mm surface runoff and 490 and 508 mm drainflow. |
| E4 | https://doi.org/10.2137/145960607784125429; Fig. 1, p. 341, top panel and caption | supports | The first-period p = 0.04 belongs to the repeated-measures tillage comparison for monthly surface runoff. It does not describe a test on the cumulative subsurface totals. |
| E5 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F1, clay-litter-incubation-causal-graph-gap | supports | The earlier Houston Black laboratory comparison was added to two owners as the same experiment and its original completeness finding was resolved. These Finnish field measurements are independent of it. |

## Limits And Additional Notes

- Treatment assignment across the four field plots was not described as randomized. The repeated months measure the same plots.
- Surface runoff and collected subsurface drainflow are water depths for one site. They do not establish infiltration, aquifer recharge, carbon movement, or effects on the GOLD organisms.
- The shallow autumn stubble cultivation of the second experimental period was a different regime and is outside this graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T201208Z-kotkanoja-field-clay-runoff
kind: record
repository: CultureBotAI/HabitatMech
title: Surface runoff and subsurface drainage under autumn tillage on Finnish clay
  soil
started_at: '2026-12-15T20:09:55.422353Z'
finished_at: '2026-12-15T20:12:08.797671Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original methods, Figure 1 and Table 6
    and inspected the printed table. A second reader independently verified treatment
    groups, cumulative water depths, calibration and statistical scope.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The September 1993–August 1996 Kotkanoja field comparison recorded 382 versus
  192 mm of surface runoff and 377 versus 506 mm of subsurface drainflow on plots
  left untilled over winter versus autumn-ploughed plots. Two plots supported each
  treatment. A prior difference in surface runoff limits attribution of the full observed
  contrast to management.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/clay_soil.yaml
    sha256: a47cb3b8be297e4c1a93f601d1be4d5dfb75ff637777a3a965bed1430ba0a373
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/clay_soil.yaml
    sha256: bea2f3b0ac07d29d45fe4a91d6deb21c2954622a25f3ef5c905b3ea7f3806a5c
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261211T144145Z-clay-litter-co2-response/review.yaml
    sha256: 5eb828067991a62081c8a3e71a33702e586e487b6244b28314accf2f1562cf07
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00002262
  label: clay soil
  path: data/habitats/terrestrial/clay_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Native causal graph overlay for clay soil
scope:
  description: The first field-treatment period in four hydrologically separated heavy-clay
    plots at Kotkanoja.
  selection: The soil was identified by measured particle-size fractions and the experiment
    separately collected both field flow pathways.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002262
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/clay_soil.yaml
  locator: Definition, GOLD source 3813 and existing graph
  accessed_at: '2026-12-15T20:12:08.797671Z'
  support: supports
  summary: The ENVO record denotes soil composed primarily of clay. Its current graph
    describes a Houston Black clay litter incubation. Its 27 GOLD organism assertions
    are a separate archive count.
  snapshot_sha256: bea2f3b0ac07d29d45fe4a91d6deb21c2954622a25f3ef5c905b3ea7f3806a5c
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2137/145960607784125429
  locator: Turtola et al. (2007), Materials and methods and Tables 1–2, pp. 334–335
  accessed_at: '2026-12-15T20:12:08.797671Z'
  support: supports
  summary: Soil particle-size analysis measured 61% clay at 0–20 cm. Four 0.5 ha plots
    in the gently sloping Kotkanoja field formed two treatment groups. A+C were autumn-ploughed,
    and B+D were left in grass the first winter and stubble the next two winters.
    In spring the plots were prepared and planted to barley.
  snapshot_sha256: d875a824e608e690c668b3b1a6709bc5842b0120be1b27e815cee86ca3e117f8
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2137/145960607784125429
  locator: Methods, p. 337; Results, pp. 339–340; Table 6 and Fig. 1
  accessed_at: '2026-12-15T20:12:08.797671Z'
  support: supports
  summary: Surface runoff at the plot ends and drainflow through pipes near 1 m depth
    were measured separately using tipping buckets. In the first three treatment years
    the untilled and ploughed groups produced 382 and 192 mm surface runoff, and 377
    and 506 mm drainflow. The two-year calibration already gave 166 and 124 mm surface
    runoff and 490 and 508 mm drainflow.
  snapshot_sha256: d875a824e608e690c668b3b1a6709bc5842b0120be1b27e815cee86ca3e117f8
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2137/145960607784125429
  locator: Fig. 1, p. 341, top panel and caption
  accessed_at: '2026-12-15T20:12:08.797671Z'
  support: supports
  summary: The first-period p = 0.04 belongs to the repeated-measures tillage comparison
    for monthly surface runoff. It does not describe a test on the cumulative subsurface
    totals.
  snapshot_sha256: d875a824e608e690c668b3b1a6709bc5842b0120be1b27e815cee86ca3e117f8
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F1, clay-litter-incubation-causal-graph-gap
  accessed_at: '2026-12-15T20:12:08.797671Z'
  support: supports
  summary: The earlier Houston Black laboratory comparison was added to two owners
    as the same experiment and its original completeness finding was resolved. These
    Finnish field measurements are independent of it.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
checks:
- check_id: C1
  name: Existing clay record
  command: just validate data/habitats/terrestrial/clay_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The committed source record passed.
- check_id: C2
  name: Proposed overlay
  command: just validate-causal .temp/kotkanoja/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The original laboratory graph and an additional three-edge field graph
    passed overlay validation.
- check_id: C3
  name: Projected schema
  command: just validate-strict .temp/kotkanoja/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The prospective record passed strict validation.
- check_id: C4
  name: Complete native before/after
  command: python .temp/kotkanoja/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: All 3,218 concepts and paths were compared. Clay soil alone gained the
    proposed graph and all pre-existing content was retained.
assessments:
- assessment_id: A1
  area: identity
  topic: Measured texture and material membership
  outcome: supported
  target_ids:
  - ENVO:00002262
  evidence_ids:
  - E1
  - E2
  summary: The sampled field soil has 61% clay in its surface 20 cm and 83% in the
    next 20 cm. The soil material fits the ENVO definition. The experiment supplies
    independent field evidence.
- assessment_id: A2
  area: graph
  topic: Scale, timing and two measured outcomes
  outcome: supported
  target_ids:
  - ENVO:00002262
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The cumulative treatment contrasts distinguish two water pathways. Separate
    outlets permitted route-specific measurements. The trial used two fixed plots
    per treatment, with higher surface runoff on B+D during common management.
- assessment_id: A3
  area: graph
  topic: Independent physical study alongside the existing incubation
  outcome: supported
  target_ids:
  - ENVO:00002262
  evidence_ids:
  - E1
  - E5
  summary: The original Houston Black litter study and its previously accepted finding
    are preserved. The Finnish field trial adds a distinct physical experiment on
    this owner.
findings:
- finding_id: F1
  issue_key: clay-soil-kotkanoja-runoff-partition
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Clay soil lacks the measured Kotkanoja field comparison of runoff pathways
  description: The existing clay incubation documents a carbon response. A separate
    heavy-clay field trial measured both water pathways under contrasting autumn management
    for three years and reported the pretreatment calibration.
  target_ids:
  - ENVO:00002262
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Native causal graph overlay for clay soil
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Append one field graph with three supported edges and a new native
    history event.
  target_ids:
  - ENVO:00002262
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Native causal graph overlay for clay soil
  acceptance_checks:
  - Verify the Table 6 period, both cumulative pathways and calibration values on
    the final forced canary.
  - Preserve the previous graph, native events, source counts and their original bytes.
    Validate both graphs, the generated record and the new session history.
limitations:
- Treatment assignment across the four field plots was not described as randomized.
  The repeated months measure the same plots.
- Surface runoff and collected subsurface drainflow are water depths for one site.
  They do not establish infiltration, aquifer recharge, carbon movement, or effects
  on the GOLD organisms.
- The shallow autumn stubble cultivation of the second experimental period was a different
  regime and is outside this graph.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T144145Z-clay-litter-co2-response
  relationship: Original clay litter incubation proposal.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The prior F1 resolved the earlier laboratory-evidence gap.
```
