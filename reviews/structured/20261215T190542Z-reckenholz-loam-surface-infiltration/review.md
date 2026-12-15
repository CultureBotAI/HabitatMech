# Wheel compaction and surface water infiltration in agricultural loam at Zürich-Reckenholz

- Review: 20261215T190542Z-reckenholz-loam-surface-infiltration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T19:04:33.285869Z
- Finished UTC: 2026-12-15T19:05:42.525034Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Full-plot wheel compaction reduced the measured steady-state surface infiltration rate at one cultivated Swiss field. The field operator calls the site soil loam and the original block measurements establish its texture range.

## Scope And Provenance

The immediate response of agricultural soil to experimentally applied wheel traffic at the Zürich-Reckenholz observatory.

Selection: The same site has documented agricultural use, a site-level loam designation and a direct surface infiltration comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.842c30e44d | data/habitats/terrestrial/agricultural_loam_soil.yaml | generated | agricultural loam soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | habitatmech:GOLD.842c30e44d | Baseline passed closed-schema validation. |
| Candidate graphs | passed | True | habitatmech:GOLD.842c30e44d | Both the existing DCD graph and proposed field graph passed native validation. |
| Projected record | passed | True | habitatmech:GOLD.842c30e44d | The prospective two-graph record passed strict validation. |
| Complete native projection | passed | True | habitatmech:GOLD.842c30e44d | Only this owner changed across 3,218 native concepts. All assigned paths matched. The old graph and existing event list matched the baseline. |

## Scientific And Domain Assessments

### Field and soil texture

identity: supported. Targets: habitatmech:GOLD.842c30e44d.

The current native definition combines agricultural use and loam texture. The field source and its operator both supply location-specific evidence. The source table describes texture variability, so the proposed node qualifies the designation at field scale.

### Measured compaction effect

graph: supported. Targets: habitatmech:GOLD.842c30e44d.

Interpret the first post-traffic comparison using the control and compacted plot means in Figure 2. State the surface measurement, units, three replicate blocks and within-plot subsampling. The author-reported P value applies to the compaction effect.

### Study independence and finding lineage

graph: supported. Targets: habitatmech:GOLD.842c30e44d.

The new Swiss surface measurement comes from a different trial than the earlier Hangzhou incubation. The Reckenholz studies and trial operator describe one experiment. The shared prior finding F40 remains resolved.

## Findings

### F1: Field infiltration under wheel compaction is missing from agricultural loam soil

minor / open / confirmed; issue key: gold-842c30e44d-reckenholz-infiltration.

A replicated comparison at Zürich-Reckenholz adds a physical field response independently of the earlier Hangzhou inhibitor study.

## Recommended Actions And Acceptance Checks

### ACT1

Add the bounded field compaction graph with a native event and matching session history.

- Compare the new edge to the first post-treatment points in Figure 2, the applied three-pass field treatment and the short-term result in section 3.1.
- Preserve the existing graph and all earlier history bytes. Check the native projected record, forced canary and strict validation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_loam_soil.yaml; GOLD ecosystem 4244, record definition, existing graph and history | supports | GOLD places agricultural soil under loam. The attestation counts 77 organisms. The existing Hangzhou DCD study is a laboratory incubation and its four responses already have separate support. |
| E2 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F40, texture-qualified-soil-experimental-graph-gaps | supports | The prior shared completeness finding was resolved for agricultural loam and sandy grassland soil after addition of their original experiments. |
| E3 | https://doi.org/10.1002/saj2.20240; Methods 2.1–2.2, Results 3.1 and Figure 2 | supports | At Zürich-Reckenholz, a previously cultivated arable field was sown to ley. Full-plot traffic in March 2014 reduced measured surface water infiltration. The first post-treatment plot means were near 0.01 mm/min under compaction and approximately 8 mm/min in controls. The authors summarize the reduction as three orders of magnitude (P &lt; 0.05). Each treatment combination was replicated across three blocks. |
| E4 | https://www.agroscope.admin.ch/en/soil-structure-observatory-sso-pressure-on-soils-is-increasing; Agroscope, Soil Structure Observatory, site and key data | supports | The trial operator locates the experiment at Zürich-Reckenholz and explicitly names its soil texture as loam. |
| E5 | https://doi.org/10.2136/vzj2016.11.0118; Keller et al. (2017), Study Site and Pre-compaction Field Management, Table 1 | supports | Topsoil at 0–0.2 m in the three blocks had 25.4–27.5% clay, 46.4–51.8% silt and 22.8–26.1% sand, with different block means. The site description calls its texture loamy. |

