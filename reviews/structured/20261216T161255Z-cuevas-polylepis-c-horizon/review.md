# Field depth and estimated volumetric strain of C horizons in Ecuadorian Polylepis forest

- Review: 20261216T161255Z-cuevas-polylepis-c-horizon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T16:11:45.549415Z
- Finished UTC: 2026-12-16T16:12:55.400624Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Under native Polylepis forest, the C horizon lay deeper at the toeslope than at the shoulder and backslope of both surveyed hillslopes. A titanium and bulk-density calculation for one toeslope gave a higher estimated volumetric strain in its C horizon than in the overlying CA horizon.

## Scope And Provenance

Six field profiles from two Polylepis forest hillslopes in the Cuevas catchment, with the estimated strain contrast confined to one toeslope profile.

Selection: Frozen GOLD ecosystem node 6022 identifies the C horizon in tropical forest soil. Molina et al. name the forest cover, identify each genetic C horizon in a pit and give its field depth. Intact bedrock, other vegetation in the catchment, and the transitional CA horizon alone would not establish this identity. The new profiles provide independent examples and do not identify the original GOLD material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 05ba4506ecc7375e0c19a0248781ea4fab390a66.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c1dd680dc7 | data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml | generated | tropical forest soil C horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |

## Scientific And Domain Assessments

### Field position of the tropical forest C horizon and a toeslope estimate of relative volume change

evidence: supported. Targets: habitatmech:GOLD.c1dd680dc7.

In the Cuevas catchment of the tropical high Andes in Ecuador, Molina et al. sampled two hillslopes bearing native Polylepis forest. They excavated one pit at each shoulder, backslope and toeslope on each hillslope (FR2 and FR3) and described and sampled the soils by genetic horizon. Forest patches occupied part of a landscape containing other vegetation. Depth from the surface to the top of the C horizon was 50, 55 and 93 cm at the shoulder, backslope and toeslope on FR2. At the corresponding positions on FR3 it was 60, 45 and 65 cm. Each toeslope had the deepest boundary within its own hillslope. The ordering of the other two positions differed. Table 1 reports individual pits. These depths locate the C horizon within the field profiles. At the FR2 forest toeslope, the authors estimated dimensionless volumetric strain near zero in the transitional CA horizon (about 73–93 cm) and about +1.3 in C (about 93–113 cm), read from the dashed profile in Fig. 2a. The estimate combines measured horizon bulk density and Ti concentration with reference values for the parent andesite. Positive values represent estimated expansion relative to that reference. These two horizon estimates describe one pit.

## Findings

### F1: Two Cuevas forest catenas supply a separate comparison of named C horizons

minor / open / confirmed; issue key: cuevas-polylepis-c-horizon.

In the Cuevas catchment of the tropical high Andes in Ecuador, Molina et al. sampled two hillslopes bearing native Polylepis forest. They excavated one pit at each shoulder, backslope and toeslope on each hillslope (FR2 and FR3) and described and sampled the soils by genetic horizon. Forest patches occupied part of a landscape containing other vegetation. Depth from the surface to the top of the C horizon was 50, 55 and 93 cm at the shoulder, backslope and toeslope on FR2. At the corresponding positions on FR3 it was 60, 45 and 65 cm. Each toeslope had the deepest boundary within its own hillslope. The ordering of the other two positions differed. Table 1 reports individual pits. These depths locate the C horizon within the field profiles. At the FR2 forest toeslope, the authors estimated dimensionless volumetric strain near zero in the transitional CA horizon (about 73–93 cm) and about +1.3 in C (about 93–113 cm), read from the dashed profile in Fig. 2a. The estimate combines measured horizon bulk density and Ti concentration with reference values for the parent andesite. Positive values represent estimated expansion relative to that reference. These two horizon estimates describe one pit.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Cuevas forest field depths and single-profile estimate of volumetric strain.

