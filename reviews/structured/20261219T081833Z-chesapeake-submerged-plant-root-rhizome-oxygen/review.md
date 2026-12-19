# Oxygen exchange by submerged roots and rhizomes in Chesapeake Bay plants

- Review: 20261219T081833Z-chesapeake-submerged-plant-root-rhizome-oxygen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T08:15:35.442822Z
- Finished UTC: 2026-12-19T08:18:33.754915Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Eelgrass roots and rhizomes exchanged oxygen with surrounding water, with the sign of net exchange changing between May and August at two stations. In a separate chamber experiment, oxygen in sediment next to pondweed rhizomes began declining about two minutes after darkening.

## Scope And Provenance

Two physical measurements on living plants from Chesapeake Bay, one from attached roots and rhizomes together and the other from adjacent sediment.

Selection: The two prior graphs describe separate root or rhizome experiments. The union also covers material associated with both organs. These experiments report the physical oxygen response for that combined compartment and for sediment directly alongside identified rhizomes.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:BACDIVE.7945156e00 | data/habitats/host_associated/root_rhizome.yaml | generated | root- or rhizome-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:BACDIVE.7945156e00 | The native validation passed. |
| overlay | passed | True | habitatmech:BACDIVE.7945156e00 | The native validation passed. |
| strict | passed | True | habitatmech:BACDIVE.7945156e00 | The native validation passed. |

## Scientific And Domain Assessments

### Oxygen exchange by submerged roots and rhizomes in Chesapeake Bay plants

evidence: supported. Targets: habitatmech:BACDIVE.7945156e00.

At Vaucluse Shores in lower Chesapeake Bay, Zostera marina came from three positions along one transect across an eelgrass bed. The investigators retained attached roots and rhizomes together in the dark lower water compartment of a split chamber. They measured changes in its dissolved oxygen while the shoots above were illuminated. The chamber integrates exchange across both organs. Table 2 reports mean net oxygen exchange in the combined root and rhizome compartment, in µmol O₂ g⁻¹ dry weight h⁻¹ (±SE). Sandbar plants shifted from +10.3 ± 0.9 in May to −5.6 ± 0.9 in August. Deep plants shifted from +10.0 to −3.1. At Mid, May exchange was −2.8 ± 1.9 and Figure 8b shows the maximum positive exchange in August. These seasonal differences are descriptive. Table 2 supplies neither individual plant counts nor a within-station significance test. In a separate arm, Potamogeton perfoliatus from upper Chesapeake estuarine ponds established roots and rhizomes in sediment chambers. The investigators located the rhizomes and measured oxygen in the adjacent porewater. Figure 1 shows sediment profiles on 8 and 22 June. Figure 2 used agar. Each profile contains multiple positions around the same rhizome. In Figure 3b, oxygen at 5 mm sediment depth near a Potamogeton rhizome began falling about two minutes after chamber darkening. Figure 4 follows depth profiles in the light and at 5, 22 and 35 minutes of darkness. After illumination, Figure 5 records the strongest signal 0.5 mm from the rhizome at 5–15 minutes and an approach to steady oxygen after about 30 minutes. These were repeated measurements in sediment chambers. The published series does not enumerate independent plants for the profiles.

## Findings

### F1: The root–rhizome union lacks a measured physical response for its combined belowground compartment

minor / open / confirmed; issue key: chesapeake-submerged-plant-root-rhizome-oxygen.

Eelgrass roots and rhizomes exchanged oxygen with surrounding water, with the sign of net exchange changing between May and August at two stations. In a separate chamber experiment, oxygen in sediment next to pondweed rhizomes began declining about two minutes after darkening.

## Recommended Actions And Acceptance Checks

### ACT1

Add a separate study graph on belowground oxygen exchange and the local sediment response to changes in light.

