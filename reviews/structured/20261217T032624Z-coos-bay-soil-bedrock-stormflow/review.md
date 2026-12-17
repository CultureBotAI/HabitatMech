# Rainfall reverses the soil–bedrock hydraulic gradient at one Coos Bay monitoring site

- Review: 20261217T032624Z-coos-bay-soil-bedrock-stormflow
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T03:21:17.799347Z
- Finished UTC: 2026-12-17T03:26:24.030065Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a steep Oregon catchment, intense rainfall drove an upward hydraulic gradient from weathered bedrock into colluvial soil at one nest. A second nest continued to drain into the rock.

## Scope And Provenance

Colluvial soil in contact with shallow weathered rock in the CB1 catchment of the Oregon Coast Range.

Selection: Piezometers on opposite sides of the boundary measured exchange between colluvial soil and its underlying rock.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 661b9afc0922e9aa3006b4eeb29661ef31bf6989.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1d9982b7bf | data/habitats/terrestrial/soil_bedrock_interface.yaml | generated | soil-bedrock interface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1d9982b7bf | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1d9982b7bf | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1d9982b7bf | The native validation passed. |

## Scientific And Domain Assessments

### Rainfall alters the direction of water exchange at a soil–bedrock contact

evidence: supported. Targets: habitatmech:GOLD.1d9982b7bf.

Montgomery and colleagues instrumented an 860 m² headwater catchment near Coos Bay, Oregon. Piezometers in colluvial soil and shallow weathered rock measured hydraulic head on opposite sides of the soil–bedrock contact. At piezometer nest 5-3, peak storm response could reverse the normally downward hydraulic gradient. An upward gradient indicated flow from weathered bedrock into the overlying soil. The authors observed these discharge gradients when the maximum six-hour rainfall intensity exceeded about 5 mm/h at this site. At nest 7-6, storm peaks strengthened the downward hydraulic gradient into bedrock. The two monitored locations therefore showed different directions of exchange during intense rainfall. During two whole-catchment sprinkling experiments, mean applied rates were 1.5 and 3.0 mm/h. The upper weir intercepting colluvial outflow recovered about one-third to one-half of the applied rate during quasi-steady conditions. A second weir about 15 m downslope recovered more runoff, consistent with flow beneath the first weir through near-surface bedrock.

## Findings

### F1: An intense storm could reverse the hydraulic gradient at one nest while recharge continued at another

minor / open / confirmed; issue key: coos-bay-soil-bedrock-stormflow.

Montgomery and colleagues instrumented an 860 m² headwater catchment near Coos Bay, Oregon. Piezometers in colluvial soil and shallow weathered rock measured hydraulic head on opposite sides of the soil–bedrock contact. At piezometer nest 5-3, peak storm response could reverse the normally downward hydraulic gradient. An upward gradient indicated flow from weathered bedrock into the overlying soil. The authors observed these discharge gradients when the maximum six-hour rainfall intensity exceeded about 5 mm/h at this site. At nest 7-6, storm peaks strengthened the downward hydraulic gradient into bedrock. The two monitored locations therefore showed different directions of exchange during intense rainfall. During two whole-catchment sprinkling experiments, mean applied rates were 1.5 and 3.0 mm/h. The upper weir intercepting colluvial outflow recovered about one-third to one-half of the applied rate during quasi-steady conditions. A second weir about 15 m downslope recovered more runoff, consistent with flow beneath the first weir through near-surface bedrock.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two location-specific gradient responses and the independent catchment runoff evidence.