- Verify each pit’s forest cover, slope position and sampling by genetic horizon.
- Read the six unaveraged field depths in Table 1; exclude profile-wide means.
- Read the dashed FR2 toeslope profile in Figure 2a and check its Ti/density estimate against equation 1. Preserve earlier findings and the existing infiltration study.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml; Native identity and source attestation | supports | Frozen GOLD ecosystem node 6022 identifies the C horizon in tropical forest soil. Molina et al. name the forest cover, identify each genetic C horizon in a pit and give its field depth. Intact bedrock, other vegetation in the catchment, and the transitional CA horizon alone would not establish this identity. The new profiles provide independent examples and do not identify the original GOLD material. |
| E2 | https://doi.org/10.1029/2018JF004856; Figure 1 and sections 2.3, 3.1 and 3.2, printed pp. 669–670. Forest cover, selection and genetic-horizon sampling. | supports | In the Cuevas catchment of the tropical high Andes in Ecuador, Molina et al. sampled two hillslopes bearing native Polylepis forest. They excavated one pit at each shoulder, backslope and toeslope on each hillslope (FR2 and FR3) and described and sampled the soils by genetic horizon. Forest patches occupied part of a landscape containing other vegetation. |
| E3 | https://doi.org/10.1029/2018JF004856; Table 1, printed p. 672. FR2 and FR3 forest rows and definition of SD in footnote. | supports | Depth from the surface to the top of the C horizon was 50, 55 and 93 cm at the shoulder, backslope and toeslope on FR2. At the corresponding positions on FR3 it was 60, 45 and 65 cm. Each toeslope had the deepest boundary within its own hillslope. The ordering of the other two positions differed. Table 1 reports individual pits. These depths locate the C horizon within the field profiles. |
| E4 | https://doi.org/10.1029/2018JF004856; Section 3.3, equation 1, printed p. 671, and Figure 2a, p. 673, dashed FR2 Lower profile. Table 1 locates C at 93 cm. | supports | At the FR2 forest toeslope, the authors estimated dimensionless volumetric strain near zero in the transitional CA horizon (about 73–93 cm) and about +1.3 in C (about 93–113 cm), read from the dashed profile in Fig. 2a. The estimate combines measured horizon bulk density and Ti concentration with reference values for the parent andesite. Positive values represent estimated expansion relative to that reference. These two horizon estimates describe one pit. |

## Limits And Additional Notes

- Two selected forest hillslopes in one catchment supplied six nested profile observations. Slope position was not assigned. These data do not measure sediment transport, a rate of deepening or a causal effect of slope position.
- The SD column is soil depth to C. Other Table 1 physicochemical values are depth-weighted profile summaries. Pit depth, rock depth and the sampled C boundary are distinct; rising water prevented access to bedrock in some pits.
- The strain estimate for one forest toeslope uses the authors’ Ti-based mass balance and a regional reference density for parent andesite. No change in volume was monitored through time. The Fig. 2 values are approximate and show no pit-level uncertainty bars.
- The grass and cushion-plant profiles and results pooling vegetation types are outside the graph. Separate lab or field mechanisms for the older joint Amazonian C/E evidence finding remain unresolved.
- Frozen GOLD ecosystem node 6022 identifies the C horizon in tropical forest soil. Molina et al. name the forest cover, identify each genetic C horizon in a pit and give its field depth. Intact bedrock, other vegetation in the catchment, and the transitional CA horizon alone would not establish this identity. The new profiles provide independent examples and do not identify the original GOLD material.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T161255Z-cuevas-polylepis-c-horizon
kind: record
repository: CultureBotAI/HabitatMech
title: Field depth and estimated volumetric strain of C horizons in Ecuadorian Polylepis
  forest
started_at: '2026-12-16T16:11:45.549415Z'
finished_at: '2026-12-16T16:12:55.400624Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the full published article, genetic-horizon sampling,
    all six forest rows in Table 1 and the labelled forest profile in Figure 2a against
    an independent reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Under native Polylepis forest, the C horizon lay deeper at the toeslope than
  at the shoulder and backslope of both surveyed hillslopes. A titanium and bulk-density
  calculation for one toeslope gave a higher estimated volumetric strain in its C
  horizon than in the overlying CA horizon.
source:
  git_revision: 05ba4506ecc7375e0c19a0248781ea4fab390a66
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
    sha256: d36aedf4a450b4f1440368eb50ffd4eae9830f2ff4eff27a1ee3ec63b1456ce5
    role: target
  - path: reviews/structured/20261211T043621Z-tropical-ec-horizons-applied-identity/review.yaml
    sha256: 703106d00ce4433a13bd97a61cbcfa11fcca2a2dcb7bbf1e4891fb2388aa2c3f
    role: context
  - path: reviews/structured/20261212T022114Z-tropical-ce-horizons-bounded-evidence/review.yaml
    sha256: ac2a4b8a8b2b23b0f43d42f2d91870ba67d4836e24f151c15496656ef250602f
    role: context
  - path: reviews/structured/20261215T103553Z-c-horizon-substratum--d00dc028-post-seven-proposal/review.yaml
    sha256: 0bd039c7b14bc8419cc1f98e320c68a799082fc282dc04c5ea54b404b24938bb
    role: context
