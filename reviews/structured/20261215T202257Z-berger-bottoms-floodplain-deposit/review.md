# Flood-deposited sediment at Berger Bottoms, Missouri

- Review: 20261215T202257Z-berger-bottoms-floodplain-deposit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T20:19:59.109462Z
- Finished UTC: 2026-12-15T20:22:57.307893Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The maximum measured deposit thickness was 7.7 ft. Median particle diameter among 28 samples ranged from 0.011 to 0.593 mm. The survey integrated the main 1993 flood and later events.

## Scope And Provenance

Sediment deposited on the Missouri River floodplain at the site 1 levee breach.

Selection: The native GOLD qualifier corresponds to the sampled floodplain sediment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.85affaecba | data/habitats/aquatic/sediment__4dfcbb19.yaml | generated | Sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline closed schema | passed | True | habitatmech:GOLD.85affaecba | The original record passed. |
| Strict baseline | passed | True | habitatmech:GOLD.85affaecba | The original record passed strict validation. |
| Proposed graph | passed | True | habitatmech:GOLD.85affaecba | The native overlay passed. |
| Projected record | passed | True | habitatmech:GOLD.85affaecba | The one changed owner passed strict validation. |

## Scientific And Domain Assessments

### Flood-deposited material

identity: supported. Targets: habitatmech:GOLD.85affaecba.

The paper examines material deposited on a freshwater floodplain. Mapping and geographic parent findings remain separate.

### Thickness of the post-flood deposit

graph: supported. Targets: habitatmech:GOLD.85affaecba.

The field survey records the maximum measured thickness of the cumulative flood deposit at one location.

### Site-specific grain-size distribution

evidence: supported. Targets: habitatmech:GOLD.85affaecba.

The near-scour and downvalley values compare sample medians. They describe spatial variation across the deposit.

## Findings

### F1: Post-flood surveys characterize the deposit at Berger Bottoms

minor / open / confirmed; issue key: berger-bottoms-floodplain-deposit-physical-evidence.

The graphless freshwater floodplain sediment owner can represent the measured maximum thickness and the range of sample median grain sizes at the site.

## Recommended Actions And Acceptance Checks

### A1

Add the thickness and direct grain-size evidence for the flood sediment at Berger Bottoms, preserving the cumulative survey interval.

- Read the original Site 1 Methods, Table 4 and Figure 5 and match the units and reported extremes.
- Validate the graph and forced canary and preserve the two October findings.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/sediment__4dfcbb19.yaml; Full source-qualified aquatic record and mapped parent paths | supports | The GOLD path identifies freshwater floodplain sediment, without counted source units. |
| E2 | https://doi.org/10.3133/wri974110; Methods, pp. 6–7; Site 1, pp. 9–11 | supports | Stratigraphic observations distinguished flood deposits from pre-flood soil. Site 1 was surveyed after the major July 1993 event and subsequent floods. |
| E3 | https://doi.org/10.3133/wri974110; Site 1 p. 11, Table 4 p. 12 and Figure 5 p. 13 | supports | The deposit reached 7.7 feet at the thickest measured point. Among 28 sampled medians, size ranged from 0.593 mm near the scour to 0.011 mm at the farthest downvalley sample. |
| E4 | reviews/structured/20261012T125032Z-sediment__4dfcbb19/review.yaml; October F1 and F2 | supports | The previous review treats the comparison endpoint and geographic parent as separate questions. Both findings remain open. |

## Limits And Additional Notes

- The site 1 survey followed both the July 8, 1993 breach and smaller floods in September 1993 and April 1994. The authors concluded that July likely produced most of the sedimentation. The measured deposit integrates the events.
- Twenty-eight samples describe spatial variation within one floodplain deposit. The two extreme median diameters are point measurements and neither quantifies a transport rate nor establishes a monotonic distance relationship.
- Deposit thickness was measured directly at field points. Mapped amounts, volume estimates, and sediment mass calculated with assumed densities are separate products.
- The record captures a GOLD floodplain-sediment source path with no counted organism, study, or biosample assertion. This Missouri site is an independently documented example.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T202257Z-berger-bottoms-floodplain-deposit
kind: record
repository: CultureBotAI/HabitatMech
title: Flood-deposited sediment at Berger Bottoms, Missouri
started_at: '2026-12-15T20:19:59.109462Z'
finished_at: '2026-12-15T20:22:57.307893Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator examined the primary report, Table 4 and site map.
    Another reader independently checked the site and direct measurement values.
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
  - path: data/habitats/aquatic/floodplain__7ad4b08f.yaml
    sha256: cdfb653f7e0ac6ed5d14b6d322877c573fd5226eb430161a05487eb144618f76
    role: context
  - path: data/habitats/aquatic/sediment__4dfcbb19.yaml
    sha256: d3f8d15e80537f666de89527453086b7e04c0a3f6d499faf298f334831b26f0e
    role: target
  - path: data/habitats/terrestrial/flood_plain.yaml
    sha256: d72a5286d6033f54bf3901e46fc572e44f799d05efe9d50150c15eefff98f48e
    role: context
  - path: data/habitats/terrestrial/sediment.yaml
    sha256: e241f7e4ccd54662559df33e5234a2f05c6a7b02fa44e9721772dc5d7917b8a5
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261012T125032Z-sediment__4dfcbb19/review.yaml
    sha256: 922fe28fb449a027f2c0ad982e0403220f13e2fdd16437cd3c955eab21fd9bea
    role: context
