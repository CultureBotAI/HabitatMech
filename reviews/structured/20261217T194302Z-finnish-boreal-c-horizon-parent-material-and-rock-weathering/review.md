# Parent-material chemistry and buried-rock weathering in Finnish boreal C horizons

- Review: 20261217T194302Z-finnish-boreal-c-horizon-parent-material-and-rock-weathering
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T19:40:47.343856Z
- Finished UTC: 2026-12-17T19:43:02.493030Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 2023 study compared parent-material mineralogy with total calcium and magnesium reported as oxides in the fine earth. The four granitic plots had mafic mineral proportions of 7–17%. Calcium oxide increased in rank with the mafic mineral fraction among the four granitic sites with tabulated C horizons. Figure 6 displays the same ordering when its fifth, gabbro-site point is included. Magnesium oxide also increased in rank with the mafic mineral fraction across the four granitic sites with tabulated C horizons. Both series in Figure 6 share this ordering. The authors reported a tendency for inserted rock in C horizons to weather faster at fertile sites than at poor sites.

## Scope And Provenance

Boreal C-horizon minerals at four explicitly classified sites and an independent test-rock comparison in C horizons.

Selection: The GOLD path identifies the C horizon of boreal forest soil. The cited Finnish studies identify their C-horizon samples and experimental substrates.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7c83a26874d7ccfd4bef4b4e0e05740c77e4c2c6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3bbb8de388 | data/habitats/terrestrial/c_horizon_substratum.yaml | generated | boreal forest soil C horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3bbb8de388 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3bbb8de388 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3bbb8de388 | The native validation passed. |

## Scientific And Domain Assessments

### Boreal C-horizon mineral composition and inserted rock weathering

evidence: supported. Targets: habitatmech:GOLD.3bbb8de388.

In four southern Finnish forest plots, Table 2 explicitly identifies the start of the C horizon at 24 cm in Evo, 35 cm in Lapinjärvi, 36 cm in Tammela and 44 cm in Utti. A composite sample represented each sampled horizon per plot. The 2023 study compared parent-material mineralogy with total calcium and magnesium reported as oxides in the fine earth. The four granitic plots had mafic mineral proportions of 7–17%. Calcium oxide increased in rank with the mafic mineral fraction among the four granitic sites with tabulated C horizons. Figure 6 displays the same ordering when its fifth, gabbro-site point is included. Magnesium oxide also increased in rank with the mafic mineral fraction across the four granitic sites with tabulated C horizons. Both series in Figure 6 share this ordering. A separate Finnish experiment buried porous bags of crushed spectrolite in E, B and C horizons. Study intervals were 10, 11 or 16 years. The response was weathering of the inserted rock. The authors reported a tendency for inserted rock in C horizons to weather faster at fertile sites than at poor sites.

## Findings

### F1: Finnish soil profiles and a buried-rock study distinguish native chemistry from test-substrate weathering

minor / open / confirmed; issue key: finnish-boreal-c-horizon-parent-material-and-rock-weathering.

In four southern Finnish forest plots, Table 2 explicitly identifies the start of the C horizon at 24 cm in Evo, 35 cm in Lapinjärvi, 36 cm in Tammela and 44 cm in Utti. A composite sample represented each sampled horizon per plot. The 2023 study compared parent-material mineralogy with total calcium and magnesium reported as oxides in the fine earth. The four granitic plots had mafic mineral proportions of 7–17%. Calcium oxide increased in rank with the mafic mineral fraction among the four granitic sites with tabulated C horizons. Figure 6 displays the same ordering when its fifth, gabbro-site point is included. Magnesium oxide also increased in rank with the mafic mineral fraction across the four granitic sites with tabulated C horizons. Both series in Figure 6 share this ordering. A separate Finnish experiment buried porous bags of crushed spectrolite in E, B and C horizons. Study intervals were 10, 11 or 16 years. The response was weathering of the inserted rock. The authors reported a tendency for inserted rock in C horizons to weather faster at fertile sites than at poor sites.

## Recommended Actions And Acceptance Checks

### ACT1

Add the native C-horizon mineral comparisons and the reported fertility trend for separately buried test rock.

