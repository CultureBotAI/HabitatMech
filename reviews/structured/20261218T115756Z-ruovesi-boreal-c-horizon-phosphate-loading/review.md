# Review the response of boreal C-horizon soil to phosphate loading

- Review: 20261218T115756Z-ruovesi-boreal-c-horizon-phosphate-loading
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T11:56:34.461473Z
- Finished UTC: 2026-12-18T11:57:56.914265Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Higher phosphate loading increased the net phosphorus held by all three Ruovesi C-horizon composites. The amount retained per gram and the concentration remaining in solution differed between the silt-rich and sandy samples.

## Scope And Provenance

The native GOLD path identifies the C horizon of boreal forest soil. At Ruovesi the investigators sampled undisturbed C material below a formerly spruce–pine forest that had been harvested five years before sampling. Soil sampling used three locations along one forest catena. The separate Kuorevesi furrow comparison in the same paper used different material at another site.

Selection: The native GOLD path identifies the C horizon of boreal forest soil. At Ruovesi the investigators sampled undisturbed C material below a formerly spruce–pine forest that had been harvested five years before sampling. Soil sampling used three locations along one forest catena. The separate Kuorevesi furrow comparison in the same paper used different material at another site.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 647a131e4223e9829871ab914e61c00a5f22c559.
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

### Controlled phosphate additions and retention in actual mineral C material

graph: concern. Targets: habitatmech:GOLD.3bbb8de388.

Väänänen and colleagues exposed Ruovesi C-horizon material to solutions containing 0–50 mg P/L as phosphate. Five cores collected at 40–50 cm supplied one horizon composite per forest site. The OMT composite was chiefly silt and those from MT and VT were chiefly sand. The study gives no separate vessel count or dispersion for each loading. At the 20 and 50 mg P/L additions, the C-horizon points in Figure 2 give approximately 0.23–0.24 and 0.34–0.35 mg P/g for OMT, 0.13 and 0.24–0.25 mg P/g for MT, and 0.16 and 0.22 mg P/g for VT. Net sorbed phosphorus was inferred from solution measurements on a dry-soil mass basis. The symbols represent the observations underlying the fitted Langmuir and Freundlich isotherms. At each site the higher phosphate input increased net retention in the soil. Figure 2 gives equilibrium phosphate concentrations after the 20 and 50 mg P/L additions of approximately 13 and 39 mg P/L in OMT, 16 and 42 mg P/L in MT, and 15 and 42–43 mg P/L in VT C-horizon material. The investigators measured the phosphate remaining in filtered solution. These paired values are estimates read from the measured points, with one composite for each of three distinct sites.

## Findings

### F1: The boreal forest C horizon lacks a matched quantitative response to experimental phosphate addition

minor / open / confirmed; issue key: ruovesi-boreal-c-horizon-phosphate-loading.

Existing graphs describe isolated cultures, surface carbon dioxide efflux after compound site disturbance and field rock-weathering contrasts. The phosphate test separately manipulated the chemical environment of the actual C material.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured solution response and estimated net phosphorus retained after phosphate addition to boreal C-horizon soil.

