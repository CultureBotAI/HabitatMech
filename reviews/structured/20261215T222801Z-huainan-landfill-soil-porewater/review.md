# Field profile of porewater chloride in soil beneath the Huainan landfill

- Review: 20261215T222801Z-huainan-landfill-soil-porewater
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:26:28.978461Z
- Finished UTC: 2026-12-15T22:28:01.672006Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The Huainan borehole provides depth-specific field evidence for landfill soil. It complements the existing laboratory graph on an aged-refuse and cover-soil mixture.

## Scope And Provenance

The natural soil sampled in borehole BH2 at the Huainan municipal landfill.

Selection: Borehole BH2 falls inside the Huainan municipal solid waste landfill footprint. Its depth profile in natural soil includes silty clay and clay. Figure 1 distinguishes BH2 from the boreholes outside the waste and marks the groundwater flow direction.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.de8a7c8184 | data/habitats/terrestrial/landfill__170b6252.yaml | generated | landfill soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.de8a7c8184 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.de8a7c8184 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.de8a7c8184 | The native validation passed. |

## Scientific And Domain Assessments

### Porewater chloride concentrations at three depths beneath the waste footprint

evidence: supported. Targets: habitatmech:GOLD.de8a7c8184.

At reported depths of 2, 7 and 9 m, BH2 chloride concentrations were approximately 650, 700 and 210 mg/L, respectively. The red markers show a nonmonotonic profile. These are rounded graphical readings; no errors or independent replication at each depth are given on the figure.

## Findings

### F1: The landfill soil record lacks the measured Huainan sub-waste soil profile

minor / open / confirmed; issue key: huainan-landfill-soil-porewater.

The existing graph captures methane consumption by prepared mixtures containing landfill cover soil. Xie et al. document the depth distribution of chloride in natural soil beneath a municipal landfill.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured BH2 soil porewater chloride profile from the Huainan landfill and retain the existing amended-matrix experiment.

- Match the borehole and underlying natural soil to the map and site section.
- Check the three graphical chloride values, units, depths and marker color against Figure 4 and keep predictions outside the observed profile.
- Verify the unchanged prior graph, native paths and every other concept, exact canary bytes, strict and closed target checks, overlay and append-only history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/landfill__170b6252.yaml; Definition, GOLD landfill soil path and prior laboratory graph | supports | The prior graph and resolved finding F17 cover the response of a mixture made from Shabei landfill cover soil and aged refuse in a laboratory bottle experiment. The current study concerns a separate location and natural soil beneath the waste. The named study material is one instance of the soil habitat under GOLD 8238 and 8239; the frozen source records no organism assertions. |
| E2 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; Resolved F17 for the landfill soil amended-matrix experiment | supports | The earlier finding is retained with its original disposition. |
| E3 | https://doi.org/10.1007/s11356-015-5504-5; Publisher abstract, site investigation and collected material | supports | The field study collected clayey soil samples beneath and around the Huainan landfill after 17 years of operation and examined their porewater concentrations. The article separately presents a numerical transport analysis. |
| E4 | https://doi.org/10.1007/s11356-015-5504-5; Figure 1, site plan with waste footprint and boreholes | supports | Borehole BH2 falls inside the Huainan municipal solid waste landfill footprint. Its depth profile in natural soil includes silty clay and clay. Figure 1 distinguishes BH2 from the boreholes outside the waste and marks the groundwater flow direction. |
| E5 | https://doi.org/10.1007/s11356-015-5504-5; Figure 2, site cross section through BH1–BH6 | supports | The figure maps soil sample positions below BH2 and distinguishes silty clay and clay from the underlying bedrock. |
| E6 | https://doi.org/10.1007/s11356-015-5504-5; Figure 4, BH2 red open-circle chloride series | supports | At reported depths of 2, 7 and 9 m, BH2 chloride concentrations were approximately 650, 700 and 210 mg/L, respectively. The red markers show a nonmonotonic profile. These are rounded graphical readings; no errors or independent replication at each depth are given on the figure. |

## Limits And Additional Notes

- Depth, geological material and transport history covary at this single sampled borehole. This comparison establishes a spatial pattern in soil pore water. Leachate origin of each chloride ion, source loading, movement through time and advective or diffusive flux cannot be determined from the profile alone.
- The exact analytical sample count or uncertainty per BH2 depth cannot be recovered from Figure 4. Numerical values are approximate.
- The study is an example of soil at a landfill. It cannot identify individual GOLD source specimens. The existing source history, facility distinction and resolved amended-matrix finding remain applicable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T222801Z-huainan-landfill-soil-porewater
kind: record
repository: CultureBotAI/HabitatMech
title: Field profile of porewater chloride in soil beneath the Huainan landfill
started_at: '2026-12-15T22:26:28.978461Z'
finished_at: '2026-12-15T22:28:01.672006Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked original publisher Figures 1, 2 and 4, their captions,
    and the primary article abstract for the site, profile and sample material. A
    second reader independently checked the Figure 4 markers, units and depths.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The Huainan borehole provides depth-specific field evidence for landfill
  soil. It complements the existing laboratory graph on an aged-refuse and cover-soil
  mixture.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/landfill__170b6252.yaml
    sha256: c9179c23222f104c72107d12a36b23db43f96623fc8149f61ea378d2655a6066
    role: context
  - path: data/habitats/terrestrial/landfill__170b6252.yaml
    sha256: 5244d52d00d65487e435f4857db31ad799c3dc98215f8caf7204100703c1ef41
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.de8a7c8184
  label: landfill soil
  path: data/habitats/terrestrial/landfill__170b6252.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/landfill__170b6252.yaml
    role: Authoritative study graph