- Retain the two earlier graphs and all eight edges.
- Verify the station-specific oxygen exchange sign and uncertainty against the combined water chamber.
- Preserve the distinct species and local sediment measurement with its timing and replication limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/root_rhizome.yaml; Reviewed root-or-rhizome environment, BacDive Root-Rhizome source row and two earlier native graphs | supports | The native union includes either associated compartment. Its source count is 647 strains. Its two existing graphs describe separate prior studies. |
| E2 | https://doi.org/10.1016/0304-3770(91)90090-R; Methods, printed pp. 112–113, field transect and two-compartment chamber | supports | At Vaucluse Shores in lower Chesapeake Bay, Zostera marina came from three positions along one transect across an eelgrass bed. The investigators retained attached roots and rhizomes together in the dark lower water compartment of a split chamber. They measured changes in its dissolved oxygen while the shoots above were illuminated. The chamber integrates exchange across both organs. |
| E3 | https://doi.org/10.1016/0304-3770(91)90090-R; Table 2, p. 122; Fig. 8b and accompanying Results, pp. 121–123; Table 1 for separate derived areal potential | supports | Table 2 reports mean net oxygen exchange in the combined root and rhizome compartment, in µmol O₂ g⁻¹ dry weight h⁻¹ (±SE). Sandbar plants shifted from +10.3 ± 0.9 in May to −5.6 ± 0.9 in August. Deep plants shifted from +10.0 to −3.1. At Mid, May exchange was −2.8 ± 1.9 and Figure 8b shows the maximum positive exchange in August. These seasonal differences are descriptive. Table 2 supplies neither individual plant counts nor a within-station significance test. |
| E4 | https://doi.org/10.1016/0304-3770(91)90090-R; Methods, pp. 111–112, and Figs. 1–2, pp. 114–115 | supports | In a separate arm, Potamogeton perfoliatus from upper Chesapeake estuarine ponds established roots and rhizomes in sediment chambers. The investigators located the rhizomes and measured oxygen in the adjacent porewater. Figure 1 shows sediment profiles on 8 and 22 June. Figure 2 used agar. Each profile contains multiple positions around the same rhizome. |
| E5 | https://doi.org/10.1016/0304-3770(91)90090-R; Figs. 3–5 and Results, pp. 114–117 | supports | In Figure 3b, oxygen at 5 mm sediment depth near a Potamogeton rhizome began falling about two minutes after chamber darkening. Figure 4 follows depth profiles in the light and at 5, 22 and 35 minutes of darkness. After illumination, Figure 5 records the strongest signal 0.5 mm from the rhizome at 5–15 minutes and an approach to steady oxygen after about 30 minutes. These were repeated measurements in sediment chambers. The published series does not enumerate independent plants for the profiles. |

## Limits And Additional Notes

- The eelgrass measurements integrate the roots and rhizomes of plants from three positions in one estuarine bed. The article gives standard errors but no plant count in Table 2 or test of the seasonal comparisons.
- Porewater time courses sampled sediment beside Potamogeton rhizomes. Positions and times repeat within chamber observations. The measurements give dissolved oxygen rather than independent estimates of plant, sediment or microbial respiration.
- The 63–188 µM surface range in the paper combines sediment and agar profiles. Table 1 scales measured and estimated quantities to area. Neither quantity is encoded as a sediment-only observation.
- The BacDive union retains its reviewed definition and 647 strain attestations. The physiological studies are independent evidence for particular plant-associated environments.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T081833Z-chesapeake-submerged-plant-root-rhizome-oxygen
kind: record
repository: CultureBotAI/HabitatMech
title: Oxygen exchange by submerged roots and rhizomes in Chesapeake Bay plants
started_at: '2026-12-19T08:15:35.442822Z'
finished_at: '2026-12-19T08:18:33.754915Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original split-chamber table, station-specific
    seasonality and sediment figures. The separately published root-tip maps were
    checked against the other owner.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Eelgrass roots and rhizomes exchanged oxygen with surrounding water, with
  the sign of net exchange changing between May and August at two stations. In a separate
  chamber experiment, oxygen in sediment next to pondweed rhizomes began declining
  about two minutes after darkening.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/root_rhizome.yaml
    sha256: 557fce5d2daf6242c18af3ce2ccf4b62c648d89fe47e116e5e41f8804482774b
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
targets:
- target_id: habitatmech:BACDIVE.7945156e00
  label: root- or rhizome-associated environment
  path: data/habitats/host_associated/root_rhizome.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/root_rhizome.yaml
    role: Authoritative study graph
