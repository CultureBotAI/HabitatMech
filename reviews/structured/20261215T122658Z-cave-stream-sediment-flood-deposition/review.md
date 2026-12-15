# Flood deposition of cave-stream sand at Cueva Fría

- Review: 20261215T122658Z-cave-stream-sediment-flood-deposition
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T12:22:55.543253Z
- Finished UTC: 2026-12-15T12:26:58.544408Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One documented cave-stream flood provides a measured material outcome for this graphless sediment class. The example is localized to the sand that accumulated in a pool area at Cueva Fría, Asturias.

## Scope And Provenance

One field example of fluvial sediment deposition in a cave.

Selection: Selected after checking the frozen GOLD cave-stream sediment leaf, its October hierarchy correction, and the primary record of sand accumulation during one flood.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5c3db359b7 | data/habitats/aquatic/cave_stream_sediment.yaml | generated | Cave stream sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.5c3db359b7 | The existing record passed strict validation. |
| candidate-schema | passed | True | habitatmech:GOLD.5c3db359b7 | The prospective localized depositional graph passed native overlay validation. |
| projected-strict | passed | True | habitatmech:GOLD.5c3db359b7 | The prospective record passed strict validation and all locked paths matched in the complete native seed comparison. Only the selected owner changed. |

## Scientific And Domain Assessments

### Cave stream as setting and sediment as record material

identity: supported. Targets: habitatmech:GOLD.5c3db359b7.

The source and earlier hierarchy review support the sediment identity. The Spanish field observation applies as a literature example of material transported by a cave stream.

### Measured field endpoint and direction

evidence: supported. Targets: habitatmech:GOLD.5c3db359b7.

The documented overflow deposited a localized sand fill with an approximate maximum of one metre. The paper and earlier presentation describe a single natural event.

## Findings

### F1: The cave-stream sediment record omits a documented flood deposition event

minor / open / confirmed; issue key: cave-stream-sediment-cueva-fria-flood-deposition.

Repeated field observations document sand accumulation in a pool area during a cave-stream overflow at Cueva Fría. No mechanism graph records this scoped physical response.

## Recommended Actions And Acceptance Checks

### A1

Add the local cave-stream overflow and its observed sand deposit as a field-study graph.

- Inspect the forced canary against the entire prospective record plus the actual new event.
- Preserve the existing source identity, lifecycle and guarded groundwater parent exclusion. Keep the deposit depth local to the measured field setting.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/cave_stream_sediment.yaml; Complete generated sediment record | supports | The GOLD leaf denotes cave-stream sediment. The record has one GOLD path, an explicit guarded exclusion of the groundwater context parent, and no causal graph. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Environmental &gt; Aquatic &gt; Deep subsurface &gt; Groundwater &gt; Cave stream sediment; gold.ecosystem:7786 | supports | The frozen leaf supplies the class label. Its row cannot link Cueva Fría to an original GOLD specimen. |
| E3 | https://doi.org/10.1016/j.geomorph.2014.08.029; González-Lemos, Jiménez-Sánchez and Stoll, Geomorphology 228 (2015), pp. 87–100, publisher abstract and introduction | supports | The authors mapped fluvial deposits and compared photographs before and after the 2010 overflow. They report that nearly a metre of stream-transported sand accumulated in sectors near the Cueva Fría stream. This is a local depositional thickness. |
| E4 | https://www.egu.eu/media/awards/union-osp-award/2014/saul_gonzalez_lemos.pdf; González-Lemos and Stoll, EGU General Assembly 2014, flooding-evidence panel, photo set 1 and its caption; Cueva Fría field map | supports | In the same study, photos from March 2009, March 2011 and June 2011 document a pool area near the stream. The authors report it filled with up to one metre of sand during the June 2010 flood. Their second photo set shows a separate location. |
| E5 | reviews/structured/20261011T233205Z-cave_stream_sediment-followup/review.yaml; 20261011T233205Z-cave_stream_sediment-followup F1 and its preceding owner review | context_only | The previous review retained the local sediment identity and resolved the false strict groundwater parent. The published Spanish example does not identify the later Frasassi material in that review. |