- Identify the piezometer nest for each direction of flow.
- Restrict the six-hour rainfall comparison to the observed site.
- Distinguish hydraulic-head measurements from the runoff-based interpretation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_bedrock_interface.yaml; Native identity and source attestation | supports | Piezometers on opposite sides of the boundary measured exchange between colluvial soil and its underlying rock. |
| E2 | https://doi.org/10.1029/96WR02985; Study Site and Methods; piezometric instrumentation. | supports | Montgomery and colleagues instrumented an 860 m² headwater catchment near Coos Bay, Oregon. Piezometers in colluvial soil and shallow weathered rock measured hydraulic head on opposite sides of the soil–bedrock contact. |
| E3 | https://doi.org/10.1029/96WR02985; Natural Rainfall, Figures 16–17. | supports | At piezometer nest 5-3, peak storm response could reverse the normally downward hydraulic gradient. An upward gradient indicated flow from weathered bedrock into the overlying soil. The authors observed these discharge gradients when the maximum six-hour rainfall intensity exceeded about 5 mm/h at this site. |
| E4 | https://doi.org/10.1029/96WR02985; Natural Rainfall, Figures 14–17. | supports | At nest 7-6, storm peaks strengthened the downward hydraulic gradient into bedrock. The two monitored locations therefore showed different directions of exchange during intense rainfall. |
| E5 | https://doi.org/10.1029/96WR02985; Sprinkling experiments 1 and 2 and discussion of subsurface runoff pathways. | supports | During two whole-catchment sprinkling experiments, mean applied rates were 1.5 and 3.0 mm/h. The upper weir intercepting colluvial outflow recovered about one-third to one-half of the applied rate during quasi-steady conditions. A second weir about 15 m downslope recovered more runoff, consistent with flow beneath the first weir through near-surface bedrock. |

## Limits And Additional Notes

- Hydraulic gradients indicate the direction of flow. They do not establish a volumetric exchange rate at the nests.
- The six-hour relationship applies to the observed storms at one location.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T032624Z-coos-bay-soil-bedrock-stormflow
kind: record
repository: CultureBotAI/HabitatMech
title: Rainfall reverses the soil–bedrock hydraulic gradient at one Coos Bay monitoring
  site
started_at: '2026-12-17T03:21:17.799347Z'
finished_at: '2026-12-17T03:26:24.030065Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original study map, field instrumentation, natural-storm
    comparisons in Figures 14–17 and the runoff balance for the upper and lower weirs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a steep Oregon catchment, intense rainfall drove an upward hydraulic gradient
  from weathered bedrock into colluvial soil at one nest. A second nest continued
  to drain into the rock.
source:
  git_revision: 661b9afc0922e9aa3006b4eeb29661ef31bf6989
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil_bedrock_interface.yaml
    sha256: 6d7c62acf3961e95c523050f71570faf61ace22f47f7e2fa51c3e7436a59f5bb
    role: target
  - path: reviews/structured/20261215T214023Z-panola-water-table-at-soil-bedrock-contact/review.yaml
    sha256: 0042cacae3f11a91288235b59680bfa5cbff807a95ea7e83efc36b82d803cec4
    role: context
targets:
- target_id: habitatmech:GOLD.1d9982b7bf
  label: soil-bedrock interface
  path: data/habitats/terrestrial/soil_bedrock_interface.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Authoritative study graph