scope:
  description: Two physical measurements on living plants from Chesapeake Bay, one
    from attached roots and rhizomes together and the other from adjacent sediment.
  selection: The two prior graphs describe separate root or rhizome experiments. The
    union also covers material associated with both organs. These experiments report
    the physical oxygen response for that combined compartment and for sediment directly
    alongside identified rhizomes.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:BACDIVE.7945156e00
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/root_rhizome.yaml
  locator: Reviewed root-or-rhizome environment, BacDive Root-Rhizome source row and
    two earlier native graphs
  summary: The native union includes either associated compartment. Its source count
    is 647 strains. Its two existing graphs describe separate prior studies.
  snapshot_sha256: 557fce5d2daf6242c18af3ce2ccf4b62c648d89fe47e116e5e41f8804482774b
  accessed_at: '2026-12-19T08:18:33.754915Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/0304-3770(91)90090-R
  locator: Methods, printed pp. 112–113, field transect and two-compartment chamber
  summary: At Vaucluse Shores in lower Chesapeake Bay, Zostera marina came from three
    positions along one transect across an eelgrass bed. The investigators retained
    attached roots and rhizomes together in the dark lower water compartment of a
    split chamber. They measured changes in its dissolved oxygen while the shoots
    above were illuminated. The chamber integrates exchange across both organs.
  snapshot_sha256: e64a94c006d8f9a1687501ef80afca79a2335463d9ad36989d0ce5694fd32021
  accessed_at: '2026-12-19T08:18:33.754915Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/0304-3770(91)90090-R
  locator: Table 2, p. 122; Fig. 8b and accompanying Results, pp. 121–123; Table 1
    for separate derived areal potential
  summary: Table 2 reports mean net oxygen exchange in the combined root and rhizome
    compartment, in µmol O₂ g⁻¹ dry weight h⁻¹ (±SE). Sandbar plants shifted from
    +10.3 ± 0.9 in May to −5.6 ± 0.9 in August. Deep plants shifted from +10.0 to
    −3.1. At Mid, May exchange was −2.8 ± 1.9 and Figure 8b shows the maximum positive
    exchange in August. These seasonal differences are descriptive. Table 2 supplies
    neither individual plant counts nor a within-station significance test.
  snapshot_sha256: e64a94c006d8f9a1687501ef80afca79a2335463d9ad36989d0ce5694fd32021
  accessed_at: '2026-12-19T08:18:33.754915Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/0304-3770(91)90090-R
  locator: Methods, pp. 111–112, and Figs. 1–2, pp. 114–115
  summary: In a separate arm, Potamogeton perfoliatus from upper Chesapeake estuarine
    ponds established roots and rhizomes in sediment chambers. The investigators located
    the rhizomes and measured oxygen in the adjacent porewater. Figure 1 shows sediment
    profiles on 8 and 22 June. Figure 2 used agar. Each profile contains multiple
    positions around the same rhizome.
  snapshot_sha256: e64a94c006d8f9a1687501ef80afca79a2335463d9ad36989d0ce5694fd32021
  accessed_at: '2026-12-19T08:18:33.754915Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/0304-3770(91)90090-R
  locator: Figs. 3–5 and Results, pp. 114–117
  summary: In Figure 3b, oxygen at 5 mm sediment depth near a Potamogeton rhizome
    began falling about two minutes after chamber darkening. Figure 4 follows depth
    profiles in the light and at 5, 22 and 35 minutes of darkness. After illumination,
    Figure 5 records the strongest signal 0.5 mm from the rhizome at 5–15 minutes
    and an approach to steady oxygen after about 30 minutes. These were repeated measurements
    in sediment chambers. The published series does not enumerate independent plants
    for the profiles.
  snapshot_sha256: e64a94c006d8f9a1687501ef80afca79a2335463d9ad36989d0ce5694fd32021
  accessed_at: '2026-12-19T08:18:33.754915Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/root_rhizome.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.7945156e00
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/chesapeake-submerged-plant-root-rhizome-oxygen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.7945156e00
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/chesapeake-submerged-plant-root-rhizome-oxygen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/chesapeake-submerged-plant-root-rhizome-oxygen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.7945156e00
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Oxygen exchange by submerged roots and rhizomes in Chesapeake Bay plants
  outcome: supported
  summary: At Vaucluse Shores in lower Chesapeake Bay, Zostera marina came from three
    positions along one transect across an eelgrass bed. The investigators retained
    attached roots and rhizomes together in the dark lower water compartment of a
    split chamber. They measured changes in its dissolved oxygen while the shoots
    above were illuminated. The chamber integrates exchange across both organs. Table
    2 reports mean net oxygen exchange in the combined root and rhizome compartment,
    in µmol O₂ g⁻¹ dry weight h⁻¹ (±SE). Sandbar plants shifted from +10.3 ± 0.9 in
    May to −5.6 ± 0.9 in August. Deep plants shifted from +10.0 to −3.1. At Mid, May
    exchange was −2.8 ± 1.9 and Figure 8b shows the maximum positive exchange in August.
    These seasonal differences are descriptive. Table 2 supplies neither individual
    plant counts nor a within-station significance test. In a separate arm, Potamogeton
    perfoliatus from upper Chesapeake estuarine ponds established roots and rhizomes
    in sediment chambers. The investigators located the rhizomes and measured oxygen
    in the adjacent porewater. Figure 1 shows sediment profiles on 8 and 22 June.
    Figure 2 used agar. Each profile contains multiple positions around the same rhizome.
    In Figure 3b, oxygen at 5 mm sediment depth near a Potamogeton rhizome began falling
    about two minutes after chamber darkening. Figure 4 follows depth profiles in
    the light and at 5, 22 and 35 minutes of darkness. After illumination, Figure
    5 records the strongest signal 0.5 mm from the rhizome at 5–15 minutes and an
    approach to steady oxygen after about 30 minutes. These were repeated measurements
    in sediment chambers. The published series does not enumerate independent plants
    for the profiles.
  target_ids:
  - habitatmech:BACDIVE.7945156e00
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: chesapeake-submerged-plant-root-rhizome-oxygen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The root–rhizome union lacks a measured physical response for its combined
    belowground compartment
  description: Eelgrass roots and rhizomes exchanged oxygen with surrounding water,
    with the sign of net exchange changing between May and August at two stations.
    In a separate chamber experiment, oxygen in sediment next to pondweed rhizomes
    began declining about two minutes after darkening.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:BACDIVE.7945156e00
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/root_rhizome.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add a separate study graph on belowground oxygen exchange and the local
    sediment response to changes in light.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the two earlier graphs and all eight edges.
  - Verify the station-specific oxygen exchange sign and uncertainty against the combined
    water chamber.
  - Preserve the distinct species and local sediment measurement with its timing and
    replication limits.
  target_ids:
  - habitatmech:BACDIVE.7945156e00
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/root_rhizome.yaml
    role: Authoritative study graph
limitations:
- The eelgrass measurements integrate the roots and rhizomes of plants from three
  positions in one estuarine bed. The article gives standard errors but no plant count
  in Table 2 or test of the seasonal comparisons.
- Porewater time courses sampled sediment beside Potamogeton rhizomes. Positions and
  times repeat within chamber observations. The measurements give dissolved oxygen
  rather than independent estimates of plant, sediment or microbial respiration.
- The 63–188 µM surface range in the paper combines sediment and agar profiles. Table
  1 scales measured and estimated quantities to area. Neither quantity is encoded
  as a sediment-only observation.
- The BacDive union retains its reviewed definition and 647 strain attestations. The
  physiological studies are independent evidence for particular plant-associated environments.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: follows_up
```
