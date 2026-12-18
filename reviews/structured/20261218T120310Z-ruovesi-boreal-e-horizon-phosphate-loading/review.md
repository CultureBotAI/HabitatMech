# Review the response of boreal E-horizon soil to phosphate loading

- Review: 20261218T120310Z-ruovesi-boreal-e-horizon-phosphate-loading
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T12:01:35.872148Z
- Finished UTC: 2026-12-18T12:03:10.521165Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Raising phosphate from 20 to 50 mg P/L increased both the concentration left in solution and the amount retained per gram of E-horizon soil at each of three forest sites. The inferred net retention varied among the sandy composites.

## Scope And Provenance

The native GOLD path identifies the E horizon of a boreal forest profile. The study sampled real sandy eluvial material from three positions in one formerly spruce–pine forest. The topsoil and deeper horizons were separated before analysis. The Ruovesi C-horizon study used different material from these profiles, and the same paper also reported a separate Kuorevesi furrow comparison.

Selection: The native GOLD path identifies the E horizon of a boreal forest profile. The study sampled real sandy eluvial material from three positions in one formerly spruce–pine forest. The topsoil and deeper horizons were separated before analysis. The Ruovesi C-horizon study used different material from these profiles, and the same paper also reported a separate Kuorevesi furrow comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3b7097e876a3ad8e0edb2957ed7641d9017e88ab.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7bbfe1f8d2 | data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml | generated | boreal forest soil E horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7bbfe1f8d2 | The native validation passed. |

## Scientific And Domain Assessments

### Controlled phosphate additions and retention in actual eluvial E material

graph: concern. Targets: habitatmech:GOLD.7bbfe1f8d2.

The Ruovesi eluvial horizons averaged 5 cm thick. Väänänen and colleagues sampled each over 0.5–1.0 m² in autumn 2002 and formed one E-horizon composite per site along a forest catena. Each sandy composite was exposed to phosphate solutions containing 0–50 mg P/L. The loading series used material from the OMT, MT and VT sites five years after forest harvest. Figure 2 gives net sorption at the 20 and 50 mg P/L additions of approximately 0.07 and 0.16 mg P/g dry E soil at OMT, 0.03 and 0.07 at MT, and 0.08 and 0.11 at VT. The investigators estimated net retention from measured phosphate concentrations in the solutions. The values are approximate readings of the observed symbols, including close symbols near the 20 mg P/L input. Each composite retained more phosphorus per gram at the higher loading. No within-loading variance or number of replicate vessels was reported. At the 20 mg P/L addition the measured equilibrium concentrations in the three E-horizon suspensions were about 18–19 mg P/L. At the 50 mg P/L addition they were about 47 mg P/L for OMT and 48 mg P/L for MT and VT (Figure 2). The zero-net-sorption concentrations of 851, 777 and 524 µg P/L at OMT, MT and VT in Table 3 were interpolated between measured points. The authors estimated maximum sorption separately by fitting an isotherm.

## Findings

### F1: The boreal forest E horizon lacks a matched quantitative response to experimental phosphate addition

minor / open / confirmed; issue key: ruovesi-boreal-e-horizon-phosphate-loading.

Existing graphs describe isolated cultures, surface carbon dioxide efflux after compound site disturbance and mineral-surface observations in buried bags. The phosphate test separately manipulated the chemical environment of the actual E material.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured solution response and estimated net phosphorus retained after phosphate addition to boreal E-horizon soil.

