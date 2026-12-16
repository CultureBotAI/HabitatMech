# Thermal conductivity across thaw in deep palsa peat from Vaisjeäggi

- Review: 20261216T074642Z-vaisjeaggi-deep-palsa-peat-conductivity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T07:41:08.265685Z
- Finished UTC: 2026-12-16T07:46:42.457963Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Thermal conductivity fell from 1.05 to 0.52 W m⁻¹ K⁻¹ in sample III and from 1.23 to 0.48 W m⁻¹ K⁻¹ in sample IV between the frozen and thawed measurements.

## Scope And Provenance

Kujala et al. collected naturally frozen peat beneath the active layer of a palsa at Vaisjeäggi mire in Utsjoki, northern Finland. Table 1 identifies sample III at 75–85 cm and sample IV at 85–105 cm below the surface. In the laboratory the researchers measured each deep peat specimen with a thermal needle probe while frozen and after thawing. Table 2 gives a comparison at −5 °C and +0.5 °C for both specimens.

Selection: Kujala et al. collected naturally frozen peat beneath the active layer of a palsa at Vaisjeäggi mire in Utsjoki, northern Finland. Table 1 identifies sample III at 75–85 cm and sample IV at 85–105 cm below the surface.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.78b905bd97 | data/habitats/terrestrial/peat_permafrost.yaml | generated | palsa peat permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Closed baseline | passed | True | habitatmech:GOLD.78b905bd97 | The committed palsa peat record passed. |
| Strict baseline | passed | True | habitatmech:GOLD.78b905bd97 | The original palsa peat record passed strict validation. |
| Native overlay | passed | True | habitatmech:GOLD.78b905bd97 | The appended graph passed graph validation. |
| Projected record | passed | True | habitatmech:GOLD.78b905bd97 | The projection changed one owner and retained the pond-water incubation. |

## Scientific And Domain Assessments

### Deep frozen peat provenance

identity: supported. Targets: habitatmech:GOLD.78b905bd97.

Kujala et al. collected naturally frozen peat beneath the active layer of a palsa at Vaisjeäggi mire in Utsjoki, northern Finland. Table 1 identifies sample III at 75–85 cm and sample IV at 85–105 cm below the surface.

### Specimens and temperatures

scope: supported. Targets: habitatmech:GOLD.78b905bd97.

In the laboratory the researchers measured each deep peat specimen with a thermal needle probe while frozen and after thawing. Table 2 gives a comparison at −5 °C and +0.5 °C for both specimens.

### Depth-specific thermal conductivity

quantity: supported. Targets: habitatmech:GOLD.78b905bd97.

Thermal conductivity fell from 1.05 to 0.52 W m⁻¹ K⁻¹ in sample III and from 1.23 to 0.48 W m⁻¹ K⁻¹ in sample IV between the frozen and thawed measurements.

### Study limits

evidence: supported. Targets: habitatmech:GOLD.78b905bd97.

Each depth is represented by one selected cylindrical peat specimen. The readings compare temperatures within specimens. The authors give no independent core replicates, point-specific uncertainty or significance test for these rows. Table 2 lists unfrozen volumetric water contents of 68% for sample III and 78% for sample IV. These are specimen descriptors, not measurements of liquid water content at −5 °C. The controlled laboratory measurements establish thermal conductivity for the recovered peat. Field subsidence, long-term thaw rate, available soil carbon and surface energy flux were not endpoints of this comparison. The separately tested surface peat blocks, the saturation and refreezing comparison on those blocks, and the frost-heave test are outside the two deep-core measurements. The source does not identify any frozen GOLD occurrence as the sampled palsa.

## Findings

### F1: Thermal conductivity across thaw in deep palsa peat from Vaisjeäggi

minor / open / confirmed; issue key: vaisjeaggi-deep-palsa-peat-thermal-conductivity.

