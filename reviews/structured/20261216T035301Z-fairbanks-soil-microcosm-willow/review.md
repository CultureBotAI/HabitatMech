# PCB disappearance after willow or spruce root amendment in Fairbanks soil microcosms

- Review: 20261216T035301Z-fairbanks-soil-microcosm-willow
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T03:51:32.212752Z
- Finished UTC: 2026-12-16T03:53:01.243538Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 180 days, adding crushed feltleaf willow roots increased the disappearance of several PCB congeners relative to untreated live soil. The white spruce treatment showed no significant additional loss in this comparison.

## Scope And Provenance

Laboratory soil microcosms prepared from a Fairbanks peat–silt mixture. Fine-root additions simulated root turnover. Figure 1 compares six live microcosms per treatment at 180 days.

Selection: The native habitat describes a constructed soil experimental system. The published method identifies soil, the microbial community retained in live controls and the controlled root amendments.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.853ee40b1d | data/habitats/engineered/soil_microcosm.yaml | generated | soil microcosm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.853ee40b1d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.853ee40b1d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.853ee40b1d | The native validation passed. |

## Scientific And Domain Assessments

### Paired tree-root amendment comparisons in PCB-spiked soil microcosms

evidence: supported. Targets: habitatmech:GOLD.853ee40b1d.

The authors report separate willow and spruce comparisons with untreated live soil. They used this control because the autoclaved soil differed for several congeners. These chemical endpoints measure disappearance of extractable parent compounds.

## Findings

### F1: The Fairbanks microcosms provide direct evidence for a root-amendment effect on PCB disappearance

minor / open / confirmed; issue key: fairbanks-soil-microcosm-willow.

The authors report separate willow and spruce comparisons with untreated live soil. They used this control because the autoclaved soil differed for several congeners. These chemical endpoints measure disappearance of extractable parent compounds.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured root-treatment responses alongside the existing acetylene experiment.

- Preserve the authors’ live control, the six replicate microcosms per treatment and the 180-day endpoint.
- Describe PCB disappearance at the congener level and keep the distinction between the two root treatments.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/soil_microcosm.yaml; Native identity and source attestation | supports | The native habitat describes a constructed soil experimental system. The published method identifies soil, the microbial community retained in live controls and the controlled root amendments. |
| E2 | https://doi.org/10.1016/j.chemosphere.2011.04.058; Methods 2.1–2.4 and Results 3.1, Figures 1 and 2, 180-day soil endpoints. | supports | The investigators tested freshly PCB-spiked peat–silt soil in constructed microcosms. They compared willow and spruce fine-root amendments with untreated live soil and measured individual congeners in the soil. |

## Limits And Additional Notes

- The peat–silt mixture was spiked shortly before the experiment. The study did not measure recovery at an aged field site.
- The roots were crushed. The comparison does not establish the performance of living trees, the identity of an active root constituent, a particular microbial enzyme or complete PCB mineralization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T035301Z-fairbanks-soil-microcosm-willow
kind: record
repository: CultureBotAI/HabitatMech
title: PCB disappearance after willow or spruce root amendment in Fairbanks soil microcosms
started_at: '2026-12-16T03:51:32.212752Z'
finished_at: '2026-12-16T03:53:01.243538Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study results and checked their site, compartment
    and comparison against the generated record and prior review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 180 days, adding crushed feltleaf willow roots increased the disappearance
  of several PCB congeners relative to untreated live soil. The white spruce treatment
  showed no significant additional loss in this comparison.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/soil_microcosm.yaml
    sha256: 540b9a48538725f0465e08a16d7c3db11677b35cadee6f6a0e1a7349aea617dd
    role: target
  - path: reviews/structured/20261011T182926Z-soil_microcosm/review.yaml
    sha256: 15fe7f154b4ac1c875de7a7c3c3bd3a1a14ff891507185008f942fd065261e18
    role: context
targets:
- target_id: habitatmech:GOLD.853ee40b1d
  label: soil microcosm
  path: data/habitats/engineered/soil_microcosm.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative study graph
scope:
  description: Laboratory soil microcosms prepared from a Fairbanks peat–silt mixture.
    Fine-root additions simulated root turnover. Figure 1 compares six live microcosms
    per treatment at 180 days.
  selection: The native habitat describes a constructed soil experimental system.
    The published method identifies soil, the microbial community retained in live
    controls and the controlled root amendments.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.853ee40b1d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/soil_microcosm.yaml
  locator: Native identity and source attestation
  summary: The native habitat describes a constructed soil experimental system. The
    published method identifies soil, the microbial community retained in live controls
    and the controlled root amendments.
  snapshot_sha256: 540b9a48538725f0465e08a16d7c3db11677b35cadee6f6a0e1a7349aea617dd
  accessed_at: '2026-12-16T03:53:01.243538Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.chemosphere.2011.04.058
  locator: Methods 2.1–2.4 and Results 3.1, Figures 1 and 2, 180-day soil endpoints.
  summary: The investigators tested freshly PCB-spiked peat–silt soil in constructed
    microcosms. They compared willow and spruce fine-root amendments with untreated
    live soil and measured individual congeners in the soil.
  snapshot_sha256: 86f97b9872b02f90f5d26dae615a833bab8e7b259b30b0a933106791f76f311b
  accessed_at: '2026-12-16T03:53:01.243538Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil_microcosm.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/fairbanks-soil-microcosm-willow/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/fairbanks-soil-microcosm-willow/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/fairbanks-soil-microcosm-willow/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Paired tree-root amendment comparisons in PCB-spiked soil microcosms
  outcome: supported
  summary: The authors report separate willow and spruce comparisons with untreated
    live soil. They used this control because the autoclaved soil differed for several
    congeners. These chemical endpoints measure disappearance of extractable parent
    compounds.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: fairbanks-soil-microcosm-willow
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Fairbanks microcosms provide direct evidence for a root-amendment effect
    on PCB disappearance
  description: The authors report separate willow and spruce comparisons with untreated
    live soil. They used this control because the autoclaved soil differed for several
    congeners. These chemical endpoints measure disappearance of extractable parent
    compounds.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured root-treatment responses alongside the existing acetylene
    experiment.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the authors’ live control, the six replicate microcosms per treatment
    and the 180-day endpoint.
  - Describe PCB disappearance at the congener level and keep the distinction between
    the two root treatments.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative study graph
limitations:
- The peat–silt mixture was spiked shortly before the experiment. The study did not
  measure recovery at an aged field site.
- The roots were crushed. The comparison does not establish the performance of living
  trees, the identity of an active root constituent, a particular microbial enzyme
  or complete PCB mineralization.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T182926Z-soil_microcosm
  relationship: The prior review documents the source identity and its existing qualifications.
```
