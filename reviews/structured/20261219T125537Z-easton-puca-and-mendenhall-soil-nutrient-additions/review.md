# Nutrient additions and microbial respiration in Easton, Mendenhall and Puca forefield soils

- Review: 20261219T125537Z-easton-puca-and-mendenhall-soil-nutrient-additions
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T12:53:22.118866Z
- Finished UTC: 2026-12-19T12:55:37.715649Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The identity of the added nutrient changed which forefield soils released more CO₂. In the youngest soil, N alone gave the highest response at Easton, N+P exceeded P alone at Mendenhall, and P and N+P exceeded N at Puca. The response to P declined across the Puca field sequence.

## Scope And Provenance

Castle et al. sampled three glacier forefields: Easton in Washington, Mendenhall in Alaska and Puca in Peru. In each field sequence, transect 1 represented 0–1-year-old soil, transect 2 approximately 5-year-old soil, transect 3 soil with biological crust cover, and transect 4 soil with 25–50% plant cover. Reported field means are based on three samples per transect.

Selection: GOLD 4744 maps Environmental &gt; Terrestrial &gt; Soil &gt; Glacier to a soil associated with a glacier or its forefield. The sampled material in this study was soil in three recently deglaciated forefields. The ten native organism assertions remain a separate evidence count.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bee61ac0ea48a829adce6f22c52fa537658d237c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.72c624d166 | data/habitats/terrestrial/glacier__8fd0a16a.yaml | generated | glacial soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.72c624d166 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.72c624d166 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.72c624d166 | The native validation passed. |

## Scientific And Domain Assessments

### Nutrient additions and microbial respiration in Easton, Mendenhall and Puca forefield soils

evidence: supported. Targets: habitatmech:GOLD.72c624d166.

Castle et al. sampled three glacier forefields: Easton in Washington, Mendenhall in Alaska and Puca in Peru. In each field sequence, transect 1 represented 0–1-year-old soil, transect 2 approximately 5-year-old soil, transect 3 soil with biological crust cover, and transect 4 soil with 25–50% plant cover. Reported field means are based on three samples per transect. The microcosm experiment measured heterotrophic soil respiration after additions of N, P or both. Figure 3 expresses CO₂ produced after each addition as a ratio to CO₂ in the corresponding no-nutrient control. Bars give mean ratios ±1 SE (n=3). Letters compare the three nutrient additions within each site and transect (P&lt;0.05). Table 1 reports a site-by-addition interaction (F₄,₇₂=29.79, P&lt;0.0001) and a nonsignificant overall transect-by-addition-by-site interaction (P=0.054). In 0–1-year-old Easton soil, the N, P and N+P mean respiration ratios were approximately 2.7, 1.0 and 1.45 against the no-addition control. N alone had a higher ratio than either other addition (letters a, b, b). At 25–50% plant cover the respective ratios were approximately 8.2, 1.7 and 5.1 (a, b, a). The Easton addition effect was F₂,₂₄=65.76, P&lt;0.0001 (Table 1). Values are estimates from Figure 3. In 0–1-year-old Mendenhall soil, N, P and N+P gave approximately 1.15, 0.68 and 2.1 times control CO₂ (letters ab, b, a). N+P differed from P alone, and N alone shared a group with each. At the biological-crust transect the three ratios were approximately 1.45, 0.65 and 2.4 (b, c, a). Table 1 gives an addition effect (F₂,₂₄=29.60, P=0.0001) and no significant transect-by-addition interaction (P=0.35). Ratios are Figure 3 estimates. Across the four Puca transects, mean N/P/N+P respiration ratios were approximately 1.45/5.4/9.1, 1.4/2.6/2.9, 0.95/1.45/1.7 and 0.85/1.35/1.6. P alone and N+P shared the higher group at every transect (b, a, a in N/P/N+P order). Table 1 gives an addition effect (F₂,₂₄=27.12, P&lt;0.0001) and a transect-by-addition interaction (F₆,₂₄=2.58, P=0.044). Figure 3 measures a microcosm control-normalized CO₂ response from these field-collected soils. Supplementary Table S1 gives microbial biomass C in µg C per g soil, as means ±1 SE. From the youngest to the plant-covered field transect these values went from 40.96±3.41 to 90.24±9.98 at Easton (letters a, b), from 59.70±9.27 to 106.22±30.51 at Mendenhall (ab, b), and from 66.22±12.11 to 201.61±63.51 at Puca (ab, b). Only the Easton endpoints have different statistical groups. These biomass measurements describe the field transects before the laboratory comparison.