scope:
  description: Colluvial soil in contact with shallow weathered rock in the CB1 catchment
    of the Oregon Coast Range.
  selection: Piezometers on opposite sides of the boundary measured exchange between
    colluvial soil and its underlying rock.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1d9982b7bf
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_bedrock_interface.yaml
  locator: Native identity and source attestation
  summary: Piezometers on opposite sides of the boundary measured exchange between
    colluvial soil and its underlying rock.
  snapshot_sha256: 6d7c62acf3961e95c523050f71570faf61ace22f47f7e2fa51c3e7436a59f5bb
  accessed_at: '2026-12-17T03:26:24.030065Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/96WR02985
  locator: Study Site and Methods; piezometric instrumentation.
  summary: Montgomery and colleagues instrumented an 860 m² headwater catchment near
    Coos Bay, Oregon. Piezometers in colluvial soil and shallow weathered rock measured
    hydraulic head on opposite sides of the soil–bedrock contact.
  snapshot_sha256: d79eb8d3e0726eb93c7eaa0f1896aaaeb8682622ea1d1af87d904470fdb682db
  accessed_at: '2026-12-17T03:26:24.030065Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/96WR02985
  locator: Natural Rainfall, Figures 16–17.
  summary: At piezometer nest 5-3, peak storm response could reverse the normally
    downward hydraulic gradient. An upward gradient indicated flow from weathered
    bedrock into the overlying soil. The authors observed these discharge gradients
    when the maximum six-hour rainfall intensity exceeded about 5 mm/h at this site.
  snapshot_sha256: d79eb8d3e0726eb93c7eaa0f1896aaaeb8682622ea1d1af87d904470fdb682db
  accessed_at: '2026-12-17T03:26:24.030065Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1029/96WR02985
  locator: Natural Rainfall, Figures 14–17.
  summary: At nest 7-6, storm peaks strengthened the downward hydraulic gradient into
    bedrock. The two monitored locations therefore showed different directions of
    exchange during intense rainfall.
  snapshot_sha256: d79eb8d3e0726eb93c7eaa0f1896aaaeb8682622ea1d1af87d904470fdb682db
  accessed_at: '2026-12-17T03:26:24.030065Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1029/96WR02985
  locator: Sprinkling experiments 1 and 2 and discussion of subsurface runoff pathways.
  summary: During two whole-catchment sprinkling experiments, mean applied rates were
    1.5 and 3.0 mm/h. The upper weir intercepting colluvial outflow recovered about
    one-third to one-half of the applied rate during quasi-steady conditions. A second
    weir about 15 m downslope recovered more runoff, consistent with flow beneath
    the first weir through near-surface bedrock.
  snapshot_sha256: d79eb8d3e0726eb93c7eaa0f1896aaaeb8682622ea1d1af87d904470fdb682db
  accessed_at: '2026-12-17T03:26:24.030065Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil_bedrock_interface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/coos-bay-soil-bedrock-stormflow/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/coos-bay-soil-bedrock-stormflow/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/coos-bay-soil-bedrock-stormflow/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rainfall alters the direction of water exchange at a soil–bedrock contact
  outcome: supported
  summary: Montgomery and colleagues instrumented an 860 m² headwater catchment near
    Coos Bay, Oregon. Piezometers in colluvial soil and shallow weathered rock measured
    hydraulic head on opposite sides of the soil–bedrock contact. At piezometer nest
    5-3, peak storm response could reverse the normally downward hydraulic gradient.
    An upward gradient indicated flow from weathered bedrock into the overlying soil.
    The authors observed these discharge gradients when the maximum six-hour rainfall
    intensity exceeded about 5 mm/h at this site. At nest 7-6, storm peaks strengthened
    the downward hydraulic gradient into bedrock. The two monitored locations therefore
    showed different directions of exchange during intense rainfall. During two whole-catchment
    sprinkling experiments, mean applied rates were 1.5 and 3.0 mm/h. The upper weir
    intercepting colluvial outflow recovered about one-third to one-half of the applied
    rate during quasi-steady conditions. A second weir about 15 m downslope recovered
    more runoff, consistent with flow beneath the first weir through near-surface
    bedrock.
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: coos-bay-soil-bedrock-stormflow
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: An intense storm could reverse the hydraulic gradient at one nest while recharge
    continued at another
  description: Montgomery and colleagues instrumented an 860 m² headwater catchment
    near Coos Bay, Oregon. Piezometers in colluvial soil and shallow weathered rock
    measured hydraulic head on opposite sides of the soil–bedrock contact. At piezometer
    nest 5-3, peak storm response could reverse the normally downward hydraulic gradient.
    An upward gradient indicated flow from weathered bedrock into the overlying soil.
    The authors observed these discharge gradients when the maximum six-hour rainfall
    intensity exceeded about 5 mm/h at this site. At nest 7-6, storm peaks strengthened
    the downward hydraulic gradient into bedrock. The two monitored locations therefore
    showed different directions of exchange during intense rainfall. During two whole-catchment
    sprinkling experiments, mean applied rates were 1.5 and 3.0 mm/h. The upper weir
    intercepting colluvial outflow recovered about one-third to one-half of the applied
    rate during quasi-steady conditions. A second weir about 15 m downslope recovered
    more runoff, consistent with flow beneath the first weir through near-surface
    bedrock.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two location-specific gradient responses and the independent
    catchment runoff evidence.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the piezometer nest for each direction of flow.
  - Restrict the six-hour rainfall comparison to the observed site.
  - Distinguish hydraulic-head measurements from the runoff-based interpretation.
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Authoritative study graph
limitations:
- Hydraulic gradients indicate the direction of flow. They do not establish a volumetric
  exchange rate at the nests.
- The six-hour relationship applies to the observed storms at one location.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T214023Z-panola-water-table-at-soil-bedrock-contact
  relationship: The Panola study documented transient saturation at a soil–rock contact.
    The Coos Bay measurements determine the direction of hydraulic gradients across
    the boundary at two named piezometer nests.
```