targets:
- target_id: habitatmech:GOLD.85affaecba
  path: data/habitats/aquatic/sediment__4dfcbb19.yaml
  kind: generated
  label: Sediment
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__4dfcbb19.yaml
    role: Authoritative floodplain sediment graph
scope:
  description: Sediment deposited on the Missouri River floodplain at the site 1 levee
    breach.
  selection: The native GOLD qualifier corresponds to the sampled floodplain sediment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.85affaecba
summary: The maximum measured deposit thickness was 7.7 ft. Median particle diameter
  among 28 samples ranged from 0.011 to 0.593 mm. The survey integrated the main 1993
  flood and later events.
checks:
- check_id: C1
  name: Baseline closed schema
  command: just validate data/habitats/aquatic/sediment__4dfcbb19.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.85affaecba
  summary: The original record passed.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/aquatic/sediment__4dfcbb19.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.85affaecba
  summary: The original record passed strict validation.
- check_id: C3
  name: Proposed graph
  command: just validate-causal .temp/missouri-floodplain/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.85affaecba
  summary: The native overlay passed.
- check_id: C4
  name: Projected record
  command: just validate-strict .temp/missouri-floodplain/sediment__4dfcbb19.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.85affaecba
  summary: The one changed owner passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/sediment__4dfcbb19.yaml
  locator: Full source-qualified aquatic record and mapped parent paths
  summary: The GOLD path identifies freshwater floodplain sediment, without counted
    source units.
  support: supports
  accessed_at: '2026-12-15T20:22:57.234709Z'
  snapshot_sha256: d3f8d15e80537f666de89527453086b7e04c0a3f6d499faf298f334831b26f0e
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3133/wri974110
  locator: Methods, pp. 6–7; Site 1, pp. 9–11
  summary: Stratigraphic observations distinguished flood deposits from pre-flood
    soil. Site 1 was surveyed after the major July 1993 event and subsequent floods.
  support: supports
  accessed_at: '2026-12-15T20:22:57.234709Z'
  snapshot_sha256: 05f3c3612be97622bef1410ad864be321842bb48473c374ccf7dbf323eb8b154
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3133/wri974110
  locator: Site 1 p. 11, Table 4 p. 12 and Figure 5 p. 13
  summary: The deposit reached 7.7 feet at the thickest measured point. Among 28 sampled
    medians, size ranged from 0.593 mm near the scour to 0.011 mm at the farthest
    downvalley sample.
  support: supports
  accessed_at: '2026-12-15T20:22:57.234709Z'
  snapshot_sha256: 05f3c3612be97622bef1410ad864be321842bb48473c374ccf7dbf323eb8b154
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261012T125032Z-sediment__4dfcbb19/review.yaml
  locator: October F1 and F2
  summary: The previous review treats the comparison endpoint and geographic parent
    as separate questions. Both findings remain open.
  support: supports
  accessed_at: '2026-12-15T20:22:57.234709Z'
  snapshot_sha256: 922fe28fb449a027f2c0ad982e0403220f13e2fdd16437cd3c955eab21fd9bea
assessments:
- assessment_id: A1
  area: identity
  topic: Flood-deposited material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.85affaecba
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The paper examines material deposited on a freshwater floodplain. Mapping
    and geographic parent findings remain separate.
- assessment_id: A2
  area: graph
  topic: Thickness of the post-flood deposit
  outcome: supported
  target_ids:
  - habitatmech:GOLD.85affaecba
  evidence_ids:
  - E2
  - E3
  summary: The field survey records the maximum measured thickness of the cumulative
    flood deposit at one location.
- assessment_id: A3
  area: evidence
  topic: Site-specific grain-size distribution
  outcome: supported
  target_ids:
  - habitatmech:GOLD.85affaecba
  evidence_ids:
  - E2
  - E3
  summary: The near-scour and downvalley values compare sample medians. They describe
    spatial variation across the deposit.
findings:
- finding_id: F1
  issue_key: berger-bottoms-floodplain-deposit-physical-evidence
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Post-flood surveys characterize the deposit at Berger Bottoms
  description: The graphless freshwater floodplain sediment owner can represent the
    measured maximum thickness and the range of sample median grain sizes at the site.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.85affaecba
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__4dfcbb19.yaml
    role: Authoritative floodplain sediment graph
actions:
- action_id: A1
  description: Add the thickness and direct grain-size evidence for the flood sediment
    at Berger Bottoms, preserving the cumulative survey interval.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.85affaecba
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__4dfcbb19.yaml
    role: Authoritative floodplain sediment graph
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Read the original Site 1 Methods, Table 4 and Figure 5 and match the units and
    reported extremes.
  - Validate the graph and forced canary and preserve the two October findings.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T125032Z-sediment__4dfcbb19
  relationship: Preserves both prior mapping and hierarchy findings.
limitations:
- The site 1 survey followed both the July 8, 1993 breach and smaller floods in September
  1993 and April 1994. The authors concluded that July likely produced most of the
  sedimentation. The measured deposit integrates the events.
- Twenty-eight samples describe spatial variation within one floodplain deposit. The
  two extreme median diameters are point measurements and neither quantifies a transport
  rate nor establishes a monotonic distance relationship.
- Deposit thickness was measured directly at field points. Mapped amounts, volume
  estimates, and sediment mass calculated with assumed densities are separate products.
- The record captures a GOLD floodplain-sediment source path with no counted organism,
  study, or biosample assertion. This Missouri site is an independently documented
  example.
```
