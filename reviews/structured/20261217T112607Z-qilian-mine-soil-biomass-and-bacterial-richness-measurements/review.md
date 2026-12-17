# Microbial carbon and bacterial richness measurements in Datan mine soil

- Review: 20261217T112607Z-qilian-mine-soil-biomass-and-bacterial-richness-measurements
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:23:38.158359Z
- Finished UTC: 2026-12-17T11:26:07.223146Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Kong and colleagues reported a fumigation–extraction estimate of the microbial carbon pool and a Chao1 estimate of richness in the bacterial assemblage. The first is a soil property and the latter is a statistic describing the sampled community. The biochar-only and unamended soils had endpoint Chao1 means of 877.43 and 624.22, respectively.

## Scope And Provenance

Biochar-only and unamended beakers containing one composite surface-mine soil.

Selection: The native record is a surface-mine soil. The original study incubated soil from an opencast coal-mine tailing slope near Datan in the Qilian Mountains.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base eba7ff8347d1e03d09adf48ba98d066095360b0b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6dcf5c1705 | data/habitats/terrestrial/surface_mine.yaml | generated | surface mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |

## Scientific And Domain Assessments

### Soil carbon pool and richness of the assayed bacterial community

evidence: supported. Targets: habitatmech:GOLD.6dcf5c1705.

Kong and colleagues reported a fumigation–extraction estimate of the microbial carbon pool and a Chao1 estimate of richness in the bacterial assemblage. The first is a soil property and the latter is a statistic describing the sampled community. The biochar-only and unamended soils had endpoint Chao1 means of 877.43 and 624.22, respectively.

## Findings

### F1: Soil carbon and bacterial richness measurements require distinct native node types

minor / open / confirmed; issue key: qilian-mine-soil-biomass-and-bacterial-richness-measurements.

Kong and colleagues reported a fumigation–extraction estimate of the microbial carbon pool and a Chao1 estimate of richness in the bacterial assemblage. The first is a soil property and the latter is a statistic describing the sampled community. The biochar-only and unamended soils had endpoint Chao1 means of 877.43 and 624.22, respectively.

## Recommended Actions And Acceptance Checks

### ACT1

Represent the microbial biomass carbon measurement as a soil parameter and specify estimated richness as the response of the sampled bacterial community.

- Compare the source Table 4 control and biochar-only bacterial Chao1 values.
- Preserve every numerical observation and source reference, both later field studies and all previous events.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/surface_mine.yaml; First graph, microbial carbon and Chao1 nodes | supports | Kong and colleagues reported a fumigation–extraction estimate of the microbial carbon pool and a Chao1 estimate of richness in the bacterial assemblage. The first is a soil property and the latter is a statistic describing the sampled community. The biochar-only and unamended soils had endpoint Chao1 means of 877.43 and 624.22, respectively. |
| E2 | https://doi.org/10.1002/ece3.7715; Kong et al., original Results §3.2–3.3 and Tables 2 and 4, verified PMC extraction | supports | Kong and colleagues reported a fumigation–extraction estimate of the microbial carbon pool and a Chao1 estimate of richness in the bacterial assemblage. The first is a soil property and the latter is a statistic describing the sampled community. The biochar-only and unamended soils had endpoint Chao1 means of 877.43 and 624.22, respectively. |

## Limits And Additional Notes

- One homogenized soil was divided among laboratory beakers. The treatment comparison applies to the incubation.
- Chao1 estimates the richness of amplicon clusters. The assay does not measure the absolute abundance of soil bacteria.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T112607Z-qilian-mine-soil-biomass-and-bacterial-richness-measurements
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial carbon and bacterial richness measurements in Datan mine soil
started_at: '2026-12-17T11:23:38.158359Z'
finished_at: '2026-12-17T11:26:07.223146Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Rechecked the original PMC text and Table 4 against the prior
    review, the native graph and the definition of the node types.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Kong and colleagues reported a fumigation–extraction estimate of the microbial
  carbon pool and a Chao1 estimate of richness in the bacterial assemblage. The first
  is a soil property and the latter is a statistic describing the sampled community.
  The biochar-only and unamended soils had endpoint Chao1 means of 877.43 and 624.22,
  respectively.
