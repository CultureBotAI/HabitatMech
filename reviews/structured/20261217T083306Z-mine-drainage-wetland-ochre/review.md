# Schwertmannite conversion to goethite in Carbondale wetland ochre

- Review: 20261217T083306Z-mine-drainage-wetland-ochre
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:32:10.394144Z
- Finished UTC: 2026-12-17T08:33:06.863876Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a wetland receiving acid mine drainage, ochre near the inlet had more schwertmannite toward the surface and more goethite at depth. Repeat coring documented a further change in the mineral inventory. The authors used these observations to estimate how rapidly schwertmannite converted to goethite.

## Scope And Provenance

Ochre near the inlet to the first cell of the Carbondale mine-drainage treatment wetland, Ohio, sampled in 1996 and 2000.

Selection: The iron-rich sediment formed where acidic mine drainage entered a constructed wetland. It is a field example of the material in the native definition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.acc3f2cd61 | data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml | generated | mine drainage-associated environmental material |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.acc3f2cd61 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.acc3f2cd61 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.acc3f2cd61 | The native validation passed. |

## Scientific And Domain Assessments

### Depth and time dependence of ochre mineralogy at Carbondale

evidence: supported. Targets: habitatmech:GOLD.acc3f2cd61.

In the 1996 core, schwertmannite accounted for nearly all of the mineral mass at the surface and roughly 10% at the base. Goethite increased from about 5% to 80% over the same depth interval. Below the top 6 cm, sediment contained more schwertmannite in 1996 than at corresponding depths in 2000. The authors used selective dissolution and X-ray diffraction to characterize the minerals. Assuming continued early deposition and formation of all goethite from schwertmannite, the authors calculated a minimum rate of 30 mol/m³/year over 1990–1996. The change in the core inventory gave an approximate rate of 10 mol/m³/year over 1996–2000.

## Findings

### F1: The Carbondale cores support a field example of mineral transformation in drainage-associated sediment

minor / open / confirmed; issue key: mine-drainage-wetland-ochre.

In the 1996 core, schwertmannite accounted for nearly all of the mineral mass at the surface and roughly 10% at the base. Goethite increased from about 5% to 80% over the same depth interval. Below the top 6 cm, sediment contained more schwertmannite in 1996 than at corresponding depths in 2000. The authors used selective dissolution and X-ray diffraction to characterize the minerals. Assuming continued early deposition and formation of all goethite from schwertmannite, the authors calculated a minimum rate of 30 mol/m³/year over 1990–1996. The change in the core inventory gave an approximate rate of 10 mol/m³/year over 1996–2000.

## Recommended Actions And Acceptance Checks

### ACT1

Add the mineral profiles and the inventory-based conversion estimate for the inlet ochre.

- Retain the within-core depth contrast and the between-year comparison below 6 cm.
- Identify the early minimum rate and later approximate rate as calculations and preserve the authors’ assumptions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml; Native identity and source attestation | supports | The iron-rich sediment formed where acidic mine drainage entered a constructed wetland. It is a field example of the material in the native definition. |
| E2 | https://doi.org/10.1016/j.gca.2003.10.038; Gagliano dissertation chapter 3, corresponding to the journal paper, sampling section and sediment accumulation | supports | Gagliano and colleagues collected ochre near the inlet to the first treatment cell in 1996 and 2000. About 33 cm of sediment had accumulated at the sampling site by 1996. |
| E3 | https://doi.org/10.1016/j.gca.2003.10.038; Chapter 3, Figure 3.9 and text on the 1996 mineral fractions | supports | In the 1996 core, schwertmannite accounted for nearly all of the mineral mass at the surface and roughly 10% at the base. Goethite increased from about 5% to 80% over the same depth interval. |
| E4 | https://doi.org/10.1016/j.gca.2003.10.038; Chapter 3, Figure 3.9 and text comparing the two cores | supports | Below the top 6 cm, sediment contained more schwertmannite in 1996 than at corresponding depths in 2000. The authors used selective dissolution and X-ray diffraction to characterize the minerals. |
| E5 | https://doi.org/10.1016/j.gca.2003.10.038; Chapter 3, discussion of the two conversion-rate estimates around Figure 3.9 | supports | Assuming continued early deposition and formation of all goethite from schwertmannite, the authors calculated a minimum rate of 30 mol/m³/year over 1990–1996. The change in the core inventory gave an approximate rate of 10 mol/m³/year over 1996–2000. |
| E6 | https://rave.ohiolink.edu/etdc/view?acc_num=osu1087445085; Gagliano (2004), chapter 3, pp. 21–47, especially Figure 3.9 | supports | The author reports the same Carbondale sediment cores in this chapter and the journal article. |

