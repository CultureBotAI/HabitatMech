# Effects of seasonal snow fencing on mire peat at Storflaket

- Review: 20261215T194343Z-storflaket-mire-peat-snow
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T19:42:26.640659Z
- Finished UTC: 2026-12-15T19:43:43.880022Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Six seasonally snow-fenced plots on one permafrost peat plateau had warmer shallow peat in winter and a deeper active layer than six randomly allocated ambient controls. The study also measured greater plot-centre depression and higher shallow peat water content in 2012.

## Scope And Provenance

The physical response of mire peat soil on the Storflaket plateau to seasonal snow fencing.

Selection: A field experiment placeable on the exact mire peat soil material, independently of the existing Victor Fen core study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3839b46c20 | data/habitats/terrestrial/mire_peat_soil.yaml | generated | mire peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | habitatmech:GOLD.3839b46c20 | The current record passed native closed-schema validation. |
| Candidate graphs | passed | True | habitatmech:GOLD.3839b46c20 | The original and appended graphs passed native validation. |
| Projected record | passed | True | habitatmech:GOLD.3839b46c20 | The proposed two-graph record passed strict validation. |
| Complete native projection | passed | True | habitatmech:GOLD.3839b46c20 | One record changed among 3,218. All assigned paths matched, as did the original graph and all existing events. |

## Scientific And Domain Assessments

### Peat material within a mire

identity: supported. Targets: habitatmech:GOLD.3839b46c20.

The source sampled soil in the organic surface layer of a peat plateau. The thaw-depth measurements refer to the entire seasonal profile. The published field site is an independent habitat example.

### Plot replication, depths and time

graph: supported. Targets: habitatmech:GOLD.3839b46c20.

Independent treatment allocation was at the level of the 12 plots at one site. Separate outcome edges describe the shallow temperature, late-season thaw depth, local depression and shallow water content. The last two measurements use their stated 2012 reference and dates.

### Distinct experiment and existing lineage

graph: supported. Targets: habitatmech:GOLD.3839b46c20.

The 2013 Storflaket field manipulation differs from both the Canadian core incubation and the single-pair Finland comparison cited in the Discussion. The prior shared F28 remains resolved.

## Findings

### F1: The mire peat record lacks the Storflaket snow-fence field experiment

minor / open / confirmed; issue key: gold-3839b46c20-storflaket-snow-field-response.

Johansson et al. measured thermal and hydrological responses in plots on a Swedish peat plateau. The sole existing graph covers an independent Canadian core incubation.

## Recommended Actions And Acceptance Checks

### ACT1

Append the bounded Storflaket field experiment to the native mire peat overlay and record its native event and session history.

- Compare the four response edges with sections 3.1–3.3 and the plotted control and fenced groups. Preserve sampling depth, plot replication, spatial reference and year.
- Check that the forced native canary equals the projected record with the new event and that the prior Victor Fen graph and earlier events retain their bytes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mire_peat_soil.yaml; Mire peat soil, GOLD 5809, parent, definition and existing graph | supports | The generated record identifies peat soil from a peat-forming wetland and retains the Victor Fen laboratory incubation. |
| E2 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F28, peat-soil-material-experimental-graph-gaps | supports | The earlier shared gap was resolved following curation of four peat soil targets. Its mire graph reused the Victor Fen surface-peat incubation. |
| E3 | https://doi.org/10.1088/1748-9326/8/3/035025; Sections 2.1–2.4, Table 1 and Figure 1, pp. 2–5 | supports | In autumn 2005 six of 12 plots on the western Storflaket peat plateau in northern Sweden were randomly selected to receive seasonal snow fences. The remaining plots had ambient snow. The organic layer is reported as 60–90 cm thick. All plots had temperature loggers at 15 cm. |
| E4 | https://doi.org/10.1088/1748-9326/8/3/035025; Results 3.1–3.2, Figures 3 and 4, pp. 5–6 | supports | Mean November–April temperature at 15 cm was −1.6 °C under fencing and −3.1 °C in controls across seven winters (P &lt; 0.001). The text gives September thaw depths of 65 and 67 cm at baseline, then 77 and 61 cm in 2012, respectively. Several 2012 sampling points exceeded the probe length. |
| E5 | https://doi.org/10.1088/1748-9326/8/3/035025; Sections 2.3, 3.2 and 3.3, pp. 5–6 | supports | The summer 2012 plot-centre depression was 24 ± 2.8 versus 5 ± 2.6 cm, measured below adjacent ground. In September 2012 a probe inserted to 6 cm gave volumetric water content of 65 ± 9.6% versus 36 ± 3.9%. Both comparisons give fenced then control means with standard errors. |

