# Water content near white lupin roots during drying and rewetting

- Review: 20261216T152756Z-lupin-rhizosphere-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:25:58.454199Z
- Finished UTC: 2026-12-16T15:27:56.433588Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In containers planted with white lupin, the soil next to roots was wetter than the bulk soil during drying. The ordering reversed just after watering. By 60 hours the soil next to roots was wetter again.

## Scope And Provenance

Rhizosphere and bulk-soil water contents during one laboratory drying and rewetting sequence.

Selection: The investigators imaged water in soil immediately surrounding white lupin roots and used bulk soil in the same containers as a comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005801 | data/habitats/host_associated/rhizosphere.yaml | generated | rhizosphere |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005801 | The native validation passed. |
| overlay | passed | True | ENVO:00005801 | The native validation passed. |
| strict | passed | True | ENVO:00005801 | The native validation passed. |

## Scientific And Domain Assessments

### Water content of soil immediately surrounding white lupin roots

evidence: supported. Targets: ENVO:00005801.

The authors used neutron radiography to follow the moisture distribution around white lupin roots in planted containers through drying and rewetting. During drying, volumetric water content in root-adjacent soil exceeded bulk-soil water content by about 0.05. Watering initially left the soil next to roots drier than the rewetted bulk soil. Water content around roots rose over the following days and exceeded the bulk-soil value at 60 hours.

## Findings

### F1: Rewetting reversed the water-content contrast between the lupin rhizosphere and bulk soil

minor / open / confirmed; issue key: lupin-rhizosphere-water.

The authors used neutron radiography to follow the moisture distribution around white lupin roots in planted containers through drying and rewetting. During drying, volumetric water content in root-adjacent soil exceeded bulk-soil water content by about 0.05. Watering initially left the soil next to roots drier than the rewetted bulk soil. Water content around roots rose over the following days and exceeded the bulk-soil value at 60 hours.

## Recommended Actions And Acceptance Checks

### ACT1

Append the measured water-content response to the rhizosphere record.

- Retain the direction of the water-content contrast at each stage.
- Keep the time since rewetting attached to the late observation.
- Identify the host and study design.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/rhizosphere.yaml; Native identity and source attestation | supports | The investigators imaged water in soil immediately surrounding white lupin roots and used bulk soil in the same containers as a comparison. |
| E2 | https://doi.org/10.1007/s11104-010-0283-8; Author-institution publication record and original abstract. | supports | In containers planted with white lupin, the soil next to roots was wetter than the bulk soil during drying. The ordering reversed just after watering. By 60 hours the soil next to roots was wetter again. |
| E3 | https://doi.org/10.1007/s11104-010-0283-8; Materials and methods, plant growth and neutron imaging. | supports | The authors used neutron radiography to follow the moisture distribution around white lupin roots in planted containers through drying and rewetting. |
| E4 | https://doi.org/10.1007/s11104-010-0283-8; Abstract and Results, comparison during soil drying. | supports | During drying, volumetric water content in root-adjacent soil exceeded bulk-soil water content by about 0.05. |
| E5 | https://doi.org/10.1007/s11104-010-0283-8; Abstract and Results, first observations after rewetting. | supports | Watering initially left the soil next to roots drier than the rewetted bulk soil. |
| E6 | https://doi.org/10.1007/s11104-010-0283-8; Abstract and Results, time course after rewetting. | supports | Water content around roots rose over the following days and exceeded the bulk-soil value at 60 hours. |

## Limits And Additional Notes

- The observations apply to the lupins and soils in this container experiment. The paper treats mucilage as a proposed explanation and uses a model to explore water uptake.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T152756Z-lupin-rhizosphere-water
kind: record
repository: CultureBotAI/HabitatMech
title: Water content near white lupin roots during drying and rewetting
started_at: '2026-12-16T15:25:58.454199Z'
finished_at: '2026-12-16T15:27:56.433588Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original results and checked the relative water contents
    at each stage against the authors’ abstract archived by the Helmholtz Centre for
    Environmental Research.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In containers planted with white lupin, the soil next to roots was wetter
  than the bulk soil during drying. The ordering reversed just after watering. By
  60 hours the soil next to roots was wetter again.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/rhizosphere.yaml
    sha256: 97b6dd076119eecda68cdcffaad7044b033da708820c0691661ee143bca1de1f
    role: target
  - path: reviews/structured/20261211T123848Z-rhizosphere-rebased/review.yaml
    sha256: acfa2e8772bde8559aff67ed0c037a8b9106194e7e9383d63356ce3e9cf28136
    role: context