## Limits And Additional Notes

- The comparison covers one depositional area at two dates. Depth profiles record sediment composition at sampling.
- The conversion rates depend on the origin assumed for goethite and the history of ochre deposition. Neither rate was measured directly.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T083306Z-mine-drainage-wetland-ochre
kind: record
repository: CultureBotAI/HabitatMech
title: Schwertmannite conversion to goethite in Carbondale wetland ochre
started_at: '2026-12-17T08:32:10.394144Z'
finished_at: '2026-12-17T08:33:06.863876Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the published abstract with the original author’s dissertation
    chapter 3, including sampling dates, depth profiles and the assumptions used to
    calculate rates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a wetland receiving acid mine drainage, ochre near the inlet had more
  schwertmannite toward the surface and more goethite at depth. Repeat coring documented
  a further change in the mineral inventory. The authors used these observations to
  estimate how rapidly schwertmannite converted to goethite.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
    sha256: 357ebec47f6fd56e12995e70ca8cf787d5fddeaf642dd03ff191a6f2d711f33d
    role: target
  - path: reviews/structured/20261212T010311Z-mine-drainage-material-glycerol-response/review.yaml
    sha256: c02a293439009c43d6cbd8ffecebbd2145635a99a6da6afcb3991e16c844f233
    role: context
targets:
- target_id: habitatmech:GOLD.acc3f2cd61
  label: mine drainage-associated environmental material
  path: data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_drainage__bd3e47d7.yaml
    role: Authoritative study graph
