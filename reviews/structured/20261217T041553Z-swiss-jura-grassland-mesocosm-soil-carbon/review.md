# Downslope transplant changed moisture and carbon in Swiss Jura grassland mesocosm soils

- Review: 20261217T041553Z-swiss-jura-grassland-mesocosm-soil-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T04:13:15.531850Z
- Finished UTC: 2026-12-17T04:15:53.225183Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soils transplanted downslope experienced warmer and drier summers. In the fourth year, mineral-associated carbon was lower at the intermediate site in both seasons and at the lowest site in summer. Depth-specific comparisons in 2014 identified a difference at both downslope sites in the 15–30 cm layer.

## Scope And Provenance

Intact soil and vegetation transplanted from Les Amburnex grassland in 2009, with soil observations in the summers and winters specified in the study.

Selection: The investigators sampled the soil within the transplanted grassland mesocosms. The defined owner is the soil contained in an experimental mesocosm.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base da9021d4ce40a96abce252a28b50a09a3b7b32ec.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3e86b794ef | data/habitats/engineered/soil__cbcc9126.yaml | generated | mesocosm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3e86b794ef | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3e86b794ef | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3e86b794ef | The native validation passed. |

## Scientific And Domain Assessments

### Elevation transplants and seasonal soil carbon in intact grassland monoliths

evidence: supported. Targets: habitatmech:GOLD.3e86b794ef.

Puissant and colleagues transplanted intact 30 cm grassland turf monoliths from Les Amburnex to a local 1,350 m control, a 1,010 m site and a 570 m site. Five mesocosms occupied each of the three sites. For summer periods during 2009–2013, mean daily soil temperatures were 13.2, 16.1 and 18.4 °C at 1,350, 1,010 and 570 m. Corresponding volumetric water contents were 33%, 26% and 21%. The lower sites were both warmer and drier. In 2013 the amount of mineral-associated carbon per unit dry topsoil was significantly lower at 1,010 m than at the control in winter and summer. At 570 m the decrease relative to the control was significant only in summer. The topsoil cores spanned 0–10 cm. In summer 2014 the soil organic carbon concentration in the 15–30 cm layer was significantly lower at both downslope sites than at the control. Differences at 0–5 cm and 5–10 cm were not statistically significant in that survey.

## Findings

### F1: Transplanted soils experienced different summer moisture and mineral-associated carbon concentrations

minor / open / confirmed; issue key: swiss-jura-grassland-mesocosm-soil-carbon.

Puissant and colleagues transplanted intact 30 cm grassland turf monoliths from Les Amburnex to a local 1,350 m control, a 1,010 m site and a 570 m site. Five mesocosms occupied each of the three sites. For summer periods during 2009–2013, mean daily soil temperatures were 13.2, 16.1 and 18.4 °C at 1,350, 1,010 and 570 m. Corresponding volumetric water contents were 33%, 26% and 21%. The lower sites were both warmer and drier. In 2013 the amount of mineral-associated carbon per unit dry topsoil was significantly lower at 1,010 m than at the control in winter and summer. At 570 m the decrease relative to the control was significant only in summer. The topsoil cores spanned 0–10 cm. In summer 2014 the soil organic carbon concentration in the 15–30 cm layer was significantly lower at both downslope sites than at the control. Differences at 0–5 cm and 5–10 cm were not statistically significant in that survey.

## Recommended Actions And Acceptance Checks

### ACT1

Record the combined site effect and distinguish samples by season, depth and year.

