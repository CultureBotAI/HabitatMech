# Field nutrient pools and laboratory respiration in soil beneath Utah biocrusts

- Review: 20261215T215356Z-moab-sub-biocrust-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:51:36.002197Z
- Finished UTC: 2026-12-15T21:53:56.627888Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Beneath moss crusts near Moab, field-collected soil had higher extractable ammonium and phosphate than soil beneath dark cyanobacterial crusts. A separate incubation distinguished the effect of soil origin from the leachate comparison.

## Scope And Provenance

Mineral soil immediately below co-occurring biological crusts at one Utah site.

Selection: The record identifies soil beneath a biological crust in drylands. The existing carbon study used laboratory-grown crusts. Young and colleagues sampled mineral soil beneath natural crusts.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.10fdf7ff5a | data/habitats/terrestrial/sub_biocrust.yaml | generated | sub-biocrust soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.10fdf7ff5a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.10fdf7ff5a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.10fdf7ff5a | The native validation passed. |

## Scientific And Domain Assessments

### Nutrient pools and respiration in mineral soil beneath different surface crusts

evidence: supported. Targets: habitatmech:GOLD.10fdf7ff5a.

Field soils under moss had 2.2 times the extractable ammonium and 1.62 times the extractable phosphate of soils under dark cyanobacterial crusts. Soil origin predicted respiration in the independent incubation. The experiment detected no respiration difference by leachate source.

## Findings

### F1: The record lacks a comparison of soil collected directly beneath natural crusts

minor / open / confirmed; issue key: moab-sub-biocrust-soil.

The existing laboratory study does not represent a field measurement in the underlying mineral soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field nutrient contrasts and the separate leachate-incubation results for collected mineral soil.

- Retain the laboratory-grown biocrust graph.
- Specify the 2–10 cm field layer and the separately collected 2–5 cm incubation soil.
- Distinguish the soil-origin response from the test of leachate source.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sub_biocrust.yaml; Native definition, source attestation and existing graph | supports | The record identifies soil beneath a biological crust in drylands. The existing carbon study used laboratory-grown crusts. Young and colleagues sampled mineral soil beneath natural crusts. |
| E2 | https://doi.org/10.1016/j.geoderma.2021.115495; Publisher-deposited article identity | supports | Vertical movement of soluble carbon and nutrients from biocrusts to subsurface mineral soils |
| E3 | https://escholarship.org/uc/item/7pk678v4; Young et al., methods 2.1 and 2.3, results 3.2.1, 3.2.2 and 3.4, Figures 3C, 3F and 6. | supports | Field soils under moss had 2.2 times the extractable ammonium and 1.62 times the extractable phosphate of soils under dark cyanobacterial crusts. Soil origin predicted respiration in the independent incubation. The experiment detected no respiration difference by leachate source. |

## Limits And Additional Notes

- Nearby co-occurring crust types were sampled at one Utah site.
- The incubation had a 24-hour endpoint. A nonsignificant comparison does not establish equivalence, and the study does not identify a cause for the field contrasts.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T215356Z-moab-sub-biocrust-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Field nutrient pools and laboratory respiration in soil beneath Utah biocrusts
started_at: '2026-12-15T21:51:36.002197Z'
finished_at: '2026-12-15T21:53:56.627888Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the old graph and its applied review with the research
    team's archived manuscript, paying particular attention to separate collection
    depths and years and the tested leachate treatment.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Beneath moss crusts near Moab, field-collected soil had higher extractable
  ammonium and phosphate than soil beneath dark cyanobacterial crusts. A separate
  incubation distinguished the effect of soil origin from the leachate comparison.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sub_biocrust.yaml
    sha256: 2160ef9e9b190585ad2b6b08673e696494cb25e1176f811213d47da394aec24a
    role: target
  - path: reviews/structured/20261210T231707Z-sub-biocrust-soil-applied-carbon/review.yaml
    sha256: e7c8b17bce5f3cf841345fda597797d2f2cfaa1cc5b7637d79ed202ca3ee2c4f
    role: context
targets:
- target_id: habitatmech:GOLD.10fdf7ff5a
  label: sub-biocrust soil
  path: data/habitats/terrestrial/sub_biocrust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Authoritative study graph
scope:
  description: Mineral soil immediately below co-occurring biological crusts at one
    Utah site.
  selection: The record identifies soil beneath a biological crust in drylands. The
    existing carbon study used laboratory-grown crusts. Young and colleagues sampled
    mineral soil beneath natural crusts.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.10fdf7ff5a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sub_biocrust.yaml
  locator: Native definition, source attestation and existing graph
  summary: The record identifies soil beneath a biological crust in drylands. The
    existing carbon study used laboratory-grown crusts. Young and colleagues sampled
    mineral soil beneath natural crusts.
  snapshot_sha256: 2160ef9e9b190585ad2b6b08673e696494cb25e1176f811213d47da394aec24a
  accessed_at: '2026-12-15T21:53:56.627888Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2021.115495
  locator: Publisher-deposited article identity
  summary: Vertical movement of soluble carbon and nutrients from biocrusts to subsurface
    mineral soils
  snapshot_sha256: ad4ca8fc74dac6700b01297b2c286e82aa6cf08ea3781e9d2cd1a55f98d06657
  accessed_at: '2026-12-15T21:53:56.627888Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://escholarship.org/uc/item/7pk678v4
  locator: Young et al., methods 2.1 and 2.3, results 3.2.1, 3.2.2 and 3.4, Figures
    3C, 3F and 6.
  summary: Field soils under moss had 2.2 times the extractable ammonium and 1.62
    times the extractable phosphate of soils under dark cyanobacterial crusts. Soil
    origin predicted respiration in the independent incubation. The experiment detected
    no respiration difference by leachate source.
  snapshot_sha256: 090addf8c841b5364db82a8ce96a0d23fe1a632a60ba147b9c1fad36e163fd5e
  accessed_at: '2026-12-15T21:53:56.627888Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sub_biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/moab-sub-biocrust-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/moab-sub-biocrust-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/moab-sub-biocrust-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nutrient pools and respiration in mineral soil beneath different surface
    crusts
  outcome: supported
  summary: Field soils under moss had 2.2 times the extractable ammonium and 1.62
    times the extractable phosphate of soils under dark cyanobacterial crusts. Soil
    origin predicted respiration in the independent incubation. The experiment detected
    no respiration difference by leachate source.
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: moab-sub-biocrust-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The record lacks a comparison of soil collected directly beneath natural
    crusts
  description: The existing laboratory study does not represent a field measurement
    in the underlying mineral soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field nutrient contrasts and the separate leachate-incubation
    results for collected mineral soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the laboratory-grown biocrust graph.
  - Specify the 2–10 cm field layer and the separately collected 2–5 cm incubation
    soil.
  - Distinguish the soil-origin response from the test of leachate source.
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Authoritative study graph
limitations:
- Nearby co-occurring crust types were sampled at one Utah site.
- The incubation had a 24-hour endpoint. A nonsignificant comparison does not establish
  equivalence, and the study does not identify a cause for the field contrasts.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T231707Z-sub-biocrust-soil-applied-carbon
  relationship: The earlier review covered controlled biocrust growth and tracer measurements.
    The Moab study independently sampled naturally occurring crust–soil interfaces.
```