## Findings

### F1: The soil record lacks a three-glacier comparison of experimental nutrient limitation

minor / open / confirmed; issue key: easton-puca-and-mendenhall-soil-nutrient-additions.

The original combined controlled microcosm respiration ratios with field biomass measurements across three glacier forefields and four stages.

## Recommended Actions And Acceptance Checks

### ACT1

Append the field microbial biomass observations and the control-normalized CO₂ responses of Easton, Mendenhall and Puca forefield soils.

- Preserve all three earlier graphs and the ten source assertions.
- Check the site and treatment ordering, relative units, graph precision and per-stage test scope.
- Distinguish the collected soils and their field measurements from the microcosm responses and the separate Puca field fertilization experiment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/glacier__8fd0a16a.yaml; GOLD ecosystem 4744 and habitat definition | supports | GOLD 4744 maps Environmental &gt; Terrestrial &gt; Soil &gt; Glacier to a soil associated with a glacier or its forefield. The sampled material in this study was soil in three recently deglaciated forefields. The ten native organism assertions remain a separate evidence count. |
| E2 | doi:10.1007/s00442-017-3965-6; Journal Figure 3, printed three panels | supports | In 0–1-year-old Easton soil, the N, P and N+P mean respiration ratios were approximately 2.7, 1.0 and 1.45 against the no-addition control. N alone had a higher ratio than either other addition (letters a, b, b). At 25–50% plant cover the respective ratios were approximately 8.2, 1.7 and 5.1 (a, b, a). The Easton addition effect was F₂,₂₄=65.76, P&lt;0.0001 (Table 1). Values are estimates from Figure 3. In 0–1-year-old Mendenhall soil, N, P and N+P gave approximately 1.15, 0.68 and 2.1 times control CO₂ (letters ab, b, a). N+P differed from P alone, and N alone shared a group with each. At the biological-crust transect the three ratios were approximately 1.45, 0.65 and 2.4 (b, c, a). Table 1 gives an addition effect (F₂,₂₄=29.60, P=0.0001) and no significant transect-by-addition interaction (P=0.35). Ratios are Figure 3 estimates. Across the four Puca transects, mean N/P/N+P respiration ratios were approximately 1.45/5.4/9.1, 1.4/2.6/2.9, 0.95/1.45/1.7 and 0.85/1.35/1.6. P alone and N+P shared the higher group at every transect (b, a, a in N/P/N+P order). Table 1 gives an addition effect (F₂,₂₄=27.12, P&lt;0.0001) and a transect-by-addition interaction (F₆,₂₄=2.58, P=0.044). Figure 3 measures a microcosm control-normalized CO₂ response from these field-collected soils. |
| E3 | doi:10.1007/s00442-017-3965-6; Journal Figure 3 caption: numerator, denominator, SEM, n and comparison set | supports | The microcosm experiment measured heterotrophic soil respiration after additions of N, P or both. Figure 3 expresses CO₂ produced after each addition as a ratio to CO₂ in the corresponding no-nutrient control. Bars give mean ratios ±1 SE (n=3). Letters compare the three nutrient additions within each site and transect (P&lt;0.05). Table 1 reports a site-by-addition interaction (F₄,₇₂=29.79, P&lt;0.0001) and a nonsignificant overall transect-by-addition-by-site interaction (P=0.054). |
| E4 | doi:10.1007/s00442-017-3965-6; Table 1, full model and three site-specific ANOVAs | supports | The Easton transect-by-addition row prints F=2.23 with 6 and 24 degrees of freedom and P=0.75. The F statistic gives approximately P=0.075. Both values imply a nonsignificant interaction at 0.05. The microcosm experiment measured heterotrophic soil respiration after additions of N, P or both. Figure 3 expresses CO₂ produced after each addition as a ratio to CO₂ in the corresponding no-nutrient control. Bars give mean ratios ±1 SE (n=3). Letters compare the three nutrient additions within each site and transect (P&lt;0.05). Table 1 reports a site-by-addition interaction (F₄,₇₂=29.79, P&lt;0.0001) and a nonsignificant overall transect-by-addition-by-site interaction (P=0.054). |
| E5 | doi:10.1007/s00442-017-3965-6; Supplementary Table S1, microbial biomass C rows, four transects at each glacier | supports | Supplementary Table S1 gives microbial biomass C in µg C per g soil, as means ±1 SE. From the youngest to the plant-covered field transect these values went from 40.96±3.41 to 90.24±9.98 at Easton (letters a, b), from 59.70±9.27 to 106.22±30.51 at Mendenhall (ab, b), and from 66.22±12.11 to 201.61±63.51 at Puca (ab, b). Only the Easton endpoints have different statistical groups. These biomass measurements describe the field transects before the laboratory comparison. |
| E6 | doi:10.1007/s00442-017-3965-6; Figure 1e–f and caption, field material and n | supports | Castle et al. sampled three glacier forefields: Easton in Washington, Mendenhall in Alaska and Puca in Peru. In each field sequence, transect 1 represented 0–1-year-old soil, transect 2 approximately 5-year-old soil, transect 3 soil with biological crust cover, and transect 4 soil with 25–50% plant cover. Reported field means are based on three samples per transect. |
| E7 | reviews/structured/20261217T111128Z-damma-glacial-soil-microbial-biomass/review.yaml; Damma field microbial measurements | supports | The earlier Damma field graph has different sites and measurements. |