Kujala et al. collected naturally frozen peat beneath the active layer of a palsa at Vaisjeäggi mire in Utsjoki, northern Finland. Table 1 identifies sample III at 75–85 cm and sample IV at 85–105 cm below the surface. In the laboratory the researchers measured each deep peat specimen with a thermal needle probe while frozen and after thawing. Table 2 gives a comparison at −5 °C and +0.5 °C for both specimens.

## Recommended Actions And Acceptance Checks

### A1

Add the separate laboratory comparison of thermal conductivity in the same deep peat material before and after thaw.

- Preserve the existing pond-water incubation, source material identity, parents, exact synonym and earlier finding lineages.
- Validate the native graph, forced canary, closed and strict record, evidence and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/peat_permafrost.yaml; Palsa peat permafrost definition, native attestations and prior graph | supports | The native habitat is a perennially frozen histic peat layer in a palsa core. Its prior evidence measures gas production after adding pond water to recovered material. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Frozen GOLD 7689 | supports | The source path is Palsa &gt; Peat permafrost, with zero direct counted occurrences. |
| E3 | reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml; Native earlier review and source context | supports | The identity and hierarchy issues are separate from the comparison in two measured peat cores. |
| E4 | https://doi.org/10.1016/j.coldregions.2007.08.002; Methods §2 and Table 1, p. 409 | supports | Kujala et al. collected naturally frozen peat beneath the active layer of a palsa at Vaisjeäggi mire in Utsjoki, northern Finland. Table 1 identifies sample III at 75–85 cm and sample IV at 85–105 cm below the surface. In the laboratory the researchers measured each deep peat specimen with a thermal needle probe while frozen and after thawing. Table 2 gives a comparison at −5 °C and +0.5 °C for both specimens. |
| E5 | https://doi.org/10.1016/j.coldregions.2007.08.002; Table 2, p. 410, sample III and IV frozen and unfrozen columns | supports | Thermal conductivity fell from 1.05 to 0.52 W m⁻¹ K⁻¹ in sample III and from 1.23 to 0.48 W m⁻¹ K⁻¹ in sample IV between the frozen and thawed measurements. |

## Limits And Additional Notes

- Each depth is represented by one selected cylindrical peat specimen. The readings compare temperatures within specimens. The authors give no independent core replicates, point-specific uncertainty or significance test for these rows.
- Table 2 lists unfrozen volumetric water contents of 68% for sample III and 78% for sample IV. These are specimen descriptors, not measurements of liquid water content at −5 °C.
- The controlled laboratory measurements establish thermal conductivity for the recovered peat. Field subsidence, long-term thaw rate, available soil carbon and surface energy flux were not endpoints of this comparison.
- The separately tested surface peat blocks, the saturation and refreezing comparison on those blocks, and the frost-heave test are outside the two deep-core measurements. The source does not identify any frozen GOLD occurrence as the sampled palsa.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T074642Z-vaisjeaggi-deep-palsa-peat-conductivity
kind: record
repository: CultureBotAI/HabitatMech
title: Thermal conductivity across thaw in deep palsa peat from Vaisjeäggi
started_at: '2026-12-16T07:41:08.265685Z'
finished_at: '2026-12-16T07:46:42.457963Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected original study and source-identity records,
    retained the earlier record context, and checked the proposed native projection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/peat_permafrost.yaml
    sha256: 857f71342ba12c327fe3cd181bf291693a1cc1daec0017e75f0d2912eeb863d3
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/terrestrial/peat_permafrost.yaml
    sha256: 8affa1c1b6ba22a2961fb18aa0e040743d8c6dac978c3d5be18bc4b0bb07d3e2
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261210T114424Z-permafrost-variant-citation-hierarchy-audit/review.yaml
    sha256: 8e0c6f9109e48bcd166bca16d42b2de83130d86c23125e2fb791b7a36f9858f0
    role: context
  - path: reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml
    sha256: 6f217e0d84d2f6df37369d9ae924b685010056dd5651a833def2be23ef560f07
    role: context