- Use only horizons directly classified in Table 2 for the mineral-composition comparison.
- Attribute the reported weathering trend to inserted rock and distinguish the two studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/c_horizon_substratum.yaml; Native identity and source attestation | supports | The GOLD path identifies the C horizon of boreal forest soil. The cited Finnish studies identify their C-horizon samples and experimental substrates. |
| E2 | https://doi.org/10.14214/sf.10648; Tables 1 and 2 and section 2.1, plot mineralogy and soil profile classification | supports | In four southern Finnish forest plots, Table 2 explicitly identifies the start of the C horizon at 24 cm in Evo, 35 cm in Lapinjärvi, 36 cm in Tammela and 44 cm in Utti. A composite sample represented each sampled horizon per plot. The 2023 study compared parent-material mineralogy with total calcium and magnesium reported as oxides in the fine earth. The four granitic plots had mafic mineral proportions of 7–17%. |
| E3 | https://doi.org/10.14214/sf.10648; Figure 6, four granitic points and separately plotted gabbro point | supports | Calcium oxide increased in rank with the mafic mineral fraction among the four granitic sites with tabulated C horizons. Figure 6 displays the same ordering when its fifth, gabbro-site point is included. Magnesium oxide also increased in rank with the mafic mineral fraction across the four granitic sites with tabulated C horizons. Both series in Figure 6 share this ordering. |
| E4 | https://doi.org/10.1016/j.geoderma.2012.03.018; Author abstract on the publisher site, field bag placement and fertility contrast | supports | A separate Finnish experiment buried porous bags of crushed spectrolite in E, B and C horizons. Study intervals were 10, 11 or 16 years. The response was weathering of the inserted rock. The authors reported a tendency for inserted rock in C horizons to weather faster at fertile sites than at poor sites. |

## Limits And Additional Notes

- Table 2 labels the deepest Karkkila material BC, while Figure 6 includes Karkkila in a series labeled C horizon. The directly attributed mineral contrasts use the four granitic profiles with an explicit C horizon in Table 2.
- The 2023 comparison establishes co-variation across sites. Its weathering-rate estimates apply to overlying horizons, and its ploughing experiment sampled BC material.
- The buried-rock study reports a qualitative fertility trend. The substrate was added test rock, and a numerical native-soil dissolution rate is unavailable from the inspected result.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T194302Z-finnish-boreal-c-horizon-parent-material-and-rock-weathering
kind: record
repository: CultureBotAI/HabitatMech
title: Parent-material chemistry and buried-rock weathering in Finnish boreal C horizons
started_at: '2026-12-17T19:40:47.343856Z'
finished_at: '2026-12-17T19:43:02.493030Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read Table 1, Table 2 and Results of the primary 2023 paper,
    visually checked both Figure 6 series against the depth table, and checked the
    2012 field result against its publisher abstract.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The 2023 study compared parent-material mineralogy with total calcium and
  magnesium reported as oxides in the fine earth. The four granitic plots had mafic
  mineral proportions of 7–17%. Calcium oxide increased in rank with the mafic mineral
  fraction among the four granitic sites with tabulated C horizons. Figure 6 displays
  the same ordering when its fifth, gabbro-site point is included. Magnesium oxide
  also increased in rank with the mafic mineral fraction across the four granitic
  sites with tabulated C horizons. Both series in Figure 6 share this ordering. The
  authors reported a tendency for inserted rock in C horizons to weather faster at
  fertile sites than at poor sites.
source:
  git_revision: 7c83a26874d7ccfd4bef4b4e0e05740c77e4c2c6
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/c_horizon_substratum.yaml
    sha256: ba9e5da8e54a38728caaf4e8f6993e82c00b1a522b9d66b312575b4ca1865f97
    role: target
  - path: reviews/structured/20261215T215745Z-boreal-c-horizon-field/review.yaml
    sha256: 85efbb284e450f1e3ff29eccbba9d7c34f12f766ba428a2bf74fad28dfaeea5a
    role: context
targets:
- target_id: habitatmech:GOLD.3bbb8de388
  label: boreal forest soil C horizon
  path: data/habitats/terrestrial/c_horizon_substratum.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum.yaml
    role: Authoritative study graph