targets:
- target_id: ENVO:00005801
  label: rhizosphere
  path: data/habitats/host_associated/rhizosphere.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizosphere.yaml
    role: Authoritative study graph
scope:
  description: Rhizosphere and bulk-soil water contents during one laboratory drying
    and rewetting sequence.
  selection: The investigators imaged water in soil immediately surrounding white
    lupin roots and used bulk soil in the same containers as a comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005801
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/rhizosphere.yaml
  locator: Native identity and source attestation
  summary: The investigators imaged water in soil immediately surrounding white lupin
    roots and used bulk soil in the same containers as a comparison.
  snapshot_sha256: 97b6dd076119eecda68cdcffaad7044b033da708820c0691661ee143bca1de1f
  accessed_at: '2026-12-16T15:27:56.433588Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-010-0283-8
  locator: Author-institution publication record and original abstract.
  summary: In containers planted with white lupin, the soil next to roots was wetter
    than the bulk soil during drying. The ordering reversed just after watering. By
    60 hours the soil next to roots was wetter again.
  snapshot_sha256: 96dfca1b30b69b2e44170028991c4d26331342e9bbb750b085486424a33de902
  accessed_at: '2026-12-16T15:27:56.433588Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-010-0283-8
  locator: Materials and methods, plant growth and neutron imaging.
  summary: The authors used neutron radiography to follow the moisture distribution
    around white lupin roots in planted containers through drying and rewetting.
  snapshot_sha256: df0f0ac699b169d5c2a2becf0ae3b051793161bd7d0d2bdef76d38ab76d87233
  accessed_at: '2026-12-16T15:27:56.433588Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-010-0283-8
  locator: Abstract and Results, comparison during soil drying.
  summary: During drying, volumetric water content in root-adjacent soil exceeded
    bulk-soil water content by about 0.05.
  snapshot_sha256: df0f0ac699b169d5c2a2becf0ae3b051793161bd7d0d2bdef76d38ab76d87233
  accessed_at: '2026-12-16T15:27:56.433588Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-010-0283-8
  locator: Abstract and Results, first observations after rewetting.
  summary: Watering initially left the soil next to roots drier than the rewetted
    bulk soil.
  snapshot_sha256: df0f0ac699b169d5c2a2becf0ae3b051793161bd7d0d2bdef76d38ab76d87233
  accessed_at: '2026-12-16T15:27:56.433588Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-010-0283-8
  locator: Abstract and Results, time course after rewetting.
  summary: Water content around roots rose over the following days and exceeded the
    bulk-soil value at 60 hours.
  snapshot_sha256: df0f0ac699b169d5c2a2becf0ae3b051793161bd7d0d2bdef76d38ab76d87233
  accessed_at: '2026-12-16T15:27:56.433588Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/rhizosphere.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005801
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/lupin-rhizosphere-water/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005801
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/lupin-rhizosphere-water/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/lupin-rhizosphere-water/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005801
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water content of soil immediately surrounding white lupin roots
  outcome: supported
  summary: The authors used neutron radiography to follow the moisture distribution
    around white lupin roots in planted containers through drying and rewetting. During
    drying, volumetric water content in root-adjacent soil exceeded bulk-soil water
    content by about 0.05. Watering initially left the soil next to roots drier than
    the rewetted bulk soil. Water content around roots rose over the following days
    and exceeded the bulk-soil value at 60 hours.
  target_ids:
  - ENVO:00005801
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: lupin-rhizosphere-water
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Rewetting reversed the water-content contrast between the lupin rhizosphere
    and bulk soil
  description: The authors used neutron radiography to follow the moisture distribution
    around white lupin roots in planted containers through drying and rewetting. During
    drying, volumetric water content in root-adjacent soil exceeded bulk-soil water
    content by about 0.05. Watering initially left the soil next to roots drier than
    the rewetted bulk soil. Water content around roots rose over the following days
    and exceeded the bulk-soil value at 60 hours.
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
  - ENVO:00005801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizosphere.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the measured water-content response to the rhizosphere record.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the direction of the water-content contrast at each stage.
  - Keep the time since rewetting attached to the late observation.
  - Identify the host and study design.
  target_ids:
  - ENVO:00005801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizosphere.yaml
    role: Authoritative study graph
limitations:
- The observations apply to the lupins and soils in this container experiment. The
  paper treats mucilage as a proposed explanation and uses a model to explore water
  uptake.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123848Z-rhizosphere-rebased
  relationship: The earlier review establishes the root-influenced soil compartment.
    The dry-down and rewetting experiment measures a physical response in that compartment.
```