- Check the E material, composite sampling design and separate forest sites.
- Read the measured points for the two highest inputs and distinguish net sorption from directly measured equilibrium concentration.
- Preserve the evidence limited to these samples and the existing isolate, field and mineral-surface studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf; Site sampling and laboratory Methods, pp. 554–557 | supports | The Ruovesi eluvial horizons averaged 5 cm thick. Väänänen and colleagues sampled each over 0.5–1.0 m² in autumn 2002 and formed one E-horizon composite per site along a forest catena. Each sandy composite was exposed to phosphate solutions containing 0–50 mg P/L. The loading series used material from the OMT, MT and VT sites five years after forest harvest. |
| E2 | https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf; Figure 2 E horizon, left panel, p. 560 | supports | Figure 2 gives net sorption at the 20 and 50 mg P/L additions of approximately 0.07 and 0.16 mg P/g dry E soil at OMT, 0.03 and 0.07 at MT, and 0.08 and 0.11 at VT. The investigators estimated net retention from measured phosphate concentrations in the solutions. The values are approximate readings of the observed symbols, including close symbols near the 20 mg P/L input. Each composite retained more phosphorus per gram at the higher loading. No within-loading variance or number of replicate vessels was reported. |
| E3 | https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf; Figure 2 E horizon, concentration axis; Methods p. 557 and Table 3 p. 561 | supports | At the 20 mg P/L addition the measured equilibrium concentrations in the three E-horizon suspensions were about 18–19 mg P/L. At the 50 mg P/L addition they were about 47 mg P/L for OMT and 48 mg P/L for MT and VT (Figure 2). The zero-net-sorption concentrations of 851, 777 and 524 µg P/L at OMT, MT and VT in Table 3 were interpolated between measured points. The authors estimated maximum sorption separately by fitting an isotherm. |

## Limits And Additional Notes

- One composite per site. The plot gives no E-horizon vessel count or dispersion for the loading contrasts.
- The mass of phosphorus retained is calculated from solution observations. The three locations belong to one catena.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T120310Z-ruovesi-boreal-e-horizon-phosphate-loading
kind: record
repository: CultureBotAI/HabitatMech
title: Review the response of boreal E-horizon soil to phosphate loading
started_at: '2026-12-18T12:01:35.872148Z'
finished_at: '2026-12-18T12:03:10.521165Z'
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
summary: Raising phosphate from 20 to 50 mg P/L increased both the concentration left
  in solution and the amount retained per gram of E-horizon soil at each of three
  forest sites. The inferred net retention varied among the sandy composites.
source:
  git_revision: 3b7097e876a3ad8e0edb2957ed7641d9017e88ab
  state: git_commit
  inputs:
  - path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    sha256: 46ad665ba766a2fd1cb4e406a0935ca3978f2199fb10b5d18453986ee836e83c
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
  - path: data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
    sha256: 715e11127e7be00d4b9d0ab40f0a00e0f64742f0d902ad6843ff10b0811fe80d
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
  - path: reviews/structured/20261217T170804Z-bispgarden-boreal-e-horizon-mineral-surfaces/review.yaml
    sha256: d75c519ef5a0c5a49961ac4d4a23e1aeef5619c18bf17fa96732637e856fc8f5
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.7bbfe1f8d2
  label: boreal forest soil E horizon
  path: data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