scope:
  description: Boreal C-horizon minerals at four explicitly classified sites and an
    independent test-rock comparison in C horizons.
  selection: The GOLD path identifies the C horizon of boreal forest soil. The cited
    Finnish studies identify their C-horizon samples and experimental substrates.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3bbb8de388
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/c_horizon_substratum.yaml
  locator: Native identity and source attestation
  summary: The GOLD path identifies the C horizon of boreal forest soil. The cited
    Finnish studies identify their C-horizon samples and experimental substrates.
  snapshot_sha256: ba9e5da8e54a38728caaf4e8f6993e82c00b1a522b9d66b312575b4ca1865f97
  accessed_at: '2026-12-17T19:43:02.493030Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.14214/sf.10648
  locator: Tables 1 and 2 and section 2.1, plot mineralogy and soil profile classification
  summary: In four southern Finnish forest plots, Table 2 explicitly identifies the
    start of the C horizon at 24 cm in Evo, 35 cm in Lapinjärvi, 36 cm in Tammela
    and 44 cm in Utti. A composite sample represented each sampled horizon per plot.
    The 2023 study compared parent-material mineralogy with total calcium and magnesium
    reported as oxides in the fine earth. The four granitic plots had mafic mineral
    proportions of 7–17%.
  snapshot_sha256: 289c28587174fa2895bfe14a8c678a43b0f153a3dea0bcbb02d6853065962d94
  accessed_at: '2026-12-17T19:43:02.493030Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.14214/sf.10648
  locator: Figure 6, four granitic points and separately plotted gabbro point
  summary: Calcium oxide increased in rank with the mafic mineral fraction among the
    four granitic sites with tabulated C horizons. Figure 6 displays the same ordering
    when its fifth, gabbro-site point is included. Magnesium oxide also increased
    in rank with the mafic mineral fraction across the four granitic sites with tabulated
    C horizons. Both series in Figure 6 share this ordering.
  snapshot_sha256: a4291728ae95dc0ae7b84efeef9a0a94b43c3eb33fd2b8b90b4115d7699fb016
  accessed_at: '2026-12-17T19:43:02.493030Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2012.03.018
  locator: Author abstract on the publisher site, field bag placement and fertility
    contrast
  summary: A separate Finnish experiment buried porous bags of crushed spectrolite
    in E, B and C horizons. Study intervals were 10, 11 or 16 years. The response
    was weathering of the inserted rock. The authors reported a tendency for inserted
    rock in C horizons to weather faster at fertile sites than at poor sites.
  snapshot_sha256: 0013609b57948897de00cb1cab535f4614eb7ef1efbe111f174db89e12142d22
  accessed_at: '2026-12-17T19:43:02.493030Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/c_horizon_substratum.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/finnish-boreal-c-horizon-parent-material-and-rock-weathering/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/finnish-boreal-c-horizon-parent-material-and-rock-weathering/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/finnish-boreal-c-horizon-parent-material-and-rock-weathering/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Boreal C-horizon mineral composition and inserted rock weathering
  outcome: supported
  summary: In four southern Finnish forest plots, Table 2 explicitly identifies the
    start of the C horizon at 24 cm in Evo, 35 cm in Lapinjärvi, 36 cm in Tammela
    and 44 cm in Utti. A composite sample represented each sampled horizon per plot.
    The 2023 study compared parent-material mineralogy with total calcium and magnesium
    reported as oxides in the fine earth. The four granitic plots had mafic mineral
    proportions of 7–17%. Calcium oxide increased in rank with the mafic mineral fraction
    among the four granitic sites with tabulated C horizons. Figure 6 displays the
    same ordering when its fifth, gabbro-site point is included. Magnesium oxide also
    increased in rank with the mafic mineral fraction across the four granitic sites
    with tabulated C horizons. Both series in Figure 6 share this ordering. A separate
    Finnish experiment buried porous bags of crushed spectrolite in E, B and C horizons.
    Study intervals were 10, 11 or 16 years. The response was weathering of the inserted
    rock. The authors reported a tendency for inserted rock in C horizons to weather
    faster at fertile sites than at poor sites.
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: finnish-boreal-c-horizon-parent-material-and-rock-weathering
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Finnish soil profiles and a buried-rock study distinguish native chemistry
    from test-substrate weathering
  description: In four southern Finnish forest plots, Table 2 explicitly identifies
    the start of the C horizon at 24 cm in Evo, 35 cm in Lapinjärvi, 36 cm in Tammela
    and 44 cm in Utti. A composite sample represented each sampled horizon per plot.
    The 2023 study compared parent-material mineralogy with total calcium and magnesium
    reported as oxides in the fine earth. The four granitic plots had mafic mineral
    proportions of 7–17%. Calcium oxide increased in rank with the mafic mineral fraction
    among the four granitic sites with tabulated C horizons. Figure 6 displays the
    same ordering when its fifth, gabbro-site point is included. Magnesium oxide also
    increased in rank with the mafic mineral fraction across the four granitic sites
    with tabulated C horizons. Both series in Figure 6 share this ordering. A separate
    Finnish experiment buried porous bags of crushed spectrolite in E, B and C horizons.
    Study intervals were 10, 11 or 16 years. The response was weathering of the inserted
    rock. The authors reported a tendency for inserted rock in C horizons to weather
    faster at fertile sites than at poor sites.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the native C-horizon mineral comparisons and the reported fertility
    trend for separately buried test rock.
  finding_ids:
  - F1
  acceptance_checks:
  - Use only horizons directly classified in Table 2 for the mineral-composition comparison.
  - Attribute the reported weathering trend to inserted rock and distinguish the two
    studies.
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum.yaml
    role: Authoritative study graph
limitations:
- Table 2 labels the deepest Karkkila material BC, while Figure 6 includes Karkkila
  in a series labeled C horizon. The directly attributed mineral contrasts use the
  four granitic profiles with an explicit C horizon in Table 2.
- The 2023 comparison establishes co-variation across sites. Its weathering-rate estimates
  apply to overlying horizons, and its ploughing experiment sampled BC material.
- The buried-rock study reports a qualitative fertility trend. The substrate was added
  test rock, and a numerical native-soil dissolution rate is unavailable from the
  inspected result.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T215745Z-boreal-c-horizon-field
  relationship: The earlier Hyytiälä study compared exposed C-horizon carbon dioxide
    efflux with a forest surface. The present evidence concerns parent-material composition
    and inserted rock weathering.
```