scope:
  description: Ochre near the inlet to the first cell of the Carbondale mine-drainage
    treatment wetland, Ohio, sampled in 1996 and 2000.
  selection: The iron-rich sediment formed where acidic mine drainage entered a constructed
    wetland. It is a field example of the material in the native definition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.acc3f2cd61
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
  locator: Native identity and source attestation
  summary: The iron-rich sediment formed where acidic mine drainage entered a constructed
    wetland. It is a field example of the material in the native definition.
  snapshot_sha256: 357ebec47f6fd56e12995e70ca8cf787d5fddeaf642dd03ff191a6f2d711f33d
  accessed_at: '2026-12-17T08:33:06.863876Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2003.10.038
  locator: Gagliano dissertation chapter 3, corresponding to the journal paper, sampling
    section and sediment accumulation
  summary: Gagliano and colleagues collected ochre near the inlet to the first treatment
    cell in 1996 and 2000. About 33 cm of sediment had accumulated at the sampling
    site by 1996.
  snapshot_sha256: 27f310adfa2da594c8307dfc3f276ae42ff56db93b09df0751739264e8973d38
  accessed_at: '2026-12-17T08:33:06.863876Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2003.10.038
  locator: Chapter 3, Figure 3.9 and text on the 1996 mineral fractions
  summary: In the 1996 core, schwertmannite accounted for nearly all of the mineral
    mass at the surface and roughly 10% at the base. Goethite increased from about
    5% to 80% over the same depth interval.
  snapshot_sha256: 27f310adfa2da594c8307dfc3f276ae42ff56db93b09df0751739264e8973d38
  accessed_at: '2026-12-17T08:33:06.863876Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2003.10.038
  locator: Chapter 3, Figure 3.9 and text comparing the two cores
  summary: Below the top 6 cm, sediment contained more schwertmannite in 1996 than
    at corresponding depths in 2000. The authors used selective dissolution and X-ray
    diffraction to characterize the minerals.
  snapshot_sha256: 27f310adfa2da594c8307dfc3f276ae42ff56db93b09df0751739264e8973d38
  accessed_at: '2026-12-17T08:33:06.863876Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2003.10.038
  locator: Chapter 3, discussion of the two conversion-rate estimates around Figure
    3.9
  summary: Assuming continued early deposition and formation of all goethite from
    schwertmannite, the authors calculated a minimum rate of 30 mol/m³/year over 1990–1996.
    The change in the core inventory gave an approximate rate of 10 mol/m³/year over
    1996–2000.
  snapshot_sha256: 27f310adfa2da594c8307dfc3f276ae42ff56db93b09df0751739264e8973d38
  accessed_at: '2026-12-17T08:33:06.863876Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://rave.ohiolink.edu/etdc/view?acc_num=osu1087445085
  locator: Gagliano (2004), chapter 3, pp. 21–47, especially Figure 3.9
  summary: The author reports the same Carbondale sediment cores in this chapter and
    the journal article.
  snapshot_sha256: 27f310adfa2da594c8307dfc3f276ae42ff56db93b09df0751739264e8973d38
  accessed_at: '2026-12-17T08:33:06.863876Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/mine-drainage-wetland-ochre/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/mine-drainage-wetland-ochre/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/mine-drainage-wetland-ochre/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Depth and time dependence of ochre mineralogy at Carbondale
  outcome: supported
  summary: In the 1996 core, schwertmannite accounted for nearly all of the mineral
    mass at the surface and roughly 10% at the base. Goethite increased from about
    5% to 80% over the same depth interval. Below the top 6 cm, sediment contained
    more schwertmannite in 1996 than at corresponding depths in 2000. The authors
    used selective dissolution and X-ray diffraction to characterize the minerals.
    Assuming continued early deposition and formation of all goethite from schwertmannite,
    the authors calculated a minimum rate of 30 mol/m³/year over 1990–1996. The change
    in the core inventory gave an approximate rate of 10 mol/m³/year over 1996–2000.
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: mine-drainage-wetland-ochre
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Carbondale cores support a field example of mineral transformation in
    drainage-associated sediment
  description: In the 1996 core, schwertmannite accounted for nearly all of the mineral
    mass at the surface and roughly 10% at the base. Goethite increased from about
    5% to 80% over the same depth interval. Below the top 6 cm, sediment contained
    more schwertmannite in 1996 than at corresponding depths in 2000. The authors
    used selective dissolution and X-ray diffraction to characterize the minerals.
    Assuming continued early deposition and formation of all goethite from schwertmannite,
    the authors calculated a minimum rate of 30 mol/m³/year over 1990–1996. The change
    in the core inventory gave an approximate rate of 10 mol/m³/year over 1996–2000.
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
  - habitatmech:GOLD.acc3f2cd61
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_drainage__bd3e47d7.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the mineral profiles and the inventory-based conversion estimate
    for the inlet ochre.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the within-core depth contrast and the between-year comparison below 6
    cm.
  - Identify the early minimum rate and later approximate rate as calculations and
    preserve the authors’ assumptions.
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_drainage__bd3e47d7.yaml
    role: Authoritative study graph
limitations:
- The comparison covers one depositional area at two dates. Depth profiles record
  sediment composition at sampling.
- The conversion rates depend on the origin assumed for goethite and the history of
  ochre deposition. Neither rate was measured directly.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T010311Z-mine-drainage-material-glycerol-response
  relationship: The existing graph describes a glycerol incubation using Spanish pit-lake
    sediment. This study measures mineral phases in a field deposit in Ohio.
```