source:
  git_revision: eba7ff8347d1e03d09adf48ba98d066095360b0b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/surface_mine.yaml
    sha256: dbeb81299183e61c265a10aa15d7a03905ac400d34be054805431cb5ed212f96
    role: target
  - path: reviews/structured/20261211T001339Z-surface-mine-soil-applied-biochar/review.yaml
    sha256: 17332ad3e113dd1193e80ada26ef11dc76a9a5e9ee1fbeddf26e789a45c6830e
    role: context
  - path: reviews/structured/20261217T054052Z-bent-mountain-mine-soil-spoil/review.yaml
    sha256: 3f63584e76c7c35b083670db69db9891b9f9bfc4d0672c7d1b6e356b0cb2dba6
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.6dcf5c1705
  label: surface mine soil
  path: data/habitats/terrestrial/surface_mine.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
scope:
  description: Biochar-only and unamended beakers containing one composite surface-mine
    soil.
  selection: The native record is a surface-mine soil. The original study incubated
    soil from an opencast coal-mine tailing slope near Datan in the Qilian Mountains.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6dcf5c1705
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/surface_mine.yaml
  locator: First graph, microbial carbon and Chao1 nodes
  summary: Kong and colleagues reported a fumigation–extraction estimate of the microbial
    carbon pool and a Chao1 estimate of richness in the bacterial assemblage. The
    first is a soil property and the latter is a statistic describing the sampled
    community. The biochar-only and unamended soils had endpoint Chao1 means of 877.43
    and 624.22, respectively.
  snapshot_sha256: dbeb81299183e61c265a10aa15d7a03905ac400d34be054805431cb5ed212f96
  accessed_at: '2026-12-17T11:26:07.223146Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/ece3.7715
  locator: Kong et al., original Results §3.2–3.3 and Tables 2 and 4, verified PMC
    extraction
  summary: Kong and colleagues reported a fumigation–extraction estimate of the microbial
    carbon pool and a Chao1 estimate of richness in the bacterial assemblage. The
    first is a soil property and the latter is a statistic describing the sampled
    community. The biochar-only and unamended soils had endpoint Chao1 means of 877.43
    and 624.22, respectively.
  snapshot_sha256: 40b1f2237f683385184f4467df9a14e9e3922bdc00d6a8cd3c55439db2c4e894
  accessed_at: '2026-12-17T11:26:07.223146Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/surface_mine.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/qilian-mine-soil-biomass-and-bacterial-richness-measurements/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/qilian-mine-soil-biomass-and-bacterial-richness-measurements/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/qilian-mine-soil-biomass-and-bacterial-richness-measurements/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil carbon pool and richness of the assayed bacterial community
  outcome: supported
  summary: Kong and colleagues reported a fumigation–extraction estimate of the microbial
    carbon pool and a Chao1 estimate of richness in the bacterial assemblage. The
    first is a soil property and the latter is a statistic describing the sampled
    community. The biochar-only and unamended soils had endpoint Chao1 means of 877.43
    and 624.22, respectively.
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: qilian-mine-soil-biomass-and-bacterial-richness-measurements
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Soil carbon and bacterial richness measurements require distinct native node
    types
  description: Kong and colleagues reported a fumigation–extraction estimate of the
    microbial carbon pool and a Chao1 estimate of richness in the bacterial assemblage.
    The first is a soil property and the latter is a statistic describing the sampled
    community. The biochar-only and unamended soils had endpoint Chao1 means of 877.43
    and 624.22, respectively.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent the microbial biomass carbon measurement as a soil parameter
    and specify estimated richness as the response of the sampled bacterial community.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare the source Table 4 control and biochar-only bacterial Chao1 values.
  - Preserve every numerical observation and source reference, both later field studies
    and all previous events.
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
limitations:
- One homogenized soil was divided among laboratory beakers. The treatment comparison
  applies to the incubation.
- Chao1 estimates the richness of amplicon clusters. The assay does not measure the
  absolute abundance of soil bacteria.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T001339Z-surface-mine-soil-applied-biochar
  relationship: follows_up
```