- Check the C material, composite sampling design and separate forest sites.
- Read the measured points for the two highest inputs and distinguish net sorption from directly measured equilibrium concentration.
- Preserve the evidence limited to these samples and the existing isolate and field studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf; Site sampling and laboratory Methods, pp. 554–557 | supports | Väänänen and colleagues exposed Ruovesi C-horizon material to solutions containing 0–50 mg P/L as phosphate. Five cores collected at 40–50 cm supplied one horizon composite per forest site. The OMT composite was chiefly silt and those from MT and VT were chiefly sand. The study gives no separate vessel count or dispersion for each loading. |
| E2 | https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf; Figure 2 C horizon, left panel, p. 560 | supports | At the 20 and 50 mg P/L additions, the C-horizon points in Figure 2 give approximately 0.23–0.24 and 0.34–0.35 mg P/g for OMT, 0.13 and 0.24–0.25 mg P/g for MT, and 0.16 and 0.22 mg P/g for VT. Net sorbed phosphorus was inferred from solution measurements on a dry-soil mass basis. The symbols represent the observations underlying the fitted Langmuir and Freundlich isotherms. At each site the higher phosphate input increased net retention in the soil. |
| E3 | https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf; Figure 2 C horizon, concentration axis; Methods p. 557 and Table 3 p. 561 | supports | Figure 2 gives equilibrium phosphate concentrations after the 20 and 50 mg P/L additions of approximately 13 and 39 mg P/L in OMT, 16 and 42 mg P/L in MT, and 15 and 42–43 mg P/L in VT C-horizon material. The investigators measured the phosphate remaining in filtered solution. These paired values are estimates read from the measured points, with one composite for each of three distinct sites. |

## Limits And Additional Notes

- One composite per site. The plot gives no C-horizon vessel count or dispersion for the loading contrasts.
- The mass of phosphorus retained is calculated from solution observations. Soil texture varied with location.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T115756Z-ruovesi-boreal-c-horizon-phosphate-loading
kind: record
repository: CultureBotAI/HabitatMech
title: Review the response of boreal C-horizon soil to phosphate loading
started_at: '2026-12-18T11:56:34.461473Z'
finished_at: '2026-12-18T11:57:56.914265Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent readers checked the three symbol series and distinguished
    measured supernatant concentrations, balance-based sorption and fitted capacities.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Higher phosphate loading increased the net phosphorus held by all three Ruovesi
  C-horizon composites. The amount retained per gram and the concentration remaining
  in solution differed between the silt-rich and sandy samples.