## Limits And Additional Notes

- The field-level texture name covers measured variation among blocks. The paper and field station provide differently rounded or scoped particle-size summaries.
- The endpoint measures steady-state infiltration in a ring with a 5 mm head. Plot readings are not runoff volumes, erosion rates or basin recharge.
- The experiment did not identify any of the 77 GOLD organisms or measure a general effect of loam texture.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T190542Z-reckenholz-loam-surface-infiltration
kind: record
repository: CultureBotAI/HabitatMech
title: Wheel compaction and surface water infiltration in agricultural loam at Zürich-Reckenholz
started_at: '2026-12-15T19:04:33.285869Z'
finished_at: '2026-12-15T19:05:42.525034Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the primary experiment, original figure,
    depth-specific texture table and trial operator’s site description. A second reader
    independently checked the study design, reported infiltration effect and soil
    texture table.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Full-plot wheel compaction reduced the measured steady-state surface infiltration
  rate at one cultivated Swiss field. The field operator calls the site soil loam
  and the original block measurements establish its texture range.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/agricultural_loam_soil.yaml
    sha256: 2c3bd8c1193b6e2f80852e103f2a8bda73111c1ab691e395e76c50e884259a3e
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/agricultural_loam_soil.yaml
    sha256: 1100d8577db3936725ff0e884c9d448dcb288f94273b6e5e1bbf53f1f185434f
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T145056Z-texture-qualified-soil-experiments/review.yaml
    sha256: e4bc4534d24f326d2ad00be2c98f91a34b080a773a32a22bece6f8a5828a6832
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.842c30e44d
  label: agricultural loam soil
  path: data/habitats/terrestrial/agricultural_loam_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Authoritative causal-graph overlay
scope:
  description: The immediate response of agricultural soil to experimentally applied
    wheel traffic at the Zürich-Reckenholz observatory.
  selection: The same site has documented agricultural use, a site-level loam designation
    and a direct surface infiltration comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.842c30e44d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_loam_soil.yaml
  locator: GOLD ecosystem 4244, record definition, existing graph and history
  accessed_at: '2026-12-15T19:05:42.525034Z'
  support: supports
  summary: GOLD places agricultural soil under loam. The attestation counts 77 organisms.
    The existing Hangzhou DCD study is a laboratory incubation and its four responses
    already have separate support.
  snapshot_sha256: 1100d8577db3936725ff0e884c9d448dcb288f94273b6e5e1bbf53f1f185434f
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F40, texture-qualified-soil-experimental-graph-gaps
  accessed_at: '2026-12-15T19:05:42.525034Z'
  support: supports
  summary: The prior shared completeness finding was resolved for agricultural loam
    and sandy grassland soil after addition of their original experiments.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/saj2.20240
  locator: Methods 2.1–2.2, Results 3.1 and Figure 2
  accessed_at: '2026-12-15T19:05:42.525034Z'
  support: supports
  summary: At Zürich-Reckenholz, a previously cultivated arable field was sown to
    ley. Full-plot traffic in March 2014 reduced measured surface water infiltration.
    The first post-treatment plot means were near 0.01 mm/min under compaction and
    approximately 8 mm/min in controls. The authors summarize the reduction as three
    orders of magnitude (P < 0.05). Each treatment combination was replicated across
    three blocks.
  snapshot_sha256: a2c28582edc83d328070fa7d66b07986f359ed78457f27e1c90a47868ea0a89a