## Limits And Additional Notes

- The treatment was replicated at one plateau. Successive winters, individual temperature records and probe positions are repeated observations. The 50 cm temperature series came from one plot per arm.
- Some treated 2012 thaw depths exceeded the 1 m rod. The summer surface-depression comparison used surrounding ground as its reference. Water-content probe counts for the September comparison were not specified.
- Sampling does not identify a GOLD specimen. The study gives no direct measurement isolating a mediator among the four endpoints.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T194343Z-storflaket-mire-peat-snow
kind: record
repository: CultureBotAI/HabitatMech
title: Effects of seasonal snow fencing on mire peat at Storflaket
started_at: '2026-12-15T19:42:26.640659Z'
finished_at: '2026-12-15T19:43:43.880022Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original Johansson article, experimental
    design, measurement protocols and outcomes and inspected the plotted temperature
    and thaw results. A second reader independently checked the treatment and replication,
    winter temperature, active layer and relative surface-depression measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Six seasonally snow-fenced plots on one permafrost peat plateau had warmer
  shallow peat in winter and a deeper active layer than six randomly allocated ambient
  controls. The study also measured greater plot-centre depression and higher shallow
  peat water content in 2012.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mire_peat_soil.yaml
    sha256: d84bd4fd4f20bb29482c188c54bf851bab0adfb8269fb98165a1edbaaf915fa5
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
  - path: data/habitats/terrestrial/mire_peat_soil.yaml
    sha256: 55000b70d430f9bcd656b4b12f8237cd149901eb0371ff67f88e46e1871ab2a7
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T160525Z-peat-soil-material-perturbation-contexts/review.yaml
    sha256: 66a5bde7f26a4d5f3c0c8b9a64aff7d51711e2f5b8e71e4bff364eb7687fda90
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.3839b46c20
  label: mire peat soil
  path: data/habitats/terrestrial/mire_peat_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Authoritative causal-graph overlay
scope:
  description: The physical response of mire peat soil on the Storflaket plateau to
    seasonal snow fencing.
  selection: A field experiment placeable on the exact mire peat soil material, independently
    of the existing Victor Fen core study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3839b46c20
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mire_peat_soil.yaml
  locator: Mire peat soil, GOLD 5809, parent, definition and existing graph
  accessed_at: '2026-12-15T19:43:43.880022Z'
  support: supports
  summary: The generated record identifies peat soil from a peat-forming wetland and
    retains the Victor Fen laboratory incubation.
  snapshot_sha256: 55000b70d430f9bcd656b4b12f8237cd149901eb0371ff67f88e46e1871ab2a7
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F28, peat-soil-material-experimental-graph-gaps
  accessed_at: '2026-12-15T19:43:43.880022Z'
  support: supports
  summary: The earlier shared gap was resolved following curation of four peat soil
    targets. Its mire graph reused the Victor Fen surface-peat incubation.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1088/1748-9326/8/3/035025
  locator: Sections 2.1–2.4, Table 1 and Figure 1, pp. 2–5
  accessed_at: '2026-12-15T19:43:43.880022Z'
  support: supports
  summary: In autumn 2005 six of 12 plots on the western Storflaket peat plateau in
    northern Sweden were randomly selected to receive seasonal snow fences. The remaining
    plots had ambient snow. The organic layer is reported as 60–90 cm thick. All plots
    had temperature loggers at 15 cm.
  snapshot_sha256: ed7184d0cc3d683c95ee86d47c1d1d46be11dcfcb0e5ef5b7e208e8b186a6a6f
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1088/1748-9326/8/3/035025
  locator: Results 3.1–3.2, Figures 3 and 4, pp. 5–6
  accessed_at: '2026-12-15T19:43:43.880022Z'
  support: supports
  summary: Mean November–April temperature at 15 cm was −1.6 °C under fencing and
    −3.1 °C in controls across seven winters (P < 0.001). The text gives September
    thaw depths of 65 and 67 cm at baseline, then 77 and 61 cm in 2012, respectively.
    Several 2012 sampling points exceeded the probe length.
  snapshot_sha256: ed7184d0cc3d683c95ee86d47c1d1d46be11dcfcb0e5ef5b7e208e8b186a6a6f
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1088/1748-9326/8/3/035025
  locator: Sections 2.3, 3.2 and 3.3, pp. 5–6
  accessed_at: '2026-12-15T19:43:43.880022Z'
  support: supports
  summary: The summer 2012 plot-centre depression was 24 ± 2.8 versus 5 ± 2.6 cm,
    measured below adjacent ground. In September 2012 a probe inserted to 6 cm gave
    volumetric water content of 65 ± 9.6% versus 36 ± 3.9%. Both comparisons give
    fenced then control means with standard errors.
  snapshot_sha256: ed7184d0cc3d683c95ee86d47c1d1d46be11dcfcb0e5ef5b7e208e8b186a6a6f
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/terrestrial/mire_peat_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: The current record passed native closed-schema validation.
- check_id: C2
  name: Candidate graphs
  command: just validate-causal .temp/storflaket/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: The original and appended graphs passed native validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/storflaket/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: The proposed two-graph record passed strict validation.
