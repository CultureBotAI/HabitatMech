# Ammonium-derived nitrogen and gross nitrification in Esparto agricultural soil patches

- Review: 20261219T225359Z-esparto-agricultural-soil-ammonium-tracer-and-gross-nitrification
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T22:51:45.986262Z
- Finished UTC: 2026-12-19T22:53:59.082835Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In undisturbed patches of Tehama loam, about one-third of added ammonium tracer was recovered in the oxidized soil fraction identified as nitrate within 24 hours. The estimated gross nitrification rate averaged 4.81 µg N per g dry soil per day, with no detected response to the earlier unlabelled N pulses.

## Scope And Provenance

Two existing substrate and product edges in the agricultural soil synthesis. The field experiment examined isotope transfer and gross nitrogen transformations over 24 h in 0–8 cm patches under organic tomatoes at Esparto.

Selection: Existing field evidence gives residual stocks at harvest. This experiment estimates gross rates and tracer recovery across a defined 24-hour interval.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e336849836b41e2e2bac49cef99420e5414259c6.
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

### Field isotope recovery and gross nitrification

evidence: supported. Targets: ENVO:00002259.

In undisturbed patches of Tehama loam, about one-third of added ammonium tracer was recovered in the oxidized soil fraction identified as nitrate within 24 hours. The estimated gross nitrification rate averaged 4.81 µg N per g dry soil per day, with no detected response to the earlier unlabelled N pulses. The bulk oxidized-N concentration assay includes nitrite and nitrate. The isotope assay is described for ammonium and nitrate by diffusion and isotope-ratio mass spectrometry. The study gives no separate nitrite recovery.

## Findings

### F1: Two nitrogen transformation edges lack a short-interval field measurement of gross nitrification alongside ammonium tracer recovery

minor / open / confirmed; issue key: esparto-agricultural-soil-ammonium-tracer-and-gross-nitrification.

The existing field study measures harvest stocks. The Esparto experiment separately estimated 24-hour gross rates and the distribution of ammonium tracer in field soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured 24-hour isotope recovery and associated whole-soil gross nitrification estimate to the substrate and product relationships, with assay scope and the preceding N pulse comparison.

- Verify the tracer source, timing, denominator, mean ± SE, experimental unit, and pulse null.
- Keep the reported nitrate fraction separate from bulk oxidized N and retain limits on pathway attribution.
- Preserve all earlier graph evidence, identity, attestations and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/agricultural_soil.yaml; Synthesis edges for ammonium as substrate and nitrate as product | supports | Prior evidence reports residual stocks or phase means. |
| E2 | reviews/structured/20261219T204019Z-craibstone-agricultural-soil-community-marker-time-courses/review.yaml; Craibstone agricultural soil community marker follow-up | supports | A separate soil experiment measured marker copies on the same owner. |
| E3 | DOI:10.1007/s11104-015-2412-x; Original PDF pp. 3–5, Figure 1, Figure 5 and Table 1 on PDF pp. 9–10 | supports | In undisturbed patches of Tehama loam, about one-third of added ammonium tracer was recovered in the oxidized soil fraction identified as nitrate within 24 hours. The estimated gross nitrification rate averaged 4.81 µg N per g dry soil per day, with no detected response to the earlier unlabelled N pulses. |

## Limits And Additional Notes

- The bulk oxidized-N concentration assay includes nitrite and nitrate. The isotope assay is described for ammonium and nitrate by diffusion and isotope-ratio mass spectrometry. The study gives no separate nitrite recovery.
- Each tracer was applied to a different patch within each of five field plots per prior treatment. Initial pools were estimated. Gross rates depend on pool-dilution assumptions.
- The field study did not measure drainage, establish groundwater delivery or identify organism-specific mediation. Other open relationships in the broad synthesis retain their qualifications.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T225359Z-esparto-agricultural-soil-ammonium-tracer-and-gross-nitrification
kind: record
repository: CultureBotAI/HabitatMech
title: Ammonium-derived nitrogen and gross nitrification in Esparto agricultural soil
  patches
started_at: '2026-12-19T22:51:45.986262Z'
finished_at: '2026-12-19T22:53:59.082835Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the author-hosted primary article and plotted outcome
    to independent readings of the field design, Table 1 and Figure 5.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In undisturbed patches of Tehama loam, about one-third of added ammonium
  tracer was recovered in the oxidized soil fraction identified as nitrate within
  24 hours. The estimated gross nitrification rate averaged 4.81 µg N per g dry soil
  per day, with no detected response to the earlier unlabelled N pulses.