- Preserve the local transplant control and the ordering of the three recipient sites.
- Keep 2013 topsoil fractionation separate from the 2014 depth comparison.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/soil__cbcc9126.yaml; Native identity and source attestation | supports | The investigators sampled the soil within the transplanted grassland mesocosms. The defined owner is the soil contained in an experimental mesocosm. |
| E2 | https://doi.org/10.1007/s10533-016-0291-8; Methods 2.1, original grassland, transplant elevations and replication. | supports | Puissant and colleagues transplanted intact 30 cm grassland turf monoliths from Les Amburnex to a local 1,350 m control, a 1,010 m site and a 570 m site. Five mesocosms occupied each of the three sites. |
| E3 | https://doi.org/10.1007/s10533-016-0291-8; Methods 2.2, summer periods 2009–2013 and Figure 1. | supports | For summer periods during 2009–2013, mean daily soil temperatures were 13.2, 16.1 and 18.4 °C at 1,350, 1,010 and 570 m. Corresponding volumetric water contents were 33%, 26% and 21%. The lower sites were both warmer and drier. |
| E4 | https://doi.org/10.1007/s10533-016-0291-8; Results 3.2.2.3, Figure 3 and its caption. | supports | In 2013 the amount of mineral-associated carbon per unit dry topsoil was significantly lower at 1,010 m than at the control in winter and summer. At 570 m the decrease relative to the control was significant only in summer. The topsoil cores spanned 0–10 cm. |
| E5 | https://doi.org/10.1007/s10533-016-0291-8; Results 3.1, summer 2014 depth profile and supplementary Figure S1. | supports | In summer 2014 the soil organic carbon concentration in the 15–30 cm layer was significantly lower at both downslope sites than at the control. Differences at 0–5 cm and 5–10 cm were not statistically significant in that survey. |

## Limits And Additional Notes

- Each elevation was a single site with five soil mesocosms. Temperature, moisture and other site characteristics changed together.
- A carbon concentration at a given depth provides no direct measurement of a carbon flux or of whole-profile stocks.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T041553Z-swiss-jura-grassland-mesocosm-soil-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Downslope transplant changed moisture and carbon in Swiss Jura grassland mesocosm
  soils
started_at: '2026-12-17T04:13:15.531850Z'
finished_at: '2026-12-17T04:15:53.225183Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the three recipient elevations, five monoliths per site,
    sampling depths, Figure 3 carbon denominator, and the distinct 2013 and 2014 tests
    in the author manuscript.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soils transplanted downslope experienced warmer and drier summers. In the
  fourth year, mineral-associated carbon was lower at the intermediate site in both
  seasons and at the lowest site in summer. Depth-specific comparisons in 2014 identified
  a difference at both downslope sites in the 15–30 cm layer.
source:
  git_revision: da9021d4ce40a96abce252a28b50a09a3b7b32ec
  state: git_commit
  inputs:
  - path: data/habitats/engineered/soil__cbcc9126.yaml
    sha256: 2eaeb85342f81ff5f1fe7034bf97681f0ceae897b59afdce77b53b09e67ce68a
    role: target
  - path: reviews/structured/20261216T054005Z-horqin-mesocosm-rainfall/review.yaml
    sha256: 6d05010e3595a1abd351d1350265eda87c08be77cd68358a8d60e0a0ccba54c9
    role: context
targets:
- target_id: habitatmech:GOLD.3e86b794ef
  label: mesocosm soil
  path: data/habitats/engineered/soil__cbcc9126.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__cbcc9126.yaml
    role: Authoritative study graph
