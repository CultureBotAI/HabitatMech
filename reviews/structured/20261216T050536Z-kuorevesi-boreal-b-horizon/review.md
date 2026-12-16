# Phosphorus in soil water and organic carbon in two B1 strata at Kuorevesi

- Review: 20261216T050536Z-kuorevesi-boreal-b-horizon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T05:02:33.233203Z
- Finished UTC: 2026-12-16T05:05:36.917338Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Mean total phosphorus in centrifuged soil water was 148 ± 41 µg/L in the upper 3 cm of the furrow B1 and 66 ± 37 µg/L in the underlying B1 (SD, 4 and 8 samples, respectively). Mean organic carbon in solid soil was 2.8 ± 0.5% in the upper 3 cm of the furrow B1 and 1.5 ± 1.2% in the underlying B1 (SD, 3 and 8 samples, respectively).

## Scope And Provenance

In 1997, roughly three decades after tilt ploughing, Väänänen and colleagues sampled a Kuorevesi forest furrow. They separated the darker upper 3 cm of the B1 horizon immediately beneath the new organic layer from the B1 soil below it.

Selection: The native GOLD path identifies mineral B subsoil in a boreal forest. The Kuorevesi K2 site in central Finland was a Norway spruce planting on a Haplic Podzol developed in sandy-loam glacial till.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fd21f91e1f | data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml | generated | boreal forest soil B horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.fd21f91e1f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.fd21f91e1f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.fd21f91e1f | The native validation passed. |

## Scientific And Domain Assessments

### Soil water and solid soil from a Finnish forest B1 horizon

evidence: supported. Targets: habitatmech:GOLD.fd21f91e1f.

On four sampling occasions, cores from each landform position were combined by horizon. The paper reports 8–11 cores per position and different numbers of analyzable samples for each endpoint. Some dry samples yielded no soil water. These measurements describe two B1 strata at one previously ploughed site. The sampling design does not isolate a ploughing effect, a phosphorus flux or a sorption mechanism. Table 5 gives descriptive means and SD without a pairwise test of these strata.

## Findings

### F1: The existing graph covers reconstructed profiles and omits a directly sampled field profile

minor / open / confirmed; issue key: kuorevesi-boreal-b-horizon.

The existing Jädraås study measured plant-derived carbon in reconstructed profiles. Previous reviews settled five findings about source hierarchy, citations and the meaning of its endpoints. The Finnish field profile adds an independent study.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field comparison of total phosphorus in soil water and solid organic carbon between two B1 strata in the Kuorevesi furrow.

- Compare both endpoint columns, units, sample counts, SD and depth reference to Table 5 and Figure 1. Preserve the limits of a within-site profile comparison.
- Preserve the original Swedish graph, all history, GOLD rows and native identity. Verify one changed record among 3,218, exact canary bytes, strict validity and the full evidence scan.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml; Native GOLD source path, definition, soil horizon parent and reconstructed-profile graph | supports | The native GOLD path identifies mineral B subsoil in a boreal forest. The Kuorevesi K2 site in central Finland was a Norway spruce planting on a Haplic Podzol developed in sandy-loam glacial till. |
| E2 | reviews/structured/20261215T003933Z-seventeen-habitats-applied-followup/review.yaml; Applied review of the boreal B-horizon tracer graph | supports | The existing Jädraås study measured plant-derived carbon in reconstructed profiles. Previous reviews settled five findings about source hierarchy, citations and the meaning of its endpoints. The Finnish field profile adds an independent study. |
| E3 | https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf; Väänänen et al. 2008, site and analytical methods pp. 555–557, Figure 1 and Table 5, Furrow rows | supports | In 1997, roughly three decades after tilt ploughing, Väänänen and colleagues sampled a Kuorevesi forest furrow. They separated the darker upper 3 cm of the B1 horizon immediately beneath the new organic layer from the B1 soil below it. Mean total phosphorus in centrifuged soil water was 148 ± 41 µg/L in the upper 3 cm of the furrow B1 and 66 ± 37 µg/L in the underlying B1 (SD, 4 and 8 samples, respectively). Mean organic carbon in solid soil was 2.8 ± 0.5% in the upper 3 cm of the furrow B1 and 1.5 ± 1.2% in the underlying B1 (SD, 3 and 8 samples, respectively). |

## Limits And Additional Notes

- These measurements describe two B1 strata at one previously ploughed site. The sampling design does not isolate a ploughing effect, a phosphorus flux or a sorption mechanism. Table 5 gives descriptive means and SD without a pairwise test of these strata.
- The Methods give 31 years since ploughing and the Table 5 caption gives 32. The 3 cm interval begins at the mineral B1 boundary. The independent 2002 lysimeter series and sorption assays refer to other profiles.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T050536Z-kuorevesi-boreal-b-horizon
kind: record
repository: CultureBotAI/HabitatMech
title: Phosphorus in soil water and organic carbon in two B1 strata at Kuorevesi
started_at: '2026-12-16T05:02:33.233203Z'
finished_at: '2026-12-16T05:05:36.917338Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the primary publisher PDF and both analytical
    methods and columns. An independent reader verified the genetic boundary, sampling
    history, total phosphorus and organic carbon values, matrix-specific sample counts,
    and lack of a matched treatment control.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Mean total phosphorus in centrifuged soil water was 148 ± 41 µg/L in the
  upper 3 cm of the furrow B1 and 66 ± 37 µg/L in the underlying B1 (SD, 4 and 8 samples,
  respectively). Mean organic carbon in solid soil was 2.8 ± 0.5% in the upper 3 cm
  of the furrow B1 and 1.5 ± 1.2% in the underlying B1 (SD, 3 and 8 samples, respectively).
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
    sha256: 1beced3d490a680312782a50bc20fa0e5493d4d66dbad9983f8f613e0d7a38f6
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T124146Z-forest-subsoils-current-applied-followup/review.yaml
    sha256: 411e4bf96d4bd6b8255e5ec139be47cef8f45acd4272d184aac46e763a410368
    role: context
  - path: reviews/structured/20261215T003933Z-seventeen-habitats-applied-followup/review.yaml
    sha256: 0eac95050bded2913a21e6e83aed89e93f135685f81b179acac7c134c2647081
    role: context