## Limits And Additional Notes

- The four field stages within one forefield per glacier form spatial chronosequences. Age, soil and vegetation covary. Three field samples per transect and three observations per treatment ratio do not establish triplicate glaciers. The accessible original locators do not identify individual sample-to-vessel assignments.
- Figure 3 assigns letters among the three nutrient additions. It gives no separate test of each ratio against 1. Its three panels have different vertical scales, and all graph-derived magnitudes are approximate.
- The Easton transect-by-addition row prints F=2.23 with 6 and 24 degrees of freedom and P=0.75. The F statistic gives approximately P=0.075. Both values imply a nonsignificant interaction at 0.05.
- The Puca site also appears in a distinct field-fertilization experiment on soil community composition and primary production. Those field outcomes do not provide observations or independent replicates for the present microcosms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T125537Z-easton-puca-and-mendenhall-soil-nutrient-additions
kind: record
repository: CultureBotAI/HabitatMech
title: Nutrient additions and microbial respiration in Easton, Mendenhall and Puca
  forefield soils
started_at: '2026-12-19T12:53:22.118866Z'
finished_at: '2026-12-19T12:55:37.715649Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original journal figure and its caption, Table 1 and
    field Supplement Table S1. Compared approximate graph readings with the independently
    checked first-stage means and all four Puca groups.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The identity of the added nutrient changed which forefield soils released
  more CO₂. In the youngest soil, N alone gave the highest response at Easton, N+P
  exceeded P alone at Mendenhall, and P and N+P exceeded N at Puca. The response to
  P declined across the Puca field sequence.
source:
  git_revision: bee61ac0ea48a829adce6f22c52fa537658d237c
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/glacier__8fd0a16a.yaml
    sha256: 6e1d8c60a3d2128a503db1ffd37f186efcf64e5b1d6fd008a4c9a4751e7067eb
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T111128Z-damma-glacial-soil-microbial-biomass/review.yaml
    sha256: c4ce71ed10513bb8e44cf9791ecbc173ad700fb4b55c6f22dd9c9b96195abdc0
    role: context
targets:
- target_id: habitatmech:GOLD.72c624d166
  label: glacial soil
  path: data/habitats/terrestrial/glacier__8fd0a16a.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier__8fd0a16a.yaml
    role: Authoritative study graph