targets:
- target_id: habitatmech:GOLD.78b905bd97
  path: data/habitats/terrestrial/peat_permafrost.yaml
  kind: generated
  label: palsa peat permafrost
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative overlay for palsa peat permafrost
scope:
  description: Kujala et al. collected naturally frozen peat beneath the active layer
    of a palsa at Vaisjeäggi mire in Utsjoki, northern Finland. Table 1 identifies
    sample III at 75–85 cm and sample IV at 85–105 cm below the surface. In the laboratory
    the researchers measured each deep peat specimen with a thermal needle probe while
    frozen and after thawing. Table 2 gives a comparison at −5 °C and +0.5 °C for
    both specimens.
  selection: Kujala et al. collected naturally frozen peat beneath the active layer
    of a palsa at Vaisjeäggi mire in Utsjoki, northern Finland. Table 1 identifies
    sample III at 75–85 cm and sample IV at 85–105 cm below the surface.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.78b905bd97
summary: Thermal conductivity fell from 1.05 to 0.52 W m⁻¹ K⁻¹ in sample III and from
  1.23 to 0.48 W m⁻¹ K⁻¹ in sample IV between the frozen and thawed measurements.
checks:
- check_id: C1
  name: Closed baseline
  command: just validate data/habitats/terrestrial/peat_permafrost.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The committed palsa peat record passed.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/peat_permafrost.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The original palsa peat record passed strict validation.
- check_id: C3
  name: Native overlay
  command: just validate-causal .temp/vaisjeaggi-palsa-core-thermal-conductivity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The appended graph passed graph validation.
- check_id: C4
  name: Projected record
  command: just validate-strict .temp/vaisjeaggi-palsa-core-thermal-conductivity/peat_permafrost.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The projection changed one owner and retained the pond-water incubation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/peat_permafrost.yaml
  locator: Palsa peat permafrost definition, native attestations and prior graph
  summary: The native habitat is a perennially frozen histic peat layer in a palsa
    core. Its prior evidence measures gas production after adding pond water to recovered
    material.
  support: supports
  accessed_at: '2026-12-16T07:46:42.451763Z'
  snapshot_sha256: 8affa1c1b6ba22a2961fb18aa0e040743d8c6dac978c3d5be18bc4b0bb07d3e2
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Frozen GOLD 7689
  summary: The source path is Palsa > Peat permafrost, with zero direct counted occurrences.
  support: supports
  accessed_at: '2026-12-16T07:46:42.451763Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml
  locator: Native earlier review and source context
  summary: The identity and hierarchy issues are separate from the comparison in two
    measured peat cores.
  support: supports
  accessed_at: '2026-12-16T07:46:42.451763Z'
  snapshot_sha256: 6f217e0d84d2f6df37369d9ae924b685010056dd5651a833def2be23ef560f07
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.coldregions.2007.08.002
  locator: Methods §2 and Table 1, p. 409
  summary: Kujala et al. collected naturally frozen peat beneath the active layer
    of a palsa at Vaisjeäggi mire in Utsjoki, northern Finland. Table 1 identifies
    sample III at 75–85 cm and sample IV at 85–105 cm below the surface. In the laboratory
    the researchers measured each deep peat specimen with a thermal needle probe while
    frozen and after thawing. Table 2 gives a comparison at −5 °C and +0.5 °C for
    both specimens.
  support: supports
  accessed_at: '2026-12-16T07:46:42.451763Z'
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.coldregions.2007.08.002
  locator: Table 2, p. 410, sample III and IV frozen and unfrozen columns
  summary: Thermal conductivity fell from 1.05 to 0.52 W m⁻¹ K⁻¹ in sample III and
    from 1.23 to 0.48 W m⁻¹ K⁻¹ in sample IV between the frozen and thawed measurements.
  support: supports
  accessed_at: '2026-12-16T07:46:42.451763Z'
assessments:
- assessment_id: A1
  area: identity
  topic: Deep frozen peat provenance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.78b905bd97
  evidence_ids:
  - E1
  - E2
  - E4
  summary: Kujala et al. collected naturally frozen peat beneath the active layer
    of a palsa at Vaisjeäggi mire in Utsjoki, northern Finland. Table 1 identifies
    sample III at 75–85 cm and sample IV at 85–105 cm below the surface.
