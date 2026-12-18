# Bulk carbon concentration below a light-grown Chilean soil crust

- Review: 20261218T014314Z-chilean-subcrust-soil-bulk-carbon-measurement
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T01:41:13.897085Z
- Finished UTC: 2026-12-18T01:43:14.497136Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the upper centimeter beneath the crust, the combined light and crust treatment raised the concentration of bulk soil carbon under normal watering at ambient temperature. Witzgall and colleagues reported the result in mg C per g soil.

## Scope And Provenance

The 0–1 cm mineral soil layer of Chilean biocrust mesocosms at harvest under ambient temperature and normal watering.

Selection: The three native sub-biocrust graphs address separate studies. The Chilean experiment reports a measured concentration on a dry soil mass basis in the same underlying compartment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 594dcdcc5accf8a2f3eb982d8ab0d3b2804cd211.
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

### Bulk carbon concentration and treatment contrast

evidence: supported. Targets: habitatmech:GOLD.10fdf7ff5a.

In the upper centimeter beneath the crust, the combined light and crust treatment raised the concentration of bulk soil carbon under normal watering at ambient temperature. Witzgall and colleagues reported the result in mg C per g soil.

## Findings

### F1: The bulk carbon endpoint is classified as a chemical and encodes the treatment direction

minor / open / confirmed; issue key: chilean-subcrust-soil-bulk-carbon-measurement.

The study measures carbon per unit soil mass. The node both describes a higher response and receives an increases edge. Giving the endpoint its measured quantity and unit preserves that directional comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Represent the bulk carbon endpoint as an environmental parameter, give both concentrations and retain the direction on the light-plus-crust comparison.

- Verify both means, SDs, units, depth, treatment and probability in Results 3.2 and Figure 2.
- Match the existing evidence, graph neighbors and historical events after regeneration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sub_biocrust.yaml; Chilean study, bulk carbon node and light-plus-crust comparison | supports | The concentration is represented as a chemical with the treatment direction in the node label. |
| E2 | https://doi.org/10.1111/gcb.17519; Results 3.2, Figure 2 and Methods 2.6 | supports | In the upper centimeter beneath the crust, the combined light and crust treatment raised the concentration of bulk soil carbon under normal watering at ambient temperature. Witzgall and colleagues reported the result in mg C per g soil. |

## Limits And Additional Notes

- Lighting and biocrust development differed together between treatments.
- The Figure 2 caption reports three replicates. Methods describe four analytical replicates from pooling eight incubation replicates.
- One chamber per temperature limits inference about warming. The bulk concentration comparison does not identify how the additional carbon arrived.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T014314Z-chilean-subcrust-soil-bulk-carbon-measurement
kind: record
repository: CultureBotAI/HabitatMech
title: Bulk carbon concentration below a light-grown Chilean soil crust
started_at: '2026-12-18T01:41:13.897085Z'
finished_at: '2026-12-18T01:43:14.497136Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original paper's numerical results and Figure 2
    reporting convention, the archived source hash, the prior graph review and the
    current native owner.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the upper centimeter beneath the crust, the combined light and crust treatment
  raised the concentration of bulk soil carbon under normal watering at ambient temperature.
  Witzgall and colleagues reported the result in mg C per g soil.
source:
  git_revision: 594dcdcc5accf8a2f3eb982d8ab0d3b2804cd211
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sub_biocrust.yaml
    sha256: 66e26c23eeccd644c73fdf0f5064ef5b3a0c66c658c9117c9a4cde8bf0701429
    role: target
  - path: reviews/structured/20261210T231707Z-sub-biocrust-soil-applied-carbon/review.yaml
    sha256: e7c8b17bce5f3cf841345fda597797d2f2cfaa1cc5b7637d79ed202ca3ee2c4f
    role: context
  - path: reviews/structured/20261217T071609Z-almeria-sub-biocrust-soil-water/review.yaml
    sha256: edbf0c4c18d3881761667186628ddcd3e2505b6ef178a659963efc41122a8ef1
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
  description: The 0–1 cm mineral soil layer of Chilean biocrust mesocosms at harvest
    under ambient temperature and normal watering.
  selection: The three native sub-biocrust graphs address separate studies. The Chilean
    experiment reports a measured concentration on a dry soil mass basis in the same
    underlying compartment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.10fdf7ff5a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sub_biocrust.yaml
  locator: Chilean study, bulk carbon node and light-plus-crust comparison
  summary: The concentration is represented as a chemical with the treatment direction
    in the node label.
  snapshot_sha256: 66e26c23eeccd644c73fdf0f5064ef5b3a0c66c658c9117c9a4cde8bf0701429
  accessed_at: '2026-12-18T01:43:14.497136Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.17519
  locator: Results 3.2, Figure 2 and Methods 2.6
  summary: In the upper centimeter beneath the crust, the combined light and crust
    treatment raised the concentration of bulk soil carbon under normal watering at
    ambient temperature. Witzgall and colleagues reported the result in mg C per g
    soil.
  snapshot_sha256: 6584323893c21fde3937b0faad363258fa69d2f68e1b665ab2e0b8cc05dabaa1
  accessed_at: '2026-12-18T01:43:14.497136Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/chilean-subcrust-soil-bulk-carbon-measurement/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/chilean-subcrust-soil-bulk-carbon-measurement/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/chilean-subcrust-soil-bulk-carbon-measurement/projected.tsv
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
  topic: Bulk carbon concentration and treatment contrast
  outcome: supported
  summary: In the upper centimeter beneath the crust, the combined light and crust
    treatment raised the concentration of bulk soil carbon under normal watering at
    ambient temperature. Witzgall and colleagues reported the result in mg C per g
    soil.
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: chilean-subcrust-soil-bulk-carbon-measurement
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The bulk carbon endpoint is classified as a chemical and encodes the treatment
    direction
  description: The study measures carbon per unit soil mass. The node both describes
    a higher response and receives an increases edge. Giving the endpoint its measured
    quantity and unit preserves that directional comparison.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent the bulk carbon endpoint as an environmental parameter, give
    both concentrations and retain the direction on the light-plus-crust comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify both means, SDs, units, depth, treatment and probability in Results 3.2
    and Figure 2.
  - Match the existing evidence, graph neighbors and historical events after regeneration.
  target_ids:
  - habitatmech:GOLD.10fdf7ff5a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sub_biocrust.yaml
    role: Authoritative study graph
limitations:
- Lighting and biocrust development differed together between treatments.
- The Figure 2 caption reports three replicates. Methods describe four analytical
  replicates from pooling eight incubation replicates.
- One chamber per temperature limits inference about warming. The bulk concentration
  comparison does not identify how the additional carbon arrived.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T231707Z-sub-biocrust-soil-applied-carbon
  relationship: Reassesses the bulk-carbon measurement in the reviewed Chilean soil
    experiment.
```
