# Reciprocal nutrient exchange between two liverworts and soil fungi

- Review: 20261216T184928Z-liverwort-soil-fungal-nutrient-exchange
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T18:46:15.307005Z
- Finished UTC: 2026-12-16T18:49:28.926379Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil fungi supplied phosphorus and nitrogen to two liverwort species in growth chambers. The liverworts supplied photosynthetically fixed carbon to their fungal partners in the soil.

## Scope And Provenance

Haplomitrium gibbsiae and Treubia lacunosa collected on New Zealand’s South Island and then examined in growth chambers.

Selection: The GOLD record represents the habitat associated with a liverwort. This study tested fungal partners inside living liverwort tissues and connected to external mycelia in soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b2bb6d6801 | data/habitats/host_associated/liverworts.yaml | generated | liverwort-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b2bb6d6801 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b2bb6d6801 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b2bb6d6801 | The native validation passed. |

## Scientific And Domain Assessments

### Reciprocal exchange of soil-derived phosphorus and nitrogen for plant-fixed carbon in two liverwort symbioses

evidence: supported. Targets: habitatmech:GOLD.b2bb6d6801.

Field and colleagues identified Mucoromycotina fungi in Haplomitrium gibbsiae and Treubia lacunosa collected on New Zealand’s South Island. The same fungal group was present in both host species after the growth-chamber study. Newly fixed plant carbon reached the external fungal network in soil. The estimate used labeled carbon and the difference between soil cores with intact and severed hyphae. Both liverwort species allocated photosynthate to the fungi. Both species gained phosphorus from labeled orthophosphate in soil cores that excluded plant rhizoids. The estimates accounted for label movement measured when the fungal connections were severed, and transfer was detected at both experimental atmospheric CO₂ levels. Both species received nitrogen from the ammonium tracer supplied to the soil cores via their fungal partners at both experimental atmospheric CO₂ levels. Figure 4B reports fungal-derived nitrogen in plant tissue after the severed-connection correction.

## Findings

### F1: Tracer data support reciprocal material transfer in two liverwort–fungus symbioses

minor / open / confirmed; issue key: liverwort-soil-fungal-nutrient-exchange.

Field and colleagues identified Mucoromycotina fungi in Haplomitrium gibbsiae and Treubia lacunosa collected on New Zealand’s South Island. The same fungal group was present in both host species after the growth-chamber study. Newly fixed plant carbon reached the external fungal network in soil. The estimate used labeled carbon and the difference between soil cores with intact and severed hyphae. Both liverwort species allocated photosynthate to the fungi. Both species gained phosphorus from labeled orthophosphate in soil cores that excluded plant rhizoids. The estimates accounted for label movement measured when the fungal connections were severed, and transfer was detected at both experimental atmospheric CO₂ levels. Both species received nitrogen from the ammonium tracer supplied to the soil cores via their fungal partners at both experimental atmospheric CO₂ levels. Figure 4B reports fungal-derived nitrogen in plant tissue after the severed-connection correction.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured transfer of soil phosphorus and nitrogen to the liverworts and plant-fixed carbon to the associated fungi.

- Bind host-to-fungus carbon and fungus-to-host phosphorus and nitrogen to their distinct tracer measurements.
- Retain both species, experimental setting and severed-connection controls.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/liverworts.yaml; Native identity and source attestation | supports | The GOLD record represents the habitat associated with a liverwort. This study tested fungal partners inside living liverwort tissues and connected to external mycelia in soil. |
| E2 | https://doi.org/10.1111/nph.13024; Results, fungal identification and reciprocal transfer, Figures 1 and 3–4. | supports | Soil fungi supplied phosphorus and nitrogen to two liverwort species in growth chambers. The liverworts supplied photosynthetically fixed carbon to their fungal partners in the soil. |
| E3 | https://doi.org/10.1111/nph.13024; Molecular identification, plant material and Figure 1. | supports | Field and colleagues identified Mucoromycotina fungi in Haplomitrium gibbsiae and Treubia lacunosa collected on New Zealand’s South Island. The same fungal group was present in both host species after the growth-chamber study. |
| E4 | https://doi.org/10.1111/nph.13024; Results, liverwort-to-fungus carbon transfer, Figure 3. | supports | Newly fixed plant carbon reached the external fungal network in soil. The estimate used labeled carbon and the difference between soil cores with intact and severed hyphae. Both liverwort species allocated photosynthate to the fungi. |
| E5 | https://doi.org/10.1111/nph.13024; Results, fungal transfer of phosphorus, Figure 4A. | supports | Both species gained phosphorus from labeled orthophosphate in soil cores that excluded plant rhizoids. The estimates accounted for label movement measured when the fungal connections were severed, and transfer was detected at both experimental atmospheric CO₂ levels. |
| E6 | https://doi.org/10.1111/nph.13024; Results, fungal transfer of nitrogen, Figure 4B. | supports | Both species received nitrogen from the ammonium tracer supplied to the soil cores via their fungal partners at both experimental atmospheric CO₂ levels. Figure 4B reports fungal-derived nitrogen in plant tissue after the severed-connection correction. |