targets:
- target_id: habitatmech:GOLD.fd21f91e1f
  label: boreal forest soil B horizon
  path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Authoritative study graph
scope:
  description: In 1997, roughly three decades after tilt ploughing, Väänänen and colleagues
    sampled a Kuorevesi forest furrow. They separated the darker upper 3 cm of the
    B1 horizon immediately beneath the new organic layer from the B1 soil below it.
  selection: The native GOLD path identifies mineral B subsoil in a boreal forest.
    The Kuorevesi K2 site in central Finland was a Norway spruce planting on a Haplic
    Podzol developed in sandy-loam glacial till.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fd21f91e1f
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
  locator: Native GOLD source path, definition, soil horizon parent and reconstructed-profile
    graph
  summary: The native GOLD path identifies mineral B subsoil in a boreal forest. The
    Kuorevesi K2 site in central Finland was a Norway spruce planting on a Haplic
    Podzol developed in sandy-loam glacial till.
  snapshot_sha256: 1beced3d490a680312782a50bc20fa0e5493d4d66dbad9983f8f613e0d7a38f6
  accessed_at: '2026-12-16T05:05:36.917338Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261215T003933Z-seventeen-habitats-applied-followup/review.yaml
  locator: Applied review of the boreal B-horizon tracer graph
  summary: The existing Jädraås study measured plant-derived carbon in reconstructed
    profiles. Previous reviews settled five findings about source hierarchy, citations
    and the meaning of its endpoints. The Finnish field profile adds an independent
    study.
  snapshot_sha256: 0eac95050bded2913a21e6e83aed89e93f135685f81b179acac7c134c2647081
  accessed_at: '2026-12-16T05:05:36.917338Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf
  locator: Väänänen et al. 2008, site and analytical methods pp. 555–557, Figure 1
    and Table 5, Furrow rows
  summary: In 1997, roughly three decades after tilt ploughing, Väänänen and colleagues
    sampled a Kuorevesi forest furrow. They separated the darker upper 3 cm of the
    B1 horizon immediately beneath the new organic layer from the B1 soil below it.
    Mean total phosphorus in centrifuged soil water was 148 ± 41 µg/L in the upper
    3 cm of the furrow B1 and 66 ± 37 µg/L in the underlying B1 (SD, 4 and 8 samples,
    respectively). Mean organic carbon in solid soil was 2.8 ± 0.5% in the upper 3
    cm of the furrow B1 and 1.5 ± 1.2% in the underlying B1 (SD, 3 and 8 samples,
    respectively).
  snapshot_sha256: 6207dfd6d9c09b5632926bd842ba361d1ef96e8336a51b7a89d91bca30b4f699
  accessed_at: '2026-12-16T05:05:36.917338Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kuorevesi-boreal-b-horizon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kuorevesi-boreal-b-horizon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kuorevesi-boreal-b-horizon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil water and solid soil from a Finnish forest B1 horizon
  outcome: supported
  summary: On four sampling occasions, cores from each landform position were combined
    by horizon. The paper reports 8–11 cores per position and different numbers of
    analyzable samples for each endpoint. Some dry samples yielded no soil water.
    These measurements describe two B1 strata at one previously ploughed site. The
    sampling design does not isolate a ploughing effect, a phosphorus flux or a sorption
    mechanism. Table 5 gives descriptive means and SD without a pairwise test of these
    strata.
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: kuorevesi-boreal-b-horizon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing graph covers reconstructed profiles and omits a directly sampled
    field profile
  description: The existing Jädraås study measured plant-derived carbon in reconstructed
    profiles. Previous reviews settled five findings about source hierarchy, citations
    and the meaning of its endpoints. The Finnish field profile adds an independent
    study.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field comparison of total phosphorus in soil water and solid
    organic carbon between two B1 strata in the Kuorevesi furrow.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare both endpoint columns, units, sample counts, SD and depth reference to
    Table 5 and Figure 1. Preserve the limits of a within-site profile comparison.
  - Preserve the original Swedish graph, all history, GOLD rows and native identity.
    Verify one changed record among 3,218, exact canary bytes, strict validity and
    the full evidence scan.
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Authoritative study graph
limitations:
- These measurements describe two B1 strata at one previously ploughed site. The sampling
  design does not isolate a ploughing effect, a phosphorus flux or a sorption mechanism.
  Table 5 gives descriptive means and SD without a pairwise test of these strata.
- The Methods give 31 years since ploughing and the Table 5 caption gives 32. The
  3 cm interval begins at the mineral B1 boundary. The independent 2002 lysimeter
  series and sorption assays refer to other profiles.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T003933Z-seventeen-habitats-applied-followup
  relationship: The existing Jädraås study measured plant-derived carbon in reconstructed
    profiles. Previous reviews settled five findings about source hierarchy, citations
    and the meaning of its endpoints. The Finnish field profile adds an independent
    study.
```