scope:
  description: The natural soil sampled in borehole BH2 at the Huainan municipal landfill.
  selection: Borehole BH2 falls inside the Huainan municipal solid waste landfill
    footprint. Its depth profile in natural soil includes silty clay and clay. Figure
    1 distinguishes BH2 from the boreholes outside the waste and marks the groundwater
    flow direction.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.de8a7c8184
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/landfill__170b6252.yaml
  locator: Definition, GOLD landfill soil path and prior laboratory graph
  summary: The prior graph and resolved finding F17 cover the response of a mixture
    made from Shabei landfill cover soil and aged refuse in a laboratory bottle experiment.
    The current study concerns a separate location and natural soil beneath the waste.
    The named study material is one instance of the soil habitat under GOLD 8238 and
    8239; the frozen source records no organism assertions.
  snapshot_sha256: 5244d52d00d65487e435f4857db31ad799c3dc98215f8caf7204100703c1ef41
  accessed_at: '2026-12-15T22:28:01.672006Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: Resolved F17 for the landfill soil amended-matrix experiment
  summary: The earlier finding is retained with its original disposition.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
  accessed_at: '2026-12-15T22:28:01.672006Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-015-5504-5
  locator: Publisher abstract, site investigation and collected material
  summary: The field study collected clayey soil samples beneath and around the Huainan
    landfill after 17 years of operation and examined their porewater concentrations.
    The article separately presents a numerical transport analysis.
  snapshot_sha256: b1341788f3b1a476ba9fb8e768b1b7355192e48613b5d3f5378274a2eed8e69c
  accessed_at: '2026-12-15T22:28:01.672006Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-015-5504-5
  locator: Figure 1, site plan with waste footprint and boreholes
  summary: Borehole BH2 falls inside the Huainan municipal solid waste landfill footprint.
    Its depth profile in natural soil includes silty clay and clay. Figure 1 distinguishes
    BH2 from the boreholes outside the waste and marks the groundwater flow direction.
  snapshot_sha256: b6629f4b64f82e050b87d32be950e6f0592731994c476230e924a0c1aa06eab1
  accessed_at: '2026-12-15T22:28:01.672006Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-015-5504-5
  locator: Figure 2, site cross section through BH1–BH6
  summary: The figure maps soil sample positions below BH2 and distinguishes silty
    clay and clay from the underlying bedrock.
  snapshot_sha256: 3982f60c988e8df3584a81d6c1234a9045afe94cc4e675c098dc232046edc470
  accessed_at: '2026-12-15T22:28:01.672006Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-015-5504-5
  locator: Figure 4, BH2 red open-circle chloride series
  summary: At reported depths of 2, 7 and 9 m, BH2 chloride concentrations were approximately
    650, 700 and 210 mg/L, respectively. The red markers show a nonmonotonic profile.
    These are rounded graphical readings; no errors or independent replication at
    each depth are given on the figure.
  snapshot_sha256: 4d52c5fec9e4dcd9a030e6ba3d8b768e5990e51a0f77b3faa0712aef85b2f1b9
  accessed_at: '2026-12-15T22:28:01.672006Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/landfill__170b6252.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/huainan-landfill-soil-porewater/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/huainan-landfill-soil-porewater/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/huainan-landfill-soil-porewater/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Porewater chloride concentrations at three depths beneath the waste footprint
  outcome: supported
  summary: At reported depths of 2, 7 and 9 m, BH2 chloride concentrations were approximately
    650, 700 and 210 mg/L, respectively. The red markers show a nonmonotonic profile.
    These are rounded graphical readings; no errors or independent replication at
    each depth are given on the figure.
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: huainan-landfill-soil-porewater
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The landfill soil record lacks the measured Huainan sub-waste soil profile
  description: The existing graph captures methane consumption by prepared mixtures
    containing landfill cover soil. Xie et al. document the depth distribution of
    chloride in natural soil beneath a municipal landfill.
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
  - habitatmech:GOLD.de8a7c8184
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/landfill__170b6252.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured BH2 soil porewater chloride profile from the Huainan
    landfill and retain the existing amended-matrix experiment.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the borehole and underlying natural soil to the map and site section.
  - Check the three graphical chloride values, units, depths and marker color against
    Figure 4 and keep predictions outside the observed profile.
  - Verify the unchanged prior graph, native paths and every other concept, exact
    canary bytes, strict and closed target checks, overlay and append-only history.
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/landfill__170b6252.yaml
    role: Authoritative study graph
limitations:
- Depth, geological material and transport history covary at this single sampled borehole.
  This comparison establishes a spatial pattern in soil pore water. Leachate origin
  of each chloride ion, source loading, movement through time and advective or diffusive
  flux cannot be determined from the profile alone.
- The exact analytical sample count or uncertainty per BH2 depth cannot be recovered
  from Figure 4. Numerical values are approximate.
- The study is an example of soil at a landfill. It cannot identify individual GOLD
  source specimens. The existing source history, facility distinction and resolved
  amended-matrix finding remain applicable.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: F17 resolved the earlier amended-matrix graph gap. BH2 adds separate
    field evidence on natural landfill soil.
```