## Limits And Additional Notes

- The transfer estimates apply to experimental pots and the two liverwort species studied.
- The gray comparison bars in Figures 3–4 come from a separate study of other hosts and fungal partners.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T184928Z-liverwort-soil-fungal-nutrient-exchange
kind: record
repository: CultureBotAI/HabitatMech
title: Reciprocal nutrient exchange between two liverworts and soil fungi
started_at: '2026-12-16T18:46:15.307005Z'
finished_at: '2026-12-16T18:49:28.926379Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original tracer and control design, checked which fungal
    partners were identified in each host, and separated the new measurements in Figures
    3–4 from comparison bars borrowed from earlier work.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil fungi supplied phosphorus and nitrogen to two liverwort species in growth
  chambers. The liverworts supplied photosynthetically fixed carbon to their fungal
  partners in the soil.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/liverworts.yaml
    sha256: dcd48f66c2b5ef868ad77f924b491046fa5271171b73bbf4f2ddc5c2524792c8
    role: target
targets:
- target_id: habitatmech:GOLD.b2bb6d6801
  label: liverwort-associated environment
  path: data/habitats/host_associated/liverworts.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/liverworts.yaml
    role: Authoritative study graph
scope:
  description: Haplomitrium gibbsiae and Treubia lacunosa collected on New Zealand’s
    South Island and then examined in growth chambers.
  selection: The GOLD record represents the habitat associated with a liverwort. This
    study tested fungal partners inside living liverwort tissues and connected to
    external mycelia in soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b2bb6d6801
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/liverworts.yaml
  locator: Native identity and source attestation
  summary: The GOLD record represents the habitat associated with a liverwort. This
    study tested fungal partners inside living liverwort tissues and connected to
    external mycelia in soil.
  snapshot_sha256: dcd48f66c2b5ef868ad77f924b491046fa5271171b73bbf4f2ddc5c2524792c8
  accessed_at: '2026-12-16T18:49:28.926379Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/nph.13024
  locator: Results, fungal identification and reciprocal transfer, Figures 1 and 3–4.
  summary: Soil fungi supplied phosphorus and nitrogen to two liverwort species in
    growth chambers. The liverworts supplied photosynthetically fixed carbon to their
    fungal partners in the soil.
  snapshot_sha256: 617999e7007e551ffd62e9b47395bc2cc71577133c377c4d6cf948ed502d0f19
  accessed_at: '2026-12-16T18:49:28.926379Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/nph.13024
  locator: Molecular identification, plant material and Figure 1.
  summary: Field and colleagues identified Mucoromycotina fungi in Haplomitrium gibbsiae
    and Treubia lacunosa collected on New Zealand’s South Island. The same fungal
    group was present in both host species after the growth-chamber study.
  snapshot_sha256: 617999e7007e551ffd62e9b47395bc2cc71577133c377c4d6cf948ed502d0f19
  accessed_at: '2026-12-16T18:49:28.926379Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/nph.13024
  locator: Results, liverwort-to-fungus carbon transfer, Figure 3.
  summary: Newly fixed plant carbon reached the external fungal network in soil. The
    estimate used labeled carbon and the difference between soil cores with intact
    and severed hyphae. Both liverwort species allocated photosynthate to the fungi.
  snapshot_sha256: 617999e7007e551ffd62e9b47395bc2cc71577133c377c4d6cf948ed502d0f19
  accessed_at: '2026-12-16T18:49:28.926379Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/nph.13024
  locator: Results, fungal transfer of phosphorus, Figure 4A.
  summary: Both species gained phosphorus from labeled orthophosphate in soil cores
    that excluded plant rhizoids. The estimates accounted for label movement measured
    when the fungal connections were severed, and transfer was detected at both experimental
    atmospheric CO₂ levels.
  snapshot_sha256: 617999e7007e551ffd62e9b47395bc2cc71577133c377c4d6cf948ed502d0f19
  accessed_at: '2026-12-16T18:49:28.926379Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/nph.13024
  locator: Results, fungal transfer of nitrogen, Figure 4B.
  summary: Both species received nitrogen from the ammonium tracer supplied to the
    soil cores via their fungal partners at both experimental atmospheric CO₂ levels.
    Figure 4B reports fungal-derived nitrogen in plant tissue after the severed-connection
    correction.
  snapshot_sha256: 617999e7007e551ffd62e9b47395bc2cc71577133c377c4d6cf948ed502d0f19
  accessed_at: '2026-12-16T18:49:28.926379Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/liverworts.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b2bb6d6801
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/liverwort-soil-fungal-nutrient-exchange/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b2bb6d6801
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/liverwort-soil-fungal-nutrient-exchange/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/liverwort-soil-fungal-nutrient-exchange/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b2bb6d6801
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Reciprocal exchange of soil-derived phosphorus and nitrogen for plant-fixed
    carbon in two liverwort symbioses
  outcome: supported
  summary: Field and colleagues identified Mucoromycotina fungi in Haplomitrium gibbsiae
    and Treubia lacunosa collected on New Zealand’s South Island. The same fungal
    group was present in both host species after the growth-chamber study. Newly fixed
    plant carbon reached the external fungal network in soil. The estimate used labeled
    carbon and the difference between soil cores with intact and severed hyphae. Both
    liverwort species allocated photosynthate to the fungi. Both species gained phosphorus
    from labeled orthophosphate in soil cores that excluded plant rhizoids. The estimates
    accounted for label movement measured when the fungal connections were severed,
    and transfer was detected at both experimental atmospheric CO₂ levels. Both species
    received nitrogen from the ammonium tracer supplied to the soil cores via their
    fungal partners at both experimental atmospheric CO₂ levels. Figure 4B reports
    fungal-derived nitrogen in plant tissue after the severed-connection correction.
  target_ids:
  - habitatmech:GOLD.b2bb6d6801
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: liverwort-soil-fungal-nutrient-exchange
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Tracer data support reciprocal material transfer in two liverwort–fungus
    symbioses
  description: Field and colleagues identified Mucoromycotina fungi in Haplomitrium
    gibbsiae and Treubia lacunosa collected on New Zealand’s South Island. The same
    fungal group was present in both host species after the growth-chamber study.
    Newly fixed plant carbon reached the external fungal network in soil. The estimate
    used labeled carbon and the difference between soil cores with intact and severed
    hyphae. Both liverwort species allocated photosynthate to the fungi. Both species
    gained phosphorus from labeled orthophosphate in soil cores that excluded plant
    rhizoids. The estimates accounted for label movement measured when the fungal
    connections were severed, and transfer was detected at both experimental atmospheric
    CO₂ levels. Both species received nitrogen from the ammonium tracer supplied to
    the soil cores via their fungal partners at both experimental atmospheric CO₂
    levels. Figure 4B reports fungal-derived nitrogen in plant tissue after the severed-connection
    correction.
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
  - habitatmech:GOLD.b2bb6d6801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/liverworts.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured transfer of soil phosphorus and nitrogen to the liverworts
    and plant-fixed carbon to the associated fungi.
  finding_ids:
  - F1
  acceptance_checks:
  - Bind host-to-fungus carbon and fungus-to-host phosphorus and nitrogen to their
    distinct tracer measurements.
  - Retain both species, experimental setting and severed-connection controls.
  target_ids:
  - habitatmech:GOLD.b2bb6d6801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/liverworts.yaml
    role: Authoritative study graph
limitations:
- The transfer estimates apply to experimental pots and the two liverwort species
  studied.
- The gray comparison bars in Figures 3–4 come from a separate study of other hosts
  and fungal partners.
related_reviews: []
```