targets:
- target_id: habitatmech:GOLD.c1dd680dc7
  label: tropical forest soil C horizon
  path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
scope:
  description: Six field profiles from two Polylepis forest hillslopes in the Cuevas
    catchment, with the estimated strain contrast confined to one toeslope profile.
  selection: Frozen GOLD ecosystem node 6022 identifies the C horizon in tropical
    forest soil. Molina et al. name the forest cover, identify each genetic C horizon
    in a pit and give its field depth. Intact bedrock, other vegetation in the catchment,
    and the transitional CA horizon alone would not establish this identity. The new
    profiles provide independent examples and do not identify the original GOLD material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c1dd680dc7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  locator: Native identity and source attestation
  summary: Frozen GOLD ecosystem node 6022 identifies the C horizon in tropical forest
    soil. Molina et al. name the forest cover, identify each genetic C horizon in
    a pit and give its field depth. Intact bedrock, other vegetation in the catchment,
    and the transitional CA horizon alone would not establish this identity. The new
    profiles provide independent examples and do not identify the original GOLD material.
  snapshot_sha256: d36aedf4a450b4f1440368eb50ffd4eae9830f2ff4eff27a1ee3ec63b1456ce5
  accessed_at: '2026-12-16T16:12:55.400624Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2018JF004856
  locator: Figure 1 and sections 2.3, 3.1 and 3.2, printed pp. 669–670. Forest cover,
    selection and genetic-horizon sampling.
  summary: In the Cuevas catchment of the tropical high Andes in Ecuador, Molina et
    al. sampled two hillslopes bearing native Polylepis forest. They excavated one
    pit at each shoulder, backslope and toeslope on each hillslope (FR2 and FR3) and
    described and sampled the soils by genetic horizon. Forest patches occupied part
    of a landscape containing other vegetation.
  snapshot_sha256: 6180491bdebd6b9fe627f4b0dcb97a8eb61d310802ff56ae74dd1c083b550be7
  accessed_at: '2026-12-16T16:12:55.400624Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2018JF004856
  locator: Table 1, printed p. 672. FR2 and FR3 forest rows and definition of SD in
    footnote.
  summary: Depth from the surface to the top of the C horizon was 50, 55 and 93 cm
    at the shoulder, backslope and toeslope on FR2. At the corresponding positions
    on FR3 it was 60, 45 and 65 cm. Each toeslope had the deepest boundary within
    its own hillslope. The ordering of the other two positions differed. Table 1 reports
    individual pits. These depths locate the C horizon within the field profiles.
  snapshot_sha256: 61c0b54b3e890688cbfd277493b0fedce564074e3c7ab484c6467ff14d904d76
  accessed_at: '2026-12-16T16:12:55.400624Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1029/2018JF004856
  locator: Section 3.3, equation 1, printed p. 671, and Figure 2a, p. 673, dashed
    FR2 Lower profile. Table 1 locates C at 93 cm.
  summary: At the FR2 forest toeslope, the authors estimated dimensionless volumetric
    strain near zero in the transitional CA horizon (about 73–93 cm) and about +1.3
    in C (about 93–113 cm), read from the dashed profile in Fig. 2a. The estimate
    combines measured horizon bulk density and Ti concentration with reference values
    for the parent andesite. Positive values represent estimated expansion relative
    to that reference. These two horizon estimates describe one pit.
  snapshot_sha256: 7524bfe165b05d8b6f7aaede668375b8503de4a68182f540d0366a62c8d82d5c
  accessed_at: '2026-12-16T16:12:55.400624Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cuevas-polylepis-c-horizon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cuevas-polylepis-c-horizon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cuevas-polylepis-c-horizon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field position of the tropical forest C horizon and a toeslope estimate of
    relative volume change
  outcome: supported
  summary: In the Cuevas catchment of the tropical high Andes in Ecuador, Molina et
    al. sampled two hillslopes bearing native Polylepis forest. They excavated one
    pit at each shoulder, backslope and toeslope on each hillslope (FR2 and FR3) and
    described and sampled the soils by genetic horizon. Forest patches occupied part
    of a landscape containing other vegetation. Depth from the surface to the top
    of the C horizon was 50, 55 and 93 cm at the shoulder, backslope and toeslope
    on FR2. At the corresponding positions on FR3 it was 60, 45 and 65 cm. Each toeslope
    had the deepest boundary within its own hillslope. The ordering of the other two
    positions differed. Table 1 reports individual pits. These depths locate the C
    horizon within the field profiles. At the FR2 forest toeslope, the authors estimated
    dimensionless volumetric strain near zero in the transitional CA horizon (about
    73–93 cm) and about +1.3 in C (about 93–113 cm), read from the dashed profile
    in Fig. 2a. The estimate combines measured horizon bulk density and Ti concentration
    with reference values for the parent andesite. Positive values represent estimated
    expansion relative to that reference. These two horizon estimates describe one
    pit.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: cuevas-polylepis-c-horizon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Two Cuevas forest catenas supply a separate comparison of named C horizons
  description: In the Cuevas catchment of the tropical high Andes in Ecuador, Molina
    et al. sampled two hillslopes bearing native Polylepis forest. They excavated
    one pit at each shoulder, backslope and toeslope on each hillslope (FR2 and FR3)
    and described and sampled the soils by genetic horizon. Forest patches occupied
    part of a landscape containing other vegetation. Depth from the surface to the
    top of the C horizon was 50, 55 and 93 cm at the shoulder, backslope and toeslope
    on FR2. At the corresponding positions on FR3 it was 60, 45 and 65 cm. Each toeslope
    had the deepest boundary within its own hillslope. The ordering of the other two
    positions differed. Table 1 reports individual pits. These depths locate the C
    horizon within the field profiles. At the FR2 forest toeslope, the authors estimated
    dimensionless volumetric strain near zero in the transitional CA horizon (about
    73–93 cm) and about +1.3 in C (about 93–113 cm), read from the dashed profile
    in Fig. 2a. The estimate combines measured horizon bulk density and Ti concentration
    with reference values for the parent andesite. Positive values represent estimated
    expansion relative to that reference. These two horizon estimates describe one
    pit.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Cuevas forest field depths and single-profile estimate of
    volumetric strain.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify each pit’s forest cover, slope position and sampling by genetic horizon.
  - Read the six unaveraged field depths in Table 1; exclude profile-wide means.
  - Read the dashed FR2 toeslope profile in Figure 2a and check its Ti/density estimate
    against equation 1. Preserve earlier findings and the existing infiltration study.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