## Limits And Additional Notes

- One observed natural flood supplies the comparison. The field evidence leaves sediment flux, exact timing within the flood, cave-wide deposit thickness, recurrence and microbial response unmeasured by the selected observations.
- The publisher provided the journal abstract and introductory methods summary. The full original conference poster was accessible. The publisher API returned bibliographic metadata, and the complete journal article was unavailable through the checked routes. The authors’ poster from the same investigation directly states the localized magnitude.
- The original GOLD material cannot be linked to the Cueva Fría event. Existing issues about shared mapping endpoints and typed synonyms lie outside this scientific example.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T122658Z-cave-stream-sediment-flood-deposition
kind: record
repository: CultureBotAI/HabitatMech
title: Flood deposition of cave-stream sand at Cueva Fría
started_at: '2026-12-15T12:22:55.543253Z'
finished_at: '2026-12-15T12:26:58.544408Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the existing source record, both native
    hierarchy reviews, publisher-reported primary observations and the authors’ original
    photographs and caption.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/cave_stream_sediment.yaml
    sha256: c0ce53d98fbdffae6b181b8f63cc25f973a807a5b5d42d862a46c31cb398a159
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261011T225719Z-cave_stream_sediment/review.yaml
    sha256: 4002c4224a502eae664d060aca05684aba2692b2b6a2bc6175e875a30c5acb53
    role: context
  - path: reviews/structured/20261011T233205Z-cave_stream_sediment-followup/review.yaml
    sha256: d3906a37667a457fc3a110584a9d048b670f5e0602a09d7b8b70093d3ee0eeca
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.5c3db359b7
  path: data/habitats/aquatic/cave_stream_sediment.yaml
  label: Cave stream sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cave_stream_sediment.yaml
    role: Authoritative mechanism graph for cave-stream sediment
summary: One documented cave-stream flood provides a measured material outcome for
  this graphless sediment class. The example is localized to the sand that accumulated
  in a pool area at Cueva Fría, Asturias.
scope:
  description: One field example of fluvial sediment deposition in a cave.
  selection: Selected after checking the frozen GOLD cave-stream sediment leaf, its
    October hierarchy correction, and the primary record of sand accumulation during
    one flood.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5c3db359b7
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/aquatic/cave_stream_sediment.yaml
  status: passed
  required: true
  target_ids:
  - habitatmech:GOLD.5c3db359b7
  exit_code: 0
  summary: The existing record passed strict validation.
- check_id: C2
  name: candidate-schema
  command: just validate-causal .temp/cave-stream/candidate.yaml
  status: passed
  required: true
  target_ids:
  - habitatmech:GOLD.5c3db359b7
  exit_code: 0
  summary: The prospective localized depositional graph passed native overlay validation.
- check_id: C3
  name: projected-strict
  command: just validate-strict .temp/cave-stream/candidate-record.yaml
  status: passed
  required: true
  target_ids:
  - habitatmech:GOLD.5c3db359b7
  exit_code: 0
  summary: The prospective record passed strict validation and all locked paths matched
    in the complete native seed comparison. Only the selected owner changed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/cave_stream_sediment.yaml
  locator: Complete generated sediment record
  summary: The GOLD leaf denotes cave-stream sediment. The record has one GOLD path,
    an explicit guarded exclusion of the groundwater context parent, and no causal
    graph.
  support: supports
  accessed_at: '2026-12-15T12:26:58.539806Z'
  snapshot_sha256: c0ce53d98fbdffae6b181b8f63cc25f973a807a5b5d42d862a46c31cb398a159
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Environmental > Aquatic > Deep subsurface > Groundwater > Cave stream sediment;
    gold.ecosystem:7786
  summary: The frozen leaf supplies the class label. Its row cannot link Cueva Fría
    to an original GOLD specimen.
  support: supports
  accessed_at: '2026-12-15T12:26:58.542347Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.geomorph.2014.08.029
  locator: González-Lemos, Jiménez-Sánchez and Stoll, Geomorphology 228 (2015), pp.
    87–100, publisher abstract and introduction
  summary: The authors mapped fluvial deposits and compared photographs before and
    after the 2010 overflow. They report that nearly a metre of stream-transported
    sand accumulated in sectors near the Cueva Fría stream. This is a local depositional
    thickness.
  support: supports
  accessed_at: '2026-12-15T12:26:58.542374Z'