- evidence_id: E4
  kind: primary_source
  reference: https://www.agroscope.admin.ch/en/soil-structure-observatory-sso-pressure-on-soils-is-increasing
  locator: Agroscope, Soil Structure Observatory, site and key data
  accessed_at: '2026-12-15T19:05:42.525034Z'
  support: supports
  summary: The trial operator locates the experiment at Zürich-Reckenholz and explicitly
    names its soil texture as loam.
  snapshot_sha256: 2487c066b0d3c3628a16848fb7ce173035389d7ce0beea5712a341f1530627e0
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2136/vzj2016.11.0118
  locator: Keller et al. (2017), Study Site and Pre-compaction Field Management, Table
    1
  accessed_at: '2026-12-15T19:05:42.525034Z'
  support: supports
  summary: Topsoil at 0–0.2 m in the three blocks had 25.4–27.5% clay, 46.4–51.8%
    silt and 22.8–26.1% sand, with different block means. The site description calls
    its texture loamy.
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/terrestrial/agricultural_loam_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: Baseline passed closed-schema validation.
- check_id: C2
  name: Candidate graphs
  command: just validate-causal .temp/reckenholz/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: Both the existing DCD graph and proposed field graph passed native validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/reckenholz/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: The prospective two-graph record passed strict validation.
- check_id: C4
  name: Complete native projection
  command: python .temp/reckenholz/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: Only this owner changed across 3,218 native concepts. All assigned paths
    matched. The old graph and existing event list matched the baseline.
assessments:
- assessment_id: A1
  area: identity
  topic: Field and soil texture
  outcome: supported
  target_ids:
  - habitatmech:GOLD.842c30e44d
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  summary: The current native definition combines agricultural use and loam texture.
    The field source and its operator both supply location-specific evidence. The
    source table describes texture variability, so the proposed node qualifies the
    designation at field scale.
- assessment_id: A2
  area: graph
  topic: Measured compaction effect
  outcome: supported
  target_ids:
  - habitatmech:GOLD.842c30e44d
  evidence_ids:
  - E3
  summary: Interpret the first post-traffic comparison using the control and compacted
    plot means in Figure 2. State the surface measurement, units, three replicate
    blocks and within-plot subsampling. The author-reported P value applies to the
    compaction effect.
- assessment_id: A3
  area: graph
  topic: Study independence and finding lineage
  outcome: supported
  target_ids:
  - habitatmech:GOLD.842c30e44d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The new Swiss surface measurement comes from a different trial than the
    earlier Hangzhou incubation. The Reckenholz studies and trial operator describe
    one experiment. The shared prior finding F40 remains resolved.
findings:
- finding_id: F1
  issue_key: gold-842c30e44d-reckenholz-infiltration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field infiltration under wheel compaction is missing from agricultural loam
    soil
  description: A replicated comparison at Zürich-Reckenholz adds a physical field
    response independently of the earlier Hangzhou inhibitor study.
  target_ids:
  - habitatmech:GOLD.842c30e44d
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Authoritative causal-graph overlay
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Add the bounded field compaction graph with a native event and matching
    session history.
  target_ids:
  - habitatmech:GOLD.842c30e44d
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Authoritative causal-graph overlay
  acceptance_checks:
  - Compare the new edge to the first post-treatment points in Figure 2, the applied
    three-pass field treatment and the short-term result in section 3.1.
  - Preserve the existing graph and all earlier history bytes. Check the native projected
    record, forced canary and strict validation.
limitations:
- The field-level texture name covers measured variation among blocks. The paper and
  field station provide differently rounded or scoped particle-size summaries.
- The endpoint measures steady-state infiltration in a ring with a 5 mm head. Plot
  readings are not runoff volumes, erosion rates or basin recharge.
- The experiment did not identify any of the 77 GOLD organisms or measure a general
  effect of loam texture.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T145056Z-texture-qualified-soil-experiments
  relationship: The original shared review assessed field origin and texture of the
    Hangzhou incubation material.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The earlier shared F40 was resolved after applying the Hangzhou and
    sandy-grassland graphs.
```