scope:
  description: 'Castle et al. sampled three glacier forefields: Easton in Washington,
    Mendenhall in Alaska and Puca in Peru. In each field sequence, transect 1 represented
    0–1-year-old soil, transect 2 approximately 5-year-old soil, transect 3 soil with
    biological crust cover, and transect 4 soil with 25–50% plant cover. Reported
    field means are based on three samples per transect.'
  selection: GOLD 4744 maps Environmental > Terrestrial > Soil > Glacier to a soil
    associated with a glacier or its forefield. The sampled material in this study
    was soil in three recently deglaciated forefields. The ten native organism assertions
    remain a separate evidence count.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.72c624d166
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/glacier__8fd0a16a.yaml
  locator: GOLD ecosystem 4744 and habitat definition
  summary: GOLD 4744 maps Environmental > Terrestrial > Soil > Glacier to a soil associated
    with a glacier or its forefield. The sampled material in this study was soil in
    three recently deglaciated forefields. The ten native organism assertions remain
    a separate evidence count.
  snapshot_sha256: 6e1d8c60a3d2128a503db1ffd37f186efcf64e5b1d6fd008a4c9a4751e7067eb
  accessed_at: '2026-12-19T12:55:37.715649Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: doi:10.1007/s00442-017-3965-6
  locator: Journal Figure 3, printed three panels
  summary: In 0–1-year-old Easton soil, the N, P and N+P mean respiration ratios were
    approximately 2.7, 1.0 and 1.45 against the no-addition control. N alone had a
    higher ratio than either other addition (letters a, b, b). At 25–50% plant cover
    the respective ratios were approximately 8.2, 1.7 and 5.1 (a, b, a). The Easton
    addition effect was F₂,₂₄=65.76, P<0.0001 (Table 1). Values are estimates from
    Figure 3. In 0–1-year-old Mendenhall soil, N, P and N+P gave approximately 1.15,
    0.68 and 2.1 times control CO₂ (letters ab, b, a). N+P differed from P alone,
    and N alone shared a group with each. At the biological-crust transect the three
    ratios were approximately 1.45, 0.65 and 2.4 (b, c, a). Table 1 gives an addition
    effect (F₂,₂₄=29.60, P=0.0001) and no significant transect-by-addition interaction
    (P=0.35). Ratios are Figure 3 estimates. Across the four Puca transects, mean
    N/P/N+P respiration ratios were approximately 1.45/5.4/9.1, 1.4/2.6/2.9, 0.95/1.45/1.7
    and 0.85/1.35/1.6. P alone and N+P shared the higher group at every transect (b,
    a, a in N/P/N+P order). Table 1 gives an addition effect (F₂,₂₄=27.12, P<0.0001)
    and a transect-by-addition interaction (F₆,₂₄=2.58, P=0.044). Figure 3 measures
    a microcosm control-normalized CO₂ response from these field-collected soils.
  snapshot_sha256: 2a721e3db7b3c74d51616401b2a54dc4e1abf1b8c68f9f14bb6c8e2882e897e2
  accessed_at: '2026-12-19T12:55:37.715649Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: doi:10.1007/s00442-017-3965-6
  locator: 'Journal Figure 3 caption: numerator, denominator, SEM, n and comparison
    set'
  summary: The microcosm experiment measured heterotrophic soil respiration after
    additions of N, P or both. Figure 3 expresses CO₂ produced after each addition
    as a ratio to CO₂ in the corresponding no-nutrient control. Bars give mean ratios
    ±1 SE (n=3). Letters compare the three nutrient additions within each site and
    transect (P<0.05). Table 1 reports a site-by-addition interaction (F₄,₇₂=29.79,
    P<0.0001) and a nonsignificant overall transect-by-addition-by-site interaction
    (P=0.054).
  snapshot_sha256: 5f2c80205b1df3329295c2433a9aa333de0b313584add95188a2ed4d163819aa
  accessed_at: '2026-12-19T12:55:37.715649Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: doi:10.1007/s00442-017-3965-6
  locator: Table 1, full model and three site-specific ANOVAs
  summary: The Easton transect-by-addition row prints F=2.23 with 6 and 24 degrees
    of freedom and P=0.75. The F statistic gives approximately P=0.075. Both values
    imply a nonsignificant interaction at 0.05. The microcosm experiment measured
    heterotrophic soil respiration after additions of N, P or both. Figure 3 expresses
    CO₂ produced after each addition as a ratio to CO₂ in the corresponding no-nutrient
    control. Bars give mean ratios ±1 SE (n=3). Letters compare the three nutrient
    additions within each site and transect (P<0.05). Table 1 reports a site-by-addition
    interaction (F₄,₇₂=29.79, P<0.0001) and a nonsignificant overall transect-by-addition-by-site
    interaction (P=0.054).
  snapshot_sha256: 159c9eae24d94dfb6ff4be3957e71dc5a554802b04f6f26e8e26fe90e1f30d3c
  accessed_at: '2026-12-19T12:55:37.715649Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: doi:10.1007/s00442-017-3965-6
  locator: Supplementary Table S1, microbial biomass C rows, four transects at each
    glacier
  summary: Supplementary Table S1 gives microbial biomass C in µg C per g soil, as
    means ±1 SE. From the youngest to the plant-covered field transect these values
    went from 40.96±3.41 to 90.24±9.98 at Easton (letters a, b), from 59.70±9.27 to
    106.22±30.51 at Mendenhall (ab, b), and from 66.22±12.11 to 201.61±63.51 at Puca
    (ab, b). Only the Easton endpoints have different statistical groups. These biomass
    measurements describe the field transects before the laboratory comparison.
  snapshot_sha256: 4bd9a677ca6d384125ea06be9d0b63490007cba189ff854e4cf63603aaad71eb
  accessed_at: '2026-12-19T12:55:37.715649Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: doi:10.1007/s00442-017-3965-6
  locator: Figure 1e–f and caption, field material and n
  summary: 'Castle et al. sampled three glacier forefields: Easton in Washington,
    Mendenhall in Alaska and Puca in Peru. In each field sequence, transect 1 represented
    0–1-year-old soil, transect 2 approximately 5-year-old soil, transect 3 soil with
    biological crust cover, and transect 4 soil with 25–50% plant cover. Reported
    field means are based on three samples per transect.'
  snapshot_sha256: c5027d806ba0ca785f9c061362ab67e49f2756fec44004ed5e67d2227b23c86e
  accessed_at: '2026-12-19T12:55:37.715649Z'
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261217T111128Z-damma-glacial-soil-microbial-biomass/review.yaml
  locator: Damma field microbial measurements
  summary: The earlier Damma field graph has different sites and measurements.
  snapshot_sha256: c4ce71ed10513bb8e44cf9791ecbc173ad700fb4b55c6f22dd9c9b96195abdc0
  accessed_at: '2026-12-19T12:55:37.715649Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/glacier__8fd0a16a.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72c624d166
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/easton-puca-and-mendenhall-soil-nutrient-additions/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72c624d166
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/easton-puca-and-mendenhall-soil-nutrient-additions/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/easton-puca-and-mendenhall-soil-nutrient-additions/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72c624d166
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nutrient additions and microbial respiration in Easton, Mendenhall and Puca
    forefield soils
  outcome: supported
  summary: 'Castle et al. sampled three glacier forefields: Easton in Washington,
    Mendenhall in Alaska and Puca in Peru. In each field sequence, transect 1 represented
    0–1-year-old soil, transect 2 approximately 5-year-old soil, transect 3 soil with
    biological crust cover, and transect 4 soil with 25–50% plant cover. Reported
    field means are based on three samples per transect. The microcosm experiment
    measured heterotrophic soil respiration after additions of N, P or both. Figure
    3 expresses CO₂ produced after each addition as a ratio to CO₂ in the corresponding
    no-nutrient control. Bars give mean ratios ±1 SE (n=3). Letters compare the three
    nutrient additions within each site and transect (P<0.05). Table 1 reports a site-by-addition
    interaction (F₄,₇₂=29.79, P<0.0001) and a nonsignificant overall transect-by-addition-by-site
    interaction (P=0.054). In 0–1-year-old Easton soil, the N, P and N+P mean respiration
    ratios were approximately 2.7, 1.0 and 1.45 against the no-addition control. N
    alone had a higher ratio than either other addition (letters a, b, b). At 25–50%
    plant cover the respective ratios were approximately 8.2, 1.7 and 5.1 (a, b, a).
    The Easton addition effect was F₂,₂₄=65.76, P<0.0001 (Table 1). Values are estimates
    from Figure 3. In 0–1-year-old Mendenhall soil, N, P and N+P gave approximately
    1.15, 0.68 and 2.1 times control CO₂ (letters ab, b, a). N+P differed from P alone,
    and N alone shared a group with each. At the biological-crust transect the three
    ratios were approximately 1.45, 0.65 and 2.4 (b, c, a). Table 1 gives an addition
    effect (F₂,₂₄=29.60, P=0.0001) and no significant transect-by-addition interaction
    (P=0.35). Ratios are Figure 3 estimates. Across the four Puca transects, mean
    N/P/N+P respiration ratios were approximately 1.45/5.4/9.1, 1.4/2.6/2.9, 0.95/1.45/1.7
    and 0.85/1.35/1.6. P alone and N+P shared the higher group at every transect (b,
    a, a in N/P/N+P order). Table 1 gives an addition effect (F₂,₂₄=27.12, P<0.0001)
    and a transect-by-addition interaction (F₆,₂₄=2.58, P=0.044). Figure 3 measures
    a microcosm control-normalized CO₂ response from these field-collected soils.
    Supplementary Table S1 gives microbial biomass C in µg C per g soil, as means
    ±1 SE. From the youngest to the plant-covered field transect these values went
    from 40.96±3.41 to 90.24±9.98 at Easton (letters a, b), from 59.70±9.27 to 106.22±30.51
    at Mendenhall (ab, b), and from 66.22±12.11 to 201.61±63.51 at Puca (ab, b). Only
    the Easton endpoints have different statistical groups. These biomass measurements
    describe the field transects before the laboratory comparison.'
  target_ids:
  - habitatmech:GOLD.72c624d166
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
  issue_key: easton-puca-and-mendenhall-soil-nutrient-additions
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The soil record lacks a three-glacier comparison of experimental nutrient
    limitation
  description: The original combined controlled microcosm respiration ratios with
    field biomass measurements across three glacier forefields and four stages.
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
  - habitatmech:GOLD.72c624d166
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier__8fd0a16a.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the field microbial biomass observations and the control-normalized
    CO₂ responses of Easton, Mendenhall and Puca forefield soils.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all three earlier graphs and the ten source assertions.
  - Check the site and treatment ordering, relative units, graph precision and per-stage
    test scope.
  - Distinguish the collected soils and their field measurements from the microcosm
    responses and the separate Puca field fertilization experiment.
  target_ids:
  - habitatmech:GOLD.72c624d166
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier__8fd0a16a.yaml
    role: Authoritative study graph
limitations:
- The four field stages within one forefield per glacier form spatial chronosequences.
  Age, soil and vegetation covary. Three field samples per transect and three observations
  per treatment ratio do not establish triplicate glaciers. The accessible original
  locators do not identify individual sample-to-vessel assignments.
- Figure 3 assigns letters among the three nutrient additions. It gives no separate
  test of each ratio against 1. Its three panels have different vertical scales, and
  all graph-derived magnitudes are approximate.
- The Easton transect-by-addition row prints F=2.23 with 6 and 24 degrees of freedom
  and P=0.75. The F statistic gives approximately P=0.075. Both values imply a nonsignificant
  interaction at 0.05.
- The Puca site also appears in a distinct field-fertilization experiment on soil
  community composition and primary production. Those field outcomes do not provide
  observations or independent replicates for the present microcosms.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T111128Z-damma-glacial-soil-microbial-biomass
  relationship: The earlier Damma field graph has different sites and measurements.
```