- evidence_id: E4
  kind: primary_source
  reference: https://www.egu.eu/media/awards/union-osp-award/2014/saul_gonzalez_lemos.pdf
  locator: González-Lemos and Stoll, EGU General Assembly 2014, flooding-evidence
    panel, photo set 1 and its caption; Cueva Fría field map
  summary: In the same study, photos from March 2009, March 2011 and June 2011 document
    a pool area near the stream. The authors report it filled with up to one metre
    of sand during the June 2010 flood. Their second photo set shows a separate location.
  support: supports
  accessed_at: '2026-12-15T12:26:58.542395Z'
  snapshot_sha256: 86ec5c9e11a1832f122aa325a08b85adf5dd33657860727c2082d2acec55e406
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261011T233205Z-cave_stream_sediment-followup/review.yaml
  locator: 20261011T233205Z-cave_stream_sediment-followup F1 and its preceding owner
    review
  summary: The previous review retained the local sediment identity and resolved the
    false strict groundwater parent. The published Spanish example does not identify
    the later Frasassi material in that review.
  support: context_only
  accessed_at: '2026-12-15T12:26:58.542737Z'
  snapshot_sha256: d3906a37667a457fc3a110584a9d048b670f5e0602a09d7b8b70093d3ee0eeca
assessments:
- assessment_id: A1
  area: identity
  topic: Cave stream as setting and sediment as record material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5c3db359b7
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The source and earlier hierarchy review support the sediment identity.
    The Spanish field observation applies as a literature example of material transported
    by a cave stream.
- assessment_id: A2
  area: evidence
  topic: Measured field endpoint and direction
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5c3db359b7
  evidence_ids:
  - E3
  - E4
  summary: The documented overflow deposited a localized sand fill with an approximate
    maximum of one metre. The paper and earlier presentation describe a single natural
    event.
findings:
- finding_id: F1
  issue_key: cave-stream-sediment-cueva-fria-flood-deposition
  category: graph
  severity: minor
  certainty: confirmed
  status: open
  title: The cave-stream sediment record omits a documented flood deposition event
  description: Repeated field observations document sand accumulation in a pool area
    during a cave-stream overflow at Cueva Fría. No mechanism graph records this scoped
    physical response.
  target_ids:
  - habitatmech:GOLD.5c3db359b7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cave_stream_sediment.yaml
    role: Authoritative mechanism graph for cave-stream sediment
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: A1
  description: Add the local cave-stream overflow and its observed sand deposit as
    a field-study graph.
  target_ids:
  - habitatmech:GOLD.5c3db359b7
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cave_stream_sediment.yaml
    role: Authoritative mechanism graph for cave-stream sediment
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Inspect the forced canary against the entire prospective record plus the actual
    new event.
  - Preserve the existing source identity, lifecycle and guarded groundwater parent
    exclusion. Keep the deposit depth local to the measured field setting.
limitations:
- One observed natural flood supplies the comparison. The field evidence leaves sediment
  flux, exact timing within the flood, cave-wide deposit thickness, recurrence and
  microbial response unmeasured by the selected observations.
- The publisher provided the journal abstract and introductory methods summary. The
  full original conference poster was accessible. The publisher API returned bibliographic
  metadata, and the complete journal article was unavailable through the checked routes.
  The authors’ poster from the same investigation directly states the localized magnitude.
- The original GOLD material cannot be linked to the Cueva Fría event. Existing issues
  about shared mapping endpoints and typed synonyms lie outside this scientific example.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T225719Z-cave_stream_sediment
  relationship: Earlier review establishing sediment versus groundwater context.
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T233205Z-cave_stream_sediment-followup
  relationship: Resolved hierarchy finding on the same material.
```