- assessment_id: A2
  area: scope
  topic: Specimens and temperatures
  outcome: supported
  target_ids:
  - habitatmech:GOLD.78b905bd97
  evidence_ids:
  - E3
  - E4
  summary: In the laboratory the researchers measured each deep peat specimen with
    a thermal needle probe while frozen and after thawing. Table 2 gives a comparison
    at −5 °C and +0.5 °C for both specimens.
- assessment_id: A3
  area: quantity
  topic: Depth-specific thermal conductivity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.78b905bd97
  evidence_ids:
  - E4
  - E5
  summary: Thermal conductivity fell from 1.05 to 0.52 W m⁻¹ K⁻¹ in sample III and
    from 1.23 to 0.48 W m⁻¹ K⁻¹ in sample IV between the frozen and thawed measurements.
- assessment_id: A4
  area: evidence
  topic: Study limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.78b905bd97
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Each depth is represented by one selected cylindrical peat specimen. The
    readings compare temperatures within specimens. The authors give no independent
    core replicates, point-specific uncertainty or significance test for these rows.
    Table 2 lists unfrozen volumetric water contents of 68% for sample III and 78%
    for sample IV. These are specimen descriptors, not measurements of liquid water
    content at −5 °C. The controlled laboratory measurements establish thermal conductivity
    for the recovered peat. Field subsidence, long-term thaw rate, available soil
    carbon and surface energy flux were not endpoints of this comparison. The separately
    tested surface peat blocks, the saturation and refreezing comparison on those
    blocks, and the frost-heave test are outside the two deep-core measurements. The
    source does not identify any frozen GOLD occurrence as the sampled palsa.
findings:
- finding_id: F1
  issue_key: vaisjeaggi-deep-palsa-peat-thermal-conductivity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Thermal conductivity across thaw in deep palsa peat from Vaisjeäggi
  description: Kujala et al. collected naturally frozen peat beneath the active layer
    of a palsa at Vaisjeäggi mire in Utsjoki, northern Finland. Table 1 identifies
    sample III at 75–85 cm and sample IV at 85–105 cm below the surface. In the laboratory
    the researchers measured each deep peat specimen with a thermal needle probe while
    frozen and after thawing. Table 2 gives a comparison at −5 °C and +0.5 °C for
    both specimens.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.78b905bd97
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative overlay for palsa peat permafrost
actions:
- action_id: A1
  description: Add the separate laboratory comparison of thermal conductivity in the
    same deep peat material before and after thaw.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.78b905bd97
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative overlay for palsa peat permafrost
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve the existing pond-water incubation, source material identity, parents,
    exact synonym and earlier finding lineages.
  - Validate the native graph, forced canary, closed and strict record, evidence and
    history.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T114424Z-permafrost-variant-citation-hierarchy-audit
  relationship: Initial shared review of source citations and hierarchy.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T115342Z-permafrost-variants-current-applied-followup
  relationship: The scoped follow-up reviewed the palsa sources, material parent and
    exact synonym. This experiment supplies an independent physical measurement.
limitations:
- Each depth is represented by one selected cylindrical peat specimen. The readings
  compare temperatures within specimens. The authors give no independent core replicates,
  point-specific uncertainty or significance test for these rows.
- Table 2 lists unfrozen volumetric water contents of 68% for sample III and 78% for
  sample IV. These are specimen descriptors, not measurements of liquid water content
  at −5 °C.
- The controlled laboratory measurements establish thermal conductivity for the recovered
  peat. Field subsidence, long-term thaw rate, available soil carbon and surface energy
  flux were not endpoints of this comparison.
- The separately tested surface peat blocks, the saturation and refreezing comparison
  on those blocks, and the frost-heave test are outside the two deep-core measurements.
  The source does not identify any frozen GOLD occurrence as the sampled palsa.
```