scope:
  description: Intact soil and vegetation transplanted from Les Amburnex grassland
    in 2009, with soil observations in the summers and winters specified in the study.
  selection: The investigators sampled the soil within the transplanted grassland
    mesocosms. The defined owner is the soil contained in an experimental mesocosm.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3e86b794ef
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/soil__cbcc9126.yaml
  locator: Native identity and source attestation
  summary: The investigators sampled the soil within the transplanted grassland mesocosms.
    The defined owner is the soil contained in an experimental mesocosm.
  snapshot_sha256: 2eaeb85342f81ff5f1fe7034bf97681f0ceae897b59afdce77b53b09e67ce68a
  accessed_at: '2026-12-17T04:15:53.225183Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-016-0291-8
  locator: Methods 2.1, original grassland, transplant elevations and replication.
  summary: Puissant and colleagues transplanted intact 30 cm grassland turf monoliths
    from Les Amburnex to a local 1,350 m control, a 1,010 m site and a 570 m site.
    Five mesocosms occupied each of the three sites.
  snapshot_sha256: 51ad0f6aedbaaaef8ebd38829c56dfbea310f94c4692a8c99e08a4126fff200f
  accessed_at: '2026-12-17T04:15:53.225183Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-016-0291-8
  locator: Methods 2.2, summer periods 2009–2013 and Figure 1.
  summary: For summer periods during 2009–2013, mean daily soil temperatures were
    13.2, 16.1 and 18.4 °C at 1,350, 1,010 and 570 m. Corresponding volumetric water
    contents were 33%, 26% and 21%. The lower sites were both warmer and drier.
  snapshot_sha256: 51ad0f6aedbaaaef8ebd38829c56dfbea310f94c4692a8c99e08a4126fff200f
  accessed_at: '2026-12-17T04:15:53.225183Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-016-0291-8
  locator: Results 3.2.2.3, Figure 3 and its caption.
  summary: In 2013 the amount of mineral-associated carbon per unit dry topsoil was
    significantly lower at 1,010 m than at the control in winter and summer. At 570
    m the decrease relative to the control was significant only in summer. The topsoil
    cores spanned 0–10 cm.
  snapshot_sha256: 51ad0f6aedbaaaef8ebd38829c56dfbea310f94c4692a8c99e08a4126fff200f
  accessed_at: '2026-12-17T04:15:53.225183Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-016-0291-8
  locator: Results 3.1, summer 2014 depth profile and supplementary Figure S1.
  summary: In summer 2014 the soil organic carbon concentration in the 15–30 cm layer
    was significantly lower at both downslope sites than at the control. Differences
    at 0–5 cm and 5–10 cm were not statistically significant in that survey.
  snapshot_sha256: 51ad0f6aedbaaaef8ebd38829c56dfbea310f94c4692a8c99e08a4126fff200f
  accessed_at: '2026-12-17T04:15:53.225183Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil__cbcc9126.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-mudflat-c384/.temp/swiss-jura-grassland-mesocosm-soil-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-mudflat-c384/.temp/swiss-jura-grassland-mesocosm-soil-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-mudflat-c384/.temp/swiss-jura-grassland-mesocosm-soil-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Elevation transplants and seasonal soil carbon in intact grassland monoliths
  outcome: supported
  summary: Puissant and colleagues transplanted intact 30 cm grassland turf monoliths
    from Les Amburnex to a local 1,350 m control, a 1,010 m site and a 570 m site.
    Five mesocosms occupied each of the three sites. For summer periods during 2009–2013,
    mean daily soil temperatures were 13.2, 16.1 and 18.4 °C at 1,350, 1,010 and 570
    m. Corresponding volumetric water contents were 33%, 26% and 21%. The lower sites
    were both warmer and drier. In 2013 the amount of mineral-associated carbon per
    unit dry topsoil was significantly lower at 1,010 m than at the control in winter
    and summer. At 570 m the decrease relative to the control was significant only
    in summer. The topsoil cores spanned 0–10 cm. In summer 2014 the soil organic
    carbon concentration in the 15–30 cm layer was significantly lower at both downslope
    sites than at the control. Differences at 0–5 cm and 5–10 cm were not statistically
    significant in that survey.
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: swiss-jura-grassland-mesocosm-soil-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Transplanted soils experienced different summer moisture and mineral-associated
    carbon concentrations
  description: Puissant and colleagues transplanted intact 30 cm grassland turf monoliths
    from Les Amburnex to a local 1,350 m control, a 1,010 m site and a 570 m site.
    Five mesocosms occupied each of the three sites. For summer periods during 2009–2013,
    mean daily soil temperatures were 13.2, 16.1 and 18.4 °C at 1,350, 1,010 and 570
    m. Corresponding volumetric water contents were 33%, 26% and 21%. The lower sites
    were both warmer and drier. In 2013 the amount of mineral-associated carbon per
    unit dry topsoil was significantly lower at 1,010 m than at the control in winter
    and summer. At 570 m the decrease relative to the control was significant only
    in summer. The topsoil cores spanned 0–10 cm. In summer 2014 the soil organic
    carbon concentration in the 15–30 cm layer was significantly lower at both downslope
    sites than at the control. Differences at 0–5 cm and 5–10 cm were not statistically
    significant in that survey.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__cbcc9126.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the combined site effect and distinguish samples by season,
    depth and year.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the local transplant control and the ordering of the three recipient
    sites.
  - Keep 2013 topsoil fractionation separate from the 2014 depth comparison.
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__cbcc9126.yaml
    role: Authoritative study graph
limitations:
- Each elevation was a single site with five soil mesocosms. Temperature, moisture
  and other site characteristics changed together.
- A carbon concentration at a given depth provides no direct measurement of a carbon
  flux or of whole-profile stocks.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T054005Z-horqin-mesocosm-rainfall
  relationship: The Horqin experiment varied rain frequency. This study moved intact
    grassland monoliths to three outdoor sites and explicitly measured both soil moisture
    and carbon across those sites.
```