source:
  git_revision: 647a131e4223e9829871ab914e61c00a5f22c559
  state: git_commit
  inputs:
  - path: curation/causal_graphs/c_horizon_substratum.yaml
    sha256: 16b8b8eaeb94d1aeac5a4597532b8ad590bfe740ebbba18dd587b52a75a583ce
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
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
  - path: data/habitats/terrestrial/c_horizon_substratum.yaml
    sha256: 24bc054ca2db54f43b8dc16de88df646a0a10c4ba56ecd05e4214447b6c1ec75
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261217T194302Z-finnish-boreal-c-horizon-parent-material-and-rock-weathering/review.yaml
    sha256: 8f0e9e408abed2dc5f5791ff70f3135e1815336e93eb5c622c4e4446c0bef7ed
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  description: The native GOLD path identifies the C horizon of boreal forest soil.
    At Ruovesi the investigators sampled undisturbed C material below a formerly spruce–pine
    forest that had been harvested five years before sampling. Soil sampling used
    three locations along one forest catena. The separate Kuorevesi furrow comparison
    in the same paper used different material at another site.
  selection: The native GOLD path identifies the C horizon of boreal forest soil.
    At Ruovesi the investigators sampled undisturbed C material below a formerly spruce–pine
    forest that had been harvested five years before sampling. Soil sampling used
    three locations along one forest catena. The separate Kuorevesi furrow comparison
    in the same paper used different material at another site.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3bbb8de388
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf
  locator: Site sampling and laboratory Methods, pp. 554–557
  summary: Väänänen and colleagues exposed Ruovesi C-horizon material to solutions
    containing 0–50 mg P/L as phosphate. Five cores collected at 40–50 cm supplied
    one horizon composite per forest site. The OMT composite was chiefly silt and
    those from MT and VT were chiefly sand. The study gives no separate vessel count
    or dispersion for each loading.
  snapshot_sha256: 6207dfd6d9c09b5632926bd842ba361d1ef96e8336a51b7a89d91bca30b4f699
  accessed_at: '2026-12-18T11:57:56.914265Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf
  locator: Figure 2 C horizon, left panel, p. 560
  summary: At the 20 and 50 mg P/L additions, the C-horizon points in Figure 2 give
    approximately 0.23–0.24 and 0.34–0.35 mg P/g for OMT, 0.13 and 0.24–0.25 mg P/g
    for MT, and 0.16 and 0.22 mg P/g for VT. Net sorbed phosphorus was inferred from
    solution measurements on a dry-soil mass basis. The symbols represent the observations
    underlying the fitted Langmuir and Freundlich isotherms. At each site the higher
    phosphate input increased net retention in the soil.
  snapshot_sha256: 6207dfd6d9c09b5632926bd842ba361d1ef96e8336a51b7a89d91bca30b4f699
  accessed_at: '2026-12-18T11:57:56.914265Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf
  locator: Figure 2 C horizon, concentration axis; Methods p. 557 and Table 3 p. 561
  summary: Figure 2 gives equilibrium phosphate concentrations after the 20 and 50
    mg P/L additions of approximately 13 and 39 mg P/L in OMT, 16 and 42 mg P/L in
    MT, and 15 and 42–43 mg P/L in VT C-horizon material. The investigators measured
    the phosphate remaining in filtered solution. These paired values are estimates
    read from the measured points, with one composite for each of three distinct sites.
  snapshot_sha256: 6207dfd6d9c09b5632926bd842ba361d1ef96e8336a51b7a89d91bca30b4f699
  accessed_at: '2026-12-18T11:57:56.914265Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ruovesi-boreal-c-horizon-phosphate-loading/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ruovesi-boreal-c-horizon-phosphate-loading/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ruovesi-boreal-c-horizon-phosphate-loading/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Controlled phosphate additions and retention in actual mineral C material
  outcome: concern
  summary: Väänänen and colleagues exposed Ruovesi C-horizon material to solutions
    containing 0–50 mg P/L as phosphate. Five cores collected at 40–50 cm supplied
    one horizon composite per forest site. The OMT composite was chiefly silt and
    those from MT and VT were chiefly sand. The study gives no separate vessel count
    or dispersion for each loading. At the 20 and 50 mg P/L additions, the C-horizon
    points in Figure 2 give approximately 0.23–0.24 and 0.34–0.35 mg P/g for OMT,
    0.13 and 0.24–0.25 mg P/g for MT, and 0.16 and 0.22 mg P/g for VT. Net sorbed
    phosphorus was inferred from solution measurements on a dry-soil mass basis. The
    symbols represent the observations underlying the fitted Langmuir and Freundlich
    isotherms. At each site the higher phosphate input increased net retention in
    the soil. Figure 2 gives equilibrium phosphate concentrations after the 20 and
    50 mg P/L additions of approximately 13 and 39 mg P/L in OMT, 16 and 42 mg P/L
    in MT, and 15 and 42–43 mg P/L in VT C-horizon material. The investigators measured
    the phosphate remaining in filtered solution. These paired values are estimates
    read from the measured points, with one composite for each of three distinct sites.
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: ruovesi-boreal-c-horizon-phosphate-loading
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The boreal forest C horizon lacks a matched quantitative response to experimental
    phosphate addition
  description: Existing graphs describe isolated cultures, surface carbon dioxide
    efflux after compound site disturbance and field rock-weathering contrasts. The
    phosphate test separately manipulated the chemical environment of the actual C
    material.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured solution response and estimated net phosphorus retained
    after phosphate addition to boreal C-horizon soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the C material, composite sampling design and separate forest sites.
  - Read the measured points for the two highest inputs and distinguish net sorption
    from directly measured equilibrium concentration.
  - Preserve the evidence limited to these samples and the existing isolate and field
    studies.
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum.yaml
    role: Authoritative study graph
limitations:
- One composite per site. The plot gives no C-horizon vessel count or dispersion for
  the loading contrasts.
- The mass of phosphorus retained is calculated from solution observations. Soil texture
  varied with location.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T194302Z-finnish-boreal-c-horizon-parent-material-and-rock-weathering
  relationship: follows_up
```