scope:
  description: The native GOLD path identifies the E horizon of a boreal forest profile.
    The study sampled real sandy eluvial material from three positions in one formerly
    spruce–pine forest. The topsoil and deeper horizons were separated before analysis.
    The Ruovesi C-horizon study used different material from these profiles, and the
    same paper also reported a separate Kuorevesi furrow comparison.
  selection: The native GOLD path identifies the E horizon of a boreal forest profile.
    The study sampled real sandy eluvial material from three positions in one formerly
    spruce–pine forest. The topsoil and deeper horizons were separated before analysis.
    The Ruovesi C-horizon study used different material from these profiles, and the
    same paper also reported a separate Kuorevesi furrow comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf
  locator: Site sampling and laboratory Methods, pp. 554–557
  summary: The Ruovesi eluvial horizons averaged 5 cm thick. Väänänen and colleagues
    sampled each over 0.5–1.0 m² in autumn 2002 and formed one E-horizon composite
    per site along a forest catena. Each sandy composite was exposed to phosphate
    solutions containing 0–50 mg P/L. The loading series used material from the OMT,
    MT and VT sites five years after forest harvest.
  snapshot_sha256: 6207dfd6d9c09b5632926bd842ba361d1ef96e8336a51b7a89d91bca30b4f699
  accessed_at: '2026-12-18T12:03:10.521165Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf
  locator: Figure 2 E horizon, left panel, p. 560
  summary: Figure 2 gives net sorption at the 20 and 50 mg P/L additions of approximately
    0.07 and 0.16 mg P/g dry E soil at OMT, 0.03 and 0.07 at MT, and 0.08 and 0.11
    at VT. The investigators estimated net retention from measured phosphate concentrations
    in the solutions. The values are approximate readings of the observed symbols,
    including close symbols near the 20 mg P/L input. Each composite retained more
    phosphorus per gram at the higher loading. No within-loading variance or number
    of replicate vessels was reported.
  snapshot_sha256: 6207dfd6d9c09b5632926bd842ba361d1ef96e8336a51b7a89d91bca30b4f699
  accessed_at: '2026-12-18T12:03:10.521165Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf
  locator: Figure 2 E horizon, concentration axis; Methods p. 557 and Table 3 p. 561
  summary: At the 20 mg P/L addition the measured equilibrium concentrations in the
    three E-horizon suspensions were about 18–19 mg P/L. At the 50 mg P/L addition
    they were about 47 mg P/L for OMT and 48 mg P/L for MT and VT (Figure 2). The
    zero-net-sorption concentrations of 851, 777 and 524 µg P/L at OMT, MT and VT
    in Table 3 were interpolated between measured points. The authors estimated maximum
    sorption separately by fitting an isotherm.
  snapshot_sha256: 6207dfd6d9c09b5632926bd842ba361d1ef96e8336a51b7a89d91bca30b4f699
  accessed_at: '2026-12-18T12:03:10.521165Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/e_horizon_subsurface__3a02a0fa.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ruovesi-boreal-e-horizon-phosphate-loading/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ruovesi-boreal-e-horizon-phosphate-loading/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ruovesi-boreal-e-horizon-phosphate-loading/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Controlled phosphate additions and retention in actual eluvial E material
  outcome: concern
  summary: The Ruovesi eluvial horizons averaged 5 cm thick. Väänänen and colleagues
    sampled each over 0.5–1.0 m² in autumn 2002 and formed one E-horizon composite
    per site along a forest catena. Each sandy composite was exposed to phosphate
    solutions containing 0–50 mg P/L. The loading series used material from the OMT,
    MT and VT sites five years after forest harvest. Figure 2 gives net sorption at
    the 20 and 50 mg P/L additions of approximately 0.07 and 0.16 mg P/g dry E soil
    at OMT, 0.03 and 0.07 at MT, and 0.08 and 0.11 at VT. The investigators estimated
    net retention from measured phosphate concentrations in the solutions. The values
    are approximate readings of the observed symbols, including close symbols near
    the 20 mg P/L input. Each composite retained more phosphorus per gram at the higher
    loading. No within-loading variance or number of replicate vessels was reported.
    At the 20 mg P/L addition the measured equilibrium concentrations in the three
    E-horizon suspensions were about 18–19 mg P/L. At the 50 mg P/L addition they
    were about 47 mg P/L for OMT and 48 mg P/L for MT and VT (Figure 2). The zero-net-sorption
    concentrations of 851, 777 and 524 µg P/L at OMT, MT and VT in Table 3 were interpolated
    between measured points. The authors estimated maximum sorption separately by
    fitting an isotherm.
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: ruovesi-boreal-e-horizon-phosphate-loading
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The boreal forest E horizon lacks a matched quantitative response to experimental
    phosphate addition
  description: Existing graphs describe isolated cultures, surface carbon dioxide
    efflux after compound site disturbance and mineral-surface observations in buried
    bags. The phosphate test separately manipulated the chemical environment of the
    actual E material.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured solution response and estimated net phosphorus retained
    after phosphate addition to boreal E-horizon soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the E material, composite sampling design and separate forest sites.
  - Read the measured points for the two highest inputs and distinguish net sorption
    from directly measured equilibrium concentration.
  - Preserve the evidence limited to these samples and the existing isolate, field
    and mineral-surface studies.
  target_ids:
  - habitatmech:GOLD.7bbfe1f8d2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__3a02a0fa.yaml
    role: Authoritative study graph
limitations:
- One composite per site. The plot gives no E-horizon vessel count or dispersion for
  the loading contrasts.
- The mass of phosphorus retained is calculated from solution observations. The three
  locations belong to one catena.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T170804Z-bispgarden-boreal-e-horizon-mineral-surfaces
  relationship: follows_up
```