source:
  git_revision: e336849836b41e2e2bac49cef99420e5414259c6
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: 9e01517e21dd7b0962115aa82e46e552bb444492deebda8d1aab328ef1bb9a99
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261219T204019Z-craibstone-agricultural-soil-community-marker-time-courses/review.yaml
    sha256: f398901744565b690bd272112a7c7d042bc42eca15c275f199d04dbdbc0ea1a4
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
  description: Two existing substrate and product edges in the agricultural soil synthesis.
    The field experiment examined isotope transfer and gross nitrogen transformations
    over 24 h in 0–8 cm patches under organic tomatoes at Esparto.
  selection: Existing field evidence gives residual stocks at harvest. This experiment
    estimates gross rates and tracer recovery across a defined 24-hour interval.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/agricultural_soil.yaml
  locator: Synthesis edges for ammonium as substrate and nitrate as product
  summary: Prior evidence reports residual stocks or phase means.
  snapshot_sha256: 69c651609805d5d9841d7d4cb4837bb58e6175326ea53d4c7ff87ed17132c1b8
  accessed_at: '2026-12-19T22:53:59.082835Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261219T204019Z-craibstone-agricultural-soil-community-marker-time-courses/review.yaml
  locator: Craibstone agricultural soil community marker follow-up
  summary: A separate soil experiment measured marker copies on the same owner.
  snapshot_sha256: f398901744565b690bd272112a7c7d042bc42eca15c275f199d04dbdbc0ea1a4
  accessed_at: '2026-12-19T22:53:59.082835Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s11104-015-2412-x
  locator: Original PDF pp. 3–5, Figure 1, Figure 5 and Table 1 on PDF pp. 9–10
  summary: In undisturbed patches of Tehama loam, about one-third of added ammonium
    tracer was recovered in the oxidized soil fraction identified as nitrate within
    24 hours. The estimated gross nitrification rate averaged 4.81 µg N per g dry
    soil per day, with no detected response to the earlier unlabelled N pulses.
  snapshot_sha256: fdb525eeb9b486fa813f12e3dd095590597d082239c86d5ee76be52f81b6479d
  accessed_at: '2026-12-19T22:53:59.082835Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-swamp-c384/.temp/esparto-agricultural-soil-ammonium-tracer-and-gross-nitrification/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-swamp-c384/.temp/esparto-agricultural-soil-ammonium-tracer-and-gross-nitrification/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-swamp-c384/.temp/esparto-agricultural-soil-ammonium-tracer-and-gross-nitrification/projected.tsv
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
  topic: Field isotope recovery and gross nitrification
  outcome: supported
  summary: In undisturbed patches of Tehama loam, about one-third of added ammonium
    tracer was recovered in the oxidized soil fraction identified as nitrate within
    24 hours. The estimated gross nitrification rate averaged 4.81 µg N per g dry
    soil per day, with no detected response to the earlier unlabelled N pulses. The
    bulk oxidized-N concentration assay includes nitrite and nitrate. The isotope
    assay is described for ammonium and nitrate by diffusion and isotope-ratio mass
    spectrometry. The study gives no separate nitrite recovery.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: esparto-agricultural-soil-ammonium-tracer-and-gross-nitrification
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Two nitrogen transformation edges lack a short-interval field measurement
    of gross nitrification alongside ammonium tracer recovery
  description: The existing field study measures harvest stocks. The Esparto experiment
    separately estimated 24-hour gross rates and the distribution of ammonium tracer
    in field soil.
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
  description: Add the measured 24-hour isotope recovery and associated whole-soil
    gross nitrification estimate to the substrate and product relationships, with
    assay scope and the preceding N pulse comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the tracer source, timing, denominator, mean ± SE, experimental unit, and
    pulse null.
  - Keep the reported nitrate fraction separate from bulk oxidized N and retain limits
    on pathway attribution.
  - Preserve all earlier graph evidence, identity, attestations and history.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- The bulk oxidized-N concentration assay includes nitrite and nitrate. The isotope
  assay is described for ammonium and nitrate by diffusion and isotope-ratio mass
  spectrometry. The study gives no separate nitrite recovery.
- Each tracer was applied to a different patch within each of five field plots per
  prior treatment. Initial pools were estimated. Gross rates depend on pool-dilution
  assumptions.
- The field study did not measure drainage, establish groundwater delivery or identify
  organism-specific mediation. Other open relationships in the broad synthesis retain
  their qualifications.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T204019Z-craibstone-agricultural-soil-community-marker-time-courses
  relationship: follows_up
```