- check_id: C4
  name: Complete native projection
  command: python .temp/storflaket/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: One record changed among 3,218. All assigned paths matched, as did the
    original graph and all existing events.
assessments:
- assessment_id: A1
  area: identity
  topic: Peat material within a mire
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3839b46c20
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The source sampled soil in the organic surface layer of a peat plateau.
    The thaw-depth measurements refer to the entire seasonal profile. The published
    field site is an independent habitat example.
- assessment_id: A2
  area: graph
  topic: Plot replication, depths and time
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3839b46c20
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Independent treatment allocation was at the level of the 12 plots at one
    site. Separate outcome edges describe the shallow temperature, late-season thaw
    depth, local depression and shallow water content. The last two measurements use
    their stated 2012 reference and dates.
- assessment_id: A3
  area: graph
  topic: Distinct experiment and existing lineage
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3839b46c20
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The 2013 Storflaket field manipulation differs from both the Canadian core
    incubation and the single-pair Finland comparison cited in the Discussion. The
    prior shared F28 remains resolved.
findings:
- finding_id: F1
  issue_key: gold-3839b46c20-storflaket-snow-field-response
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The mire peat record lacks the Storflaket snow-fence field experiment
  description: Johansson et al. measured thermal and hydrological responses in plots
    on a Swedish peat plateau. The sole existing graph covers an independent Canadian
    core incubation.
  target_ids:
  - habitatmech:GOLD.3839b46c20
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Authoritative causal-graph overlay
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Append the bounded Storflaket field experiment to the native mire peat
    overlay and record its native event and session history.
  target_ids:
  - habitatmech:GOLD.3839b46c20
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Authoritative causal-graph overlay
  acceptance_checks:
  - Compare the four response edges with sections 3.1–3.3 and the plotted control
    and fenced groups. Preserve sampling depth, plot replication, spatial reference
    and year.
  - Check that the forced native canary equals the projected record with the new event
    and that the prior Victor Fen graph and earlier events retain their bytes.
limitations:
- The treatment was replicated at one plateau. Successive winters, individual temperature
  records and probe positions are repeated observations. The 50 cm temperature series
  came from one plot per arm.
- Some treated 2012 thaw depths exceeded the 1 m rod. The summer surface-depression
  comparison used surrounding ground as its reference. Water-content probe counts
  for the September comparison were not specified.
- Sampling does not identify a GOLD specimen. The study gives no direct measurement
  isolating a mediator among the four endpoints.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T160525Z-peat-soil-material-perturbation-contexts
  relationship: Original four-owner peat review including the Victor Fen source for
    mire peat soil.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The subsequent applied review resolved the original four-owner peat
    finding F28.
```