limitations:
- Two selected forest hillslopes in one catchment supplied six nested profile observations.
  Slope position was not assigned. These data do not measure sediment transport, a
  rate of deepening or a causal effect of slope position.
- The SD column is soil depth to C. Other Table 1 physicochemical values are depth-weighted
  profile summaries. Pit depth, rock depth and the sampled C boundary are distinct;
  rising water prevented access to bedrock in some pits.
- The strain estimate for one forest toeslope uses the authors’ Ti-based mass balance
  and a regional reference density for parent andesite. No change in volume was monitored
  through time. The Fig. 2 values are approximate and show no pit-level uncertainty
  bars.
- The grass and cushion-plant profiles and results pooling vegetation types are outside
  the graph. Separate lab or field mechanisms for the older joint Amazonian C/E evidence
  finding remain unresolved.
- Frozen GOLD ecosystem node 6022 identifies the C horizon in tropical forest soil.
  Molina et al. name the forest cover, identify each genetic C horizon in a pit and
  give its field depth. Intact bedrock, other vegetation in the catchment, and the
  transitional CA horizon alone would not establish this identity. The new profiles
  provide independent examples and do not identify the original GOLD material.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T103553Z-c-horizon-substratum--d00dc028-post-seven-proposal
  relationship: The Monteverde water-application experiment measured wetting inside
    a gravelly C layer. The Ecuadorian survey instead located named C horizons in
    six sampled native-forest profiles and estimated relative deformation within one
    profile. It leaves the joint C/E microbial evidence finding, earlier identity
    work, and the independent E-horizon owner untouched.
```
