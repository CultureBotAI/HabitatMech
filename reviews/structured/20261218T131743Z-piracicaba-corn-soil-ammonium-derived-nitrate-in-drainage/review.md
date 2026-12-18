# Field estimates of ammonium-derived nitrate passing 80 cm in a Piracicaba corn soil

- Review: 20261218T131743Z-piracicaba-corn-soil-ammonium-derived-nitrate-in-drainage
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T13:16:29.934967Z
- Finished UTC: 2026-12-18T13:17:43.750266Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

More total nitrate passed 80 cm under the 60–60 fertilizer split, while the source-derived share expressed as a mass was larger under the 30–90 split. Concentrations and hydraulic gradients were observed, and the transport and attributed masses were calculated.

## Scope And Provenance

One existing synthesis edge on nitrification as a source of nitrate for leaching. The isotope comparison comes from four field blocks during one Brazilian corn season.

Selection: The existing edge cites a review. Tracing labelled ammonium fertilizer provides an independent field estimate of its contribution to nitrate movement across a defined depth.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f9733bf83f217eee7c3d031df1e55c856c44ed7d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002259 | data/habitats/terrestrial/agricultural_soil.yaml | generated | agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002259 | The native validation passed. |
| overlay | passed | True | ENVO:00002259 | The native validation passed. |
| strict | passed | True | ENVO:00002259 | The native validation passed. |

## Scientific And Domain Assessments

### Nitrate transported below the sampled upper soil profile following ammonium fertilization

evidence: supported. Targets: ENVO:00002259.

Table 4 reports estimated fertilizer-derived nitrate of 3.00 and 1.39 kg nitrate/ha in the 30–90 and 60–60 treatments, respectively, with different Tukey letters. The estimated total nitrate fluxes were 68.35 and 95.61 kg nitrate/ha. The abstract reverses the treatment attribution of the fertilizer-derived mass. In days 30–60 the corresponding fertilizer-derived masses were 1.79 and 0.28 kg nitrate/ha.

## Findings

### F1: The nitrification-to-leaching relationship lacks a source-specific field estimate for nitrate transport

minor / open / confirmed; issue key: piracicaba-corn-soil-ammonium-derived-nitrate-in-drainage.

A review explains that nitrification supplies nitrate to drainage. The original field evidence elsewhere on the record supports nitrate export but did not identify which exported nitrogen originated from ammonium.

## Recommended Actions And Acceptance Checks

### ACT1

Add partial primary field evidence for ammonium-derived nitrate passing the 80-cm soil depth, with the measured concentrations distinguished from estimated flux.

- Check both fertilizer splits and the direction, units and Tukey letters for total and source-attributed nitrate.
- Check the depth, number of field blocks and repeated sampling and preserve the distinction between directly measured concentrations and estimated total transfer.
- Verify all previous graphs, nodes, edges and evidence items survive regeneration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/agricultural_soil.yaml; Agricultural nitrogen nitrification loss, nitrification supplies nitrate for soil nitrogen loss | supports | A review supports the process that can supply nitrate for subsequent export. The separate Lincoln study measured leaching under treatments without isotopically distinguishing the source of the leached nitrate. |
| E2 | reviews/structured/20261218T131116Z-enon-sandy-loam-ammonium-derived-nitrate-at-corn-harvest/review.yaml; Enon field soil ammonium-derived nitrate at corn harvest | supports | The Enon field study measured a residual soil nitrate stock derived from ammonium fertilizer. It did not measure export in drainage. |
| E3 | DOI:10.1590/S0103-90162006000500011; Fernandes, Libardi and Carvalho, pp. 484–489, field design, soil-water flow and nitrate leaching, equation 6 and its footnote, and Table 4 on p. 488. | supports | The field experiment measured nitrate concentration in soil solution. The authors estimated total and fertilizer-derived nitrate fluxes past 80 cm using water potentials and isotope measurements. |

## Limits And Additional Notes

- The reported transport depends on calculated water flux and isotope data available at eight visits across the full study. The authors describe a distilled soil-solution fraction for the isotope measurement. They do not separately document nitrate-specific recovery from that fraction.
- The abstract reverses the fertilizer-derived treatment ordering. The seasonal source percentages do not reproduce the ratio of the published mean masses. The source-derived entry in each final 30-day arm exceeds its reported total, so that interval cannot support a quantitative source fraction.
- One site and one first corn cycle supplied this comparison. Flux across 80 cm does not establish delivery to groundwater or a gross nitrification rate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T131743Z-piracicaba-corn-soil-ammonium-derived-nitrate-in-drainage
kind: record
repository: CultureBotAI/HabitatMech
title: Field estimates of ammonium-derived nitrate passing 80 cm in a Piracicaba corn
  soil
started_at: '2026-12-18T13:16:29.934967Z'
finished_at: '2026-12-18T13:17:43.750266Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent readers inspected the published treatment labels,
    units and comparison letters. The annual estimates, source attribution and discrepancies
    were checked against the Methods, abstract and Results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: More total nitrate passed 80 cm under the 60–60 fertilizer split, while the
  source-derived share expressed as a mass was larger under the 30–90 split. Concentrations
  and hydraulic gradients were observed, and the transport and attributed masses were
  calculated.
source:
  git_revision: f9733bf83f217eee7c3d031df1e55c856c44ed7d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: 58a77d4473f96ff126ca3d6e7b11726329a371b4d947c14c99b7b2b3c4094a5a
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261218T131116Z-enon-sandy-loam-ammonium-derived-nitrate-at-corn-harvest/review.yaml
    sha256: 2ebf9c6383ffcfe60ad8fdac5cfa55ca491b5c41ea01f173cc0018e5bf770a4a
    role: context
targets:
- target_id: ENVO:00002259
  label: agricultural soil
  path: data/habitats/terrestrial/agricultural_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
scope:
  description: One existing synthesis edge on nitrification as a source of nitrate
    for leaching. The isotope comparison comes from four field blocks during one Brazilian
    corn season.
  selection: The existing edge cites a review. Tracing labelled ammonium fertilizer
    provides an independent field estimate of its contribution to nitrate movement
    across a defined depth.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/agricultural_soil.yaml
  locator: Agricultural nitrogen nitrification loss, nitrification supplies nitrate
    for soil nitrogen loss
  summary: A review supports the process that can supply nitrate for subsequent export.
    The separate Lincoln study measured leaching under treatments without isotopically
    distinguishing the source of the leached nitrate.
  snapshot_sha256: e23a0d6495396e97ea5f3fd1f3f427c0adf16b79f9dd4018b3014eab6d50dba1
  accessed_at: '2026-12-18T13:17:43.750266Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261218T131116Z-enon-sandy-loam-ammonium-derived-nitrate-at-corn-harvest/review.yaml
  locator: Enon field soil ammonium-derived nitrate at corn harvest
  summary: The Enon field study measured a residual soil nitrate stock derived from
    ammonium fertilizer. It did not measure export in drainage.
  snapshot_sha256: 2ebf9c6383ffcfe60ad8fdac5cfa55ca491b5c41ea01f173cc0018e5bf770a4a
  accessed_at: '2026-12-18T13:17:43.750266Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1590/S0103-90162006000500011
  locator: Fernandes, Libardi and Carvalho, pp. 484–489, field design, soil-water
    flow and nitrate leaching, equation 6 and its footnote, and Table 4 on p. 488.
  summary: The field experiment measured nitrate concentration in soil solution. The
    authors estimated total and fertilizer-derived nitrate fluxes past 80 cm using
    water potentials and isotope measurements.
  snapshot_sha256: d8d0fe9fcbe5cc312a1bd73eefcc28e1742ab4f988c33943a050712ebba889a7
  accessed_at: '2026-12-18T13:17:43.750266Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/piracicaba-corn-soil-ammonium-derived-nitrate-in-drainage/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/piracicaba-corn-soil-ammonium-derived-nitrate-in-drainage/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/piracicaba-corn-soil-ammonium-derived-nitrate-in-drainage/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrate transported below the sampled upper soil profile following ammonium
    fertilization
  outcome: supported
  summary: Table 4 reports estimated fertilizer-derived nitrate of 3.00 and 1.39 kg
    nitrate/ha in the 30–90 and 60–60 treatments, respectively, with different Tukey
    letters. The estimated total nitrate fluxes were 68.35 and 95.61 kg nitrate/ha.
    The abstract reverses the treatment attribution of the fertilizer-derived mass.
    In days 30–60 the corresponding fertilizer-derived masses were 1.79 and 0.28 kg
    nitrate/ha.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: piracicaba-corn-soil-ammonium-derived-nitrate-in-drainage
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The nitrification-to-leaching relationship lacks a source-specific field
    estimate for nitrate transport
  description: A review explains that nitrification supplies nitrate to drainage.
    The original field evidence elsewhere on the record supports nitrate export but
    did not identify which exported nitrogen originated from ammonium.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add partial primary field evidence for ammonium-derived nitrate passing
    the 80-cm soil depth, with the measured concentrations distinguished from estimated
    flux.
  finding_ids:
  - F1
  acceptance_checks:
  - Check both fertilizer splits and the direction, units and Tukey letters for total
    and source-attributed nitrate.
  - Check the depth, number of field blocks and repeated sampling and preserve the
    distinction between directly measured concentrations and estimated total transfer.
  - Verify all previous graphs, nodes, edges and evidence items survive regeneration.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- The reported transport depends on calculated water flux and isotope data available
  at eight visits across the full study. The authors describe a distilled soil-solution
  fraction for the isotope measurement. They do not separately document nitrate-specific
  recovery from that fraction.
- The abstract reverses the fertilizer-derived treatment ordering. The seasonal source
  percentages do not reproduce the ratio of the published mean masses. The source-derived
  entry in each final 30-day arm exceeds its reported total, so that interval cannot
  support a quantitative source fraction.
- One site and one first corn cycle supplied this comparison. Flux across 80 cm does
  not establish delivery to groundwater or a gross nitrification rate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T131116Z-enon-sandy-loam-ammonium-derived-nitrate-at-corn-harvest
  relationship: The earlier field study measured labelled ammonium remaining in nitrate
    in a soil profile. The Piracicaba study estimated transport across an 80-cm plane
    in a different corn field.
```
